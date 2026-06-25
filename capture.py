#!/usr/bin/env python3
"""
Synchronized camera + IMU capture for the VIO wrist unit.
Saves timestamped JPEG frames and IMU readings to a timestamped folder.

Output:
  capture_YYYYMMDD_HHMMSS/
    imu.csv       t_ns, ax, ay, az (m/s2), gx, gy, gz (deg/s)
    frames/       <t_ns>.jpg  one file per camera frame

Usage:
  sudo python3 capture.py
  Ctrl+C to stop.

Requirements: picamera2, Pillow (pip install Pillow)
SPI must be enabled via raspi-config before running.
"""

import csv
import os
import struct
import threading
import time
from datetime import datetime

import spidev
from picamera2 import Picamera2
from PIL import Image

# BMI160 registers
_REG_CHIP_ID  = 0x00
_REG_CMD      = 0x7E
_REG_ACC_CONF = 0x40
_REG_ACC_RNG  = 0x41
_REG_GYR_CONF = 0x42
_REG_GYR_RNG  = 0x43
_REG_DATA     = 0x0C  # 12 bytes: gyr xyz then acc xyz, int16 LE each

_ACC_SCALE = (4.0 * 9.81) / 32768.0   # +-4g range -> m/s2
_GYR_SCALE = 500.0 / 32768.0           # +-500 dps range -> deg/s

IMU_HZ = 200
CAM_HZ = 25


def _spi_read(spi, reg, n):
    return bytes(spi.xfer2([reg | 0x80] + [0] * n)[1:])


def _spi_write(spi, reg, val):
    spi.xfer2([reg & 0x7F, val])


def bmi160_init(spi):
    spi.max_speed_hz = 10_000_000
    spi.mode = 0
    chip_id = _spi_read(spi, _REG_CHIP_ID, 1)[0]
    if chip_id != 0xD1:
        raise RuntimeError(f"BMI160 not found (chip_id=0x{chip_id:02X}, expected 0xD1)")
    _spi_write(spi, _REG_CMD, 0x11)       # accel normal mode
    time.sleep(0.1)
    _spi_write(spi, _REG_CMD, 0x15)       # gyro normal mode
    time.sleep(0.1)
    _spi_write(spi, _REG_ACC_CONF, 0x28)  # 200 Hz, normal averaging
    _spi_write(spi, _REG_ACC_RNG,  0x05)  # +-4g
    _spi_write(spi, _REG_GYR_CONF, 0x28)  # 200 Hz
    _spi_write(spi, _REG_GYR_RNG,  0x02)  # +-500 dps


def bmi160_read(spi):
    raw = _spi_read(spi, _REG_DATA, 12)
    gx, gy, gz, ax, ay, az = struct.unpack_from("<6h", raw)
    return (
        ax * _ACC_SCALE, ay * _ACC_SCALE, az * _ACC_SCALE,
        gx * _GYR_SCALE, gy * _GYR_SCALE, gz * _GYR_SCALE,
    )


def imu_thread(spi, out_dir, stop):
    period = 1.0 / IMU_HZ
    with open(os.path.join(out_dir, "imu.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t_ns", "ax", "ay", "az", "gx", "gy", "gz"])
        while not stop.is_set():
            t = time.time_ns()
            ax, ay, az, gx, gy, gz = bmi160_read(spi)
            w.writerow([t, f"{ax:.6f}", f"{ay:.6f}", f"{az:.6f}",
                            f"{gx:.6f}", f"{gy:.6f}", f"{gz:.6f}"])
            time.sleep(period)


def cam_thread(cam, out_dir, stop):
    frames_dir = os.path.join(out_dir, "frames")
    os.makedirs(frames_dir)
    period = 1.0 / CAM_HZ
    while not stop.is_set():
        t = time.time_ns()
        arr = cam.capture_array()
        Image.fromarray(arr).save(
            os.path.join(frames_dir, f"{t}.jpg"), quality=85
        )
        elapsed = (time.time_ns() - t) / 1e9
        rem = period - elapsed
        if rem > 0:
            time.sleep(rem)


def main():
    out = f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    os.makedirs(out)

    spi = spidev.SpiDev()
    spi.open(0, 0)
    bmi160_init(spi)
    print("BMI160 ok")

    cam = Picamera2()
    cam.configure(cam.create_video_configuration(
        main={"size": (1280, 800), "format": "RGB888"}
    ))
    cam.start()
    time.sleep(0.5)  # let AGC settle
    print("camera ok")

    stop = threading.Event()
    threads = [
        threading.Thread(target=imu_thread, args=(spi, out, stop), daemon=True),
        threading.Thread(target=cam_thread, args=(cam, out, stop), daemon=True),
    ]

    print(f"recording to {out}/  --  Ctrl+C to stop")
    for t in threads:
        t.start()

    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        stop.set()
        for t in threads:
            t.join(timeout=2)
        cam.stop()
        spi.close()
        print("done")


if __name__ == "__main__":
    main()
