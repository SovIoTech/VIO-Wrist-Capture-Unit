VIO Wrist Unit, Week 2 Delivery
Ref: AMD-VIO-2026-12
Date: 2026-06-15

Folder contents

01_First_Print_Photos
    VIO_Week2_Layout_Overview.jpg
    VIO_Week2_Components_Detail.jpg
    VIO_Week2_Case_Alignment.jpg
    First 3D print of the PLA case, top and bottom halves, with
    all electronics laid out against the case for dry-fit reference.

02_Bench_Validation_Notes
    BenchTest_Notes.txt
    Camera bringup record, kernel driver fix applied, and bench
    runtime test in progress on a 500 mAh LiPo. Final runtime
    numbers go in the Week 4 test report.

Notes for review

1. First print is a fit reference, not the final case. Items already
   identified for the next iteration before design lock:

   - USB-C port: seating against the case wall needs adjustment so
     the port lines up with the cutout
   - SD card slot: add an opening so the card pulls out without
     removing the Pi
   - Heating: bench Pi Zero 2 W hits 87 C under MJPEG streaming
     load with no heatsink, thermal throttling for most of the run.
     Adding a 10 x 10 mm adhesive aluminium heatsink to the BOM
     and a thermal pad path in the case design for Week 3. Will
     recheck under the capture program then
   - Battery life: 500 mAh cell ran 18 min 47 s from approx 75 to
     80 percent SoC, but throttle-confounded by the heating above.
     A 600 mAh cell (separate, not the build LiPo) ran 47 min 40 s
     under the same workload with no throttle (peaked 70 C). Will
     retest with the heatsink installed and with the capture
     binary running. Recommend the production unit step up to a
     600 mAh class cell to clear the 30 minute runtime expectation
     with margin. Both sizes fit the case cavity.

2. Camera bringup on Pi Zero 2 W validated end-to-end. Arducam
   OV9281 needed dtoverlay=ov9281,arducam in /boot/firmware/config.txt
   for the Arducam regulator timing fix (raspberrypi/linux PR #6506).
   Useful flag for your side too if you flash your own card for
   capture-program development. Details in BenchTest_Notes.txt.

3. BMI160 IMU mounted on the same rigid plate next to the camera,
   axes aligned per the contract sketch. Measured camera-to-IMU
   offset will be captured at full assembly in Week 3.

4. Battery sized: 500 mAh slim LiPo in the photos (JNX 503030).
   Fits the cavity comfortably. The 600-800 mAh class also fits
   within the contract envelope if you want longer runtime in the
   final unit, EU vendor recommendations will go in the assembly
   guide at Week 4.

Week 3 plan

Design lock once the four iteration items above are closed,
full assembly into the case, end-to-end integration test using
the capture program once received.

Need from your side

Capture program for the Pi Zero 2 W, whenever it is ready on your
side. Source preferred so I can build cleanly for the architecture.
Needed to start firmware testing and characterise the runtime
properly for the Week 4 report.
