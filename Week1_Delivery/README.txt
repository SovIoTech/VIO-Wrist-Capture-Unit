VIO Wrist Unit, Week 1 Design Package
Ref: AMD-VIO-2026-12
Date: 2026-06-09

Folder contents

01_Assembly_Drawing
    VIO_Assembly_Drawing_rev01.pdf
    Dimensioned assembly drawing, all six views plus isometric.

02_Component_Breakdown
    VIO_Component_Breakdown.pdf
    Internal layout call-outs, each component labeled.

03_Case_Renders
    Solid: six clean views and two isometrics of the closed case.
    Transparent: same set with the shell ghosted so internals are visible.

Notes for review

1. Case footprint came in at roughly 70 x 44 x 31.5 mm (camera bump
   adds ~10 mm on top, total 41 mm at the highest point). The contract
   sketch estimated 65 x 30 x 25 mm. The growth tracks the Pi Zero 2 W
   footprint of 65 x 30 mm itself plus wall thickness and side-mounted
   USB-C and switch clearance. Still palm-sized and within the watch-dial
   intent.

2. Camera and IMU sit on a single rigid mounting plate inside the shell,
   axes aligned per the contract. Measured camera-to-IMU offset will be
   captured at assembly in Week 3.

3. The component breakdown still labels the charging module "TP4056".
   The BOM was updated to an IP5306 charge + boost module to handle
   both LiPo charging and 5V boost in one footprint. Bounding box
   matches; CAD label will be corrected before the Week 2 design lock.

4. Battery cavity is 38 x 30.62 x 6 mm. Slim 500-800 mAh LiPos in the
   30 x 35 x 5 mm class fit comfortably.

5. Status LED and slide switch sit on the right side face next to the
   USB-C port (visible in the transparent isometric).

Week 2 plan

First 3D print iteration on the case, electronics dry-fit, label and
dimension cleanup based on your feedback, then design lock.
