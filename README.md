# VIO Wrist Unit

A prototype wrist mounted visual inertial odometry data capture unit. Raspberry Pi Zero 2 W as the host, Arducam OV9281 global shutter camera at 160 degree FOV, BMI160 IMU on SPI, TP4056 USB C charger, custom PLA enclosure with a wrist strap channel.

Read `CASE_STUDY.pdf` first for the engineering write up.

## What it solves

The project sits in motion capture and research robotics. A research group running a visual inertial odometry algorithm needs synchronised camera frames and IMU readings from a wearable that does not weigh down the wrist. Off the shelf VIO kits are camera plus IMU on a board the size of a phone, not the size of a watch, which makes them useless for any study that needs the subject to move naturally. This build puts the camera, IMU, charger and battery into a sixty five by thirty by twenty five millimetre enclosure the subject straps to the wrist. The Pi runs the capture stack, the MJPEG stream is reachable from a browser for spot checks, and battery runtime has been characterised at two states of charge so the research group knows how long a session can run.

## Folders

| Folder | What it is |
|---|---|
| `Week1_Delivery/`, `Week2_Delivery/`, `Week3_Delivery/`, `Week4_Delivery/` | Per week deliverables to the client. Assembly drawings, component breakdowns, render PDFs, bench validation notes, runtime logs. |
| `docs/` | Signed service agreement, BOM, supplier links. |
| `Visuals/` | Photographs and renders used in the case study. |
| `capture.py`, `make_blank.py` | Host side capture tooling. |
| `camera_view.html` | Browser wrapper for the MJPEG stream so a bench operator can see the camera output. |

## Stack

Raspberry Pi Zero 2 W as the host, Arducam OV9281 1 MP global shutter camera at 160 degree field of view, BMI160 IMU on SPI, TP4056 USB C charger, 600 to 800 mAh slim LiPo cell sourced by the client, custom PLA enclosure roughly sixty five by thirty by twenty five millimetres with a wrist strap channel.

## Build sketch

Flash a Raspberry Pi OS Lite image to the Pi Zero 2 W. Install the Arducam camera driver per the OV9281 instructions, the dtoverlay line in `/boot/firmware/config.txt` must read `dtoverlay=ov9281,arducam` because plain `dtoverlay=ov9281` brings up the sensor on I2C without frames flowing. Enable SPI through `sudo raspi-config` and confirm with `ls /dev/spidev*`. Run `python capture.py` from this folder. `camera_view.html` opens in a browser on the same network to view the MJPEG stream.

Battery runtime has been measured at three configurations. A 500 mAh cell at roughly 75 percent state of charge ran for 18 minutes 47 seconds and peaked at 87 degrees Celsius with throttling. The same cell at full charge ran for 33 minutes 56 seconds at 66.6 degrees. A 600 mAh cell at roughly 75 percent state of charge ran over 47 minutes at 69.8 degrees. The test load is the MJPEG stream at 1280 by 800 at 25 fps over WiFi. Open bench numbers are optimistic, the sealed PLA case traps more heat, the production unit needs a heatsink on the SoC for sustained operation.
