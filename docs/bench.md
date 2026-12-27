# Bench plan · calibration only

This is an untested procedure. Dimensions are in millimeters. The assembled model is an engineering reference. Do not operate the full assembly or attempt a moving brake test from this release.

| Plate | Objects | Estimated time | PETG | Files |
|---|---:|---:|---:|---|
| L · basic fits | 5 | 1 h 24 min 44 s | 36.64 g | [3MF](../plates/L.3mf) · [STL](../plates/L.stl) |
| Q · read return | 2 | 39 min 47 s | 8.21 g | [3MF](../plates/Q.3mf) · [STL](../plates/Q.stl) |
| M · static engagement | 4 | 1 h 11 min 15 s | 39.23 g | [3MF](../plates/M.3mf) · [STL](../plates/M.stl) |

The estimates came from slicing STL layouts in Bambu Studio 02.09.02.65 with a P2S profile, 0.4 mm nozzle, 0.20 mm Standard, Generic PETG, textured PEI, two walls, 15% infill and supports off. The 3MF files contain only geometry. Recheck the machine, material, orientation, bed and layer preview. No hardware configuration or completed print is implied.

## Start with L

Keep the same material lot and print orientation for comparisons. Record the sample ID, file hash, instrument resolution and raw values before and after deburring. Use measured pins, feelers, a micrometer and an indicator appropriate to the tolerance. Mark unresolved dimensions as unmeasured.

1. L01 has three rows. At 6, 19 and 30 from the bottom the nominal diameters start at 2, 4 and 6, increasing by 0.05, 0.10 and 0.10 respectively. Check both ends in two directions. Screen for a free guide between 4.15 and 4.35 with a 4 mm shaft. Do not transfer the offset to a bearing seat.
2. L03 has five slots from 0.85 to 1.10. Find the first free fit with a measured 0.78 ±0.01 strip. The eventual arm must have at most 0.09 total lateral play to report quantitative angles.
3. Feed a laterally free 2 mm probe into L04 from both sides of each complete throat. Test 20 times per direction. Require final error at most 0.25 and a clean return every time.
4. At L05, center a 1 mm strip in the 1.6 window with a 0.3 shim. It should pass, then be blocked when displaced up 0.6 or down 1.2. Stop at unexpected passage, binding or permanent deformation.

## Then review Q

Use [Read_test.step](../cad/Read_test.step) and [the fixture list](../cad/fixture-parts.csv). Attach Q02 to L02 with two M3 sets. Fit two restrained QS springs and Q01 on 4 mm shoulder guides with 0.30 head clearance. Secure the fixture and shield the springs. The model shows fastener envelopes. Keep the slide free when tightening the base.

Measure drag without springs and the installed pair's minimum force at length 18. Require peak drag divided by return force at most 0.50 and residual travel at most 0.30 after an 8 mm stroke. Use a force gauge resolving 0.01 N or better. With the 2 mm probe set back 0.15 from nominal, repeat 20 times at each lift. Require travel of 4.75–5.80 at 21.4 lift and 7.50–8.25 at 24 lift. A missing probe must produce at most 0.30 travel. With a 2 or 5 mm withdrawal, travel at 21.4 must remain below 4.1. Never push through a blocked gate.

## Finally review M

Use [Sector_test.step](../cad/Sector_test.step). Seat M01 on M02 with flush low-head M3 fasteners. Place M04 beneath M03 on the 4 mm pivot. Check total pivot play at most 0.06. Allow the restrained strip to engage 0.70 and lift clear by at least 1.10 before changing slots. Check gentle flank contact at radius 100. Target a one-sided angle of 0.15–0.35° after subtracting fixture play. Stop on chipping, skipping or forced entry. **Only low-load static fit is in scope. No inertia, holding-torque test or impact on the plastic teeth.**

## Capture and review

Copy [calibration.csv](../calibration.csv) into a private working folder. Use one row per observation with an evidence reference. Record failures and worst values. Keep unmeasured cells blank. Run `python lab/measure.py local-data/run.csv` to flag out-of-range values. Suggestions are local to the specific material, print direction and fit. The script never releases the machine or changes CAD.

## Assembly reference

The intended full build order is base and slider, guided lift and comb, retained prediction and target stack, isolated write pins, drive shaft and eccentric, then gate and brake. Each interface needs independent fit and interlock checks before coupling. Detailed [assembly notes](assembly.zh.md), [tolerances](fits.zh.md), [calibration procedure](calibration.zh.md) and [slicing ledger](slicing.zh.md) preserve the original Chinese shop instructions. The individual STL blanks and finished STEP parts can differ where post-machining is required.
