VIO Wrist Unit, Week 3 Delivery
Ref AMD-VIO-2026-12
Date 2026-06-21

Folder contents

01_Second_Print_Photos
    VIO_Week3_Case_v2_HeatVents.jpeg
    Second 3D print of the PLA case with the four Week 2 iterations
    folded in. USB-C cutout aligned, SD card slot opened so the card
    pulls without removing the Pi, heatsink pocket above the SoC, and
    heat vents on the top shell for the thermal path.

02_System_Test_Results
    imu_test_output.txt
    BMI160 SPI bringup log on Pi Zero 2 W, CHIP_ID check passed,
    sensor streaming raw frames at high rate, accel magnitude near
    9.81 m/s^2 at rest within uncalibrated tolerance, gyro near zero.

    camera_test_output.txt
    rpicam-hello --list-cameras enumerates ov9281 with all six modes,
    rpicam-hello --timeout 0 captured 144 frames at 30 fps cleanly
    over a 5 second window, no frontend timeouts, no throttle.

Notes for review

1. Both system tests pass per your Saturday Jun 20 message. IMU is
    read with bmi160_spi.cpp over SPI. Camera enumerates and captures
    images via rpicam-hello.

2. BMI160 wired to Pi Zero 2 W SPI0 on pins 17, 19, 20, 21, 23, 24
    (3V3, MOSI, GND, MISO, SCLK, CE0). All six pins sit in one
    contiguous block on the header, no flying wires across the GPIO.
    BMI160 SA0 doubles as SDO in SPI mode and routes to MISO.

3. Camera overlay line in /boot/firmware/config.txt is
    dtoverlay=ov9281,arducam (Arducam regulator timing flag from
    raspberrypi/linux PR #6506). Same line will be needed if you
    flash your own SD card for the capture program.

4. Battery runtime, separately stress-tested with a live MJPEG stream
    over WiFi as the worst-case load. 500 mAh cell ran 33 min from a
    full 4.20 V charge, SoC peaked 66 C, no throttle. Clears the
    30 minute bar with thin margin. A 700 mAh slim cell drops into
    the same case cavity and should run roughly 45 to 50 min. Vendor
    link will land in the Week 4 assembly guide.

5. Camera to IMU fusion code is not present in this delivery because
    it is out of contract scope per your Saturday Jun 20 message,
    "I don't have a camera-IMU fusion program so far". Flagging for
    awareness only, happy to scope it as separate work later if
    useful.

Week 4 plan

Final mechanical fit and assembly into the v2 case, heatsink and
thermal pad install, runtime retest with the capture binary in the
loop, build notes and test report, SD card flash with everything
preconfigured, GitHub repo handover.
