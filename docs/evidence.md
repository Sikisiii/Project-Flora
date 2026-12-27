# What the evidence can support

## The correction in the film

The input gate is fixed open. The operator supplies power, raises the sampling stage and enters the target after reading. One cycle must preserve the old prediction while comparing it with the target. A right-side write pin at X = +40 mm means a negative step. A left-side pin at X = −40 mm means a positive step. A zero pin in the CSV means no write. The sign of the pin coordinate and the sign of the memory change are opposite.

| Film time | Authored motion | Cross-check |
|---|---|---|
| 24.5–31.9 s | The center position reads 1 | [Truth table](../results/witness.csv), w = 0 |
| 33.0–34.7 s | Target plate moves to 0 | The prior answer is retained |
| 41.0–46.7 s | The right pin advances the slider 12 mm left | w becomes −1 |
| 52.7–59.2 s | The same input reads 0 and both pins are blocked | Target remains 0 |
| 70.7–80.7 s | The stop is extended in a local section | [Recorded geometry](../results/revision.json) |
| 80.9–83.4 s | Brake results | [36-row table](../results/brake_R12.csv) |

The full STEP file depicts a parked mechanism. The movie starts its demonstration with the target plate at 1 so its subsequent motion to 0 is visible. The neutral pose in the STEP file has the target at 0. Only the latched target at comparison matters.

## A fault we could see

At a crank angle of −8° and 22 mm lift, a read pin withdrawn by 2 mm gave no intersection between Q01 and Qstop0 in R12B. R12C extends the stop lip by 0.6 mm. With the same forced placement the solids overlap by about 0.614 mm³. The film holds the horizontal displacement at about 3.844 mm and arrests the new section at first contact, at 21.4 mm lift. The number measures overlap if pushed past contact, not elastic displacement or load capacity.

The [forced checks](../results/trip.json) compare intersection volume against 0.00001 mm³. Presence of an intersection is the expected result for some forbidden poses. The [normal sweep](../lab/sweep.py) instead flags unexpected overlap greater than 0.0001 mm³. It samples four state paths. Neither test integrates contact forces through time. The [motion study](../motion/rig.py) prescribes poses and uses visibility masks to expose parts.

## Why the brake remains open

The modeled brake uses a fixed 240-tooth ring and eight offset sliding dogs. The script reads their geometry from the assembly mesh. It estimates engagement delay, angular clearance, stored energy and contact deflection. It assumes an inertia of 0.0035 kg m², nominal contact stiffness of 2 MN/m and drive torque of about 0.147 N m. These inputs have not been measured.

[The input grid](../results/brake.csv) preserves four historical friction columns for comparison. R12C gives no credit for friction at the old disk. Each of three preloads at three speeds therefore occurs four times. All rows at 20 rpm reach or exceed the strict 0.5° travel limit. Rows below that limit give no permission to operate. [Perturbation cases](../results/brake_abuse.csv) and [coast windows](../results/coast_windows.csv) include additional ways to lose a margin or cross a write threshold.

A physical claim would require calibrated travel, release timing, wear tests, interrupted strokes and evidence that an incomplete read cannot permit a write. No such measurements are included.
