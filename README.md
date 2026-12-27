# Project Flora

**Mechanical Intelligence Without Electronics**

[![Assembled Witness model with a gold brake disk and teal readout against a graphite background](media/hero.jpg)](https://github.com/Sikisiii/Project-Flora/releases/tag/v0.1.0-alpha)

**ScottWorks** · [Watch the film](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Mechanical-Perceptron-Landscape.mp4) · [Explore the STEP assembly](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Witness-R12C.zip) · [Open the Blender study](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Motion.zip) · [All downloads](https://github.com/Sikisiii/Project-Flora/releases/tag/v0.1.0-alpha)

> **Research preview · v0.1.0-alpha**  
> All images show a digital model. Only the calibration coupons are ready for bench evaluation. The complete machine has yet to be built or tested. The brake exceeded its travel limit in 12 of 36 modeled cases.

## Project overview

Can a machine remember a mistake in the position of a piece of metal or plastic?

Project Flora explores a hand-powered mechanical perceptron. A person supplies an example, the correct answer and the energy to turn a crank. The proposed mechanism decides whether to change its own setting. You can see that setting in the position of the gold slider.

**Witness R12C** isolates the smallest useful experiment. Its one input is held at 1. In the simulation the machine answers 1, receives 0 as feedback, moves the slider one position and answers 0 the next time. Getting the second answer right leaves the slider where it is.

| Exploded assembly | A pin entering the write track |
|:---:|:---:|
| ![Separated readout, drive and gate layers](media/exploded.jpg) | ![Close view of the slotted slider and steel pin](media/write.jpg) |

## Motivation

I wanted to see how far I could get by giving GPT an engineering problem with a visible pass or fail. Could a reader follow one correction from the wrong answer all the way to the part that remembers it?

I set the goal and constraints, chose between designs and own the physical test decisions. GPT-6.3 Astra contributed to mechanism design, modeling scripts and iteration. Geometry checks and calculations produced the numbers below. The distinction matters when a beautiful animation can hide a mechanical failure.

## Mechanical learning principles

![Motion study showing a pin driving a diagonal track across the slider](media/write.gif)

*One write stroke from the prescribed motion study. The loop restarts for viewing.*

Each 12 mm step is one unit of memory. The slider has five positions, from −2 to +2. At or to the right of center the answer is 1. To the left it is 0. The mechanism keeps the answer in place while the operator sets the target.

| Slider before | Answer | Target | Mechanical response | Slider after |
|---|---|---|---|---|
| 0 | 1 | 0 | Right pin enters a sloping track | −1 |
| −1 | 0 | 0 | Both pins stay out | −1 |
| −1 | 0 | 1 | Left pin enters the opposite track | 0 |

For this fixture, `answer = int(w >= 0)` and `next_w = clip(w + target - answer, -2, 2)`. The last row illustrates reversing a learned answer. Starting at center, ordinary training visits only −1 and 0. The other positions let us check readout and update behavior from different initial conditions. [Inspect all 20 transitions](results/witness.csv).

Flora's longer-term goal is a two-input classifier with two weights and a bias. A single fixed input cannot demonstrate learning a two-input rule or generalization to unseen examples.

## System architecture

| Stage | What moves | What it must guarantee |
|---|---|---|
| Read | A02 slider, P07 comb, P01 pin | A fresh inference leaves the stored setting unchanged. |
| Retain | B07 prediction plate and P02 plunger | The old answer stays available for comparison. |
| Qualify | Q01 wedge, W01 fork, G01 gate | A missing pin, failed latch or incomplete return should prevent a write. |
| Compare | B06 input, B07 prediction and B08 target plates | Aligned holes admit one pin for an error and neither for a match. |
| Write | Two spring-loaded pins and opposing slots in A02 | Move one pitch in the selected direction, then retain the new position. |
| Stop | F12R ring and eight staggered dogs | Limit travel when the operator releases the grip. Dynamic performance remains unresolved. |

## Witness experimental platform

A short read pin exposed a problem. In one forced pose, withdrawing the pin by 2 mm left a gap at the old stop. Extending the stop by 0.6 mm changed the calculated overlap from zero to 0.614 mm³. That tells us the parts meet in this pose. The force needed to stop them is still unknown.

[Compare the two records](results/revision.json) · [Read the test method](docs/evidence.md) · [Inspect the brake failures](results/brake_R12.csv)

## CAD and simulation

Run the snapshot checks with Python 3.11 or later. No dependencies or network access are needed.

```sh
git clone https://github.com/Sikisiii/Project-Flora.git
cd Project-Flora
python verify.py
```

The checker compares recorded transitions with the learning rule, tests the consistency of the geometry and brake reports, and checks the six calibration files against their recorded hashes. It reports the known brake failures on a successful run.

- [Rebuild the geometry and replay the motion](docs/reproduce.md) with CadQuery, NumPy and Blender.
- [Browse the mechanical source](lab/) or [inspect the motion rig](motion/rig.py).
- [Download text-free renders](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Stills.zip) or the [vertical cut](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Mechanical-Perceptron-Vertical.mp4). The films use Chinese captions and no voice-over.

## Manufacturing and assembly

Start with [the calibration guide](docs/bench.md) and [plate L](plates/L.3mf). It tests printed holes, slots and the read path before parts are committed to a larger build. Record actual measurements in a copy of [the blank log](calibration.csv).

The [bill of materials](cad/BOM.csv), [fixture list](cad/fixture-parts.csv), [assembly sequence](docs/assembly.zh.md) and [fit allocations](docs/fits.zh.md) accompany the model. Detailed shop notes are in Chinese. The full assembly includes machined metal parts, precision pins, bearings and springs. No printer commands are included.

## Current development status

| Evidence | Result |
|---|---|
| Exchange model | [243 valid STEP solids](results/exchange.json), including hardware envelopes |
| Normal motion | [304 discrete poses](results/sweep.json), 4,670 intersection operations, no unexpected overlap recorded |
| Forced checks | [98 specified cases](results/trip.json) matched the expected presence or absence of contact |
| Brake travel | [12 of 36 rows failed](results/brake_R12.csv), all at 20 rpm |
| Physical evidence | No coupon measurements, working prototype or physical learning demonstration in this release |

## Known limitations

![Rendered close-up of the release mechanism](media/brake.jpg)

The 36 brake rows represent nine distinct speed and preload combinations. They are not independent trials. No speed is certified safe. The plastic sector coupon can only show low-load static fit. It cannot establish impact strength or stopping distance.

The motion rig prescribes positions. Printed clearances, spring preload, friction, compliance, wear, simultaneous contacts and interrupted strokes still require measurements. A clear sampled path can miss a collision between samples.

## Roadmap

1. Measure plate L and keep the raw readings alongside instrument resolution and photos.
2. Use those measurements to review the Q return fixture and M static contact coupon.
3. Revisit the failed brake cases with measured inputs and an independent guarded test plan.
4. Once the mechanical gates pass review, test one correction, one unchanged answer and a reversal on the bench. Multi-input work comes later.

## Contributing

A useful issue starts with a part ID and a reproducible failure. Include the revision, starting state, expected behavior and what you observed. Separate simulation output from measured evidence. For geometry changes, include the generating code and a failing case that the change addresses. Please remove identifying metadata from photos and logs.

## License

[Hardware and CAD](LICENSES/CERN-OHL-P-2.0.txt) · CERN-OHL-P-2.0  
[Software](LICENSES/MIT.txt) · MIT  
[Original documentation, renders and animation preview](LICENSES/CC-BY-4.0.txt) · CC BY 4.0

Credit **Project Flora by ScottWorks**. Finished films are provided for viewing. Music, third-party assets and trademarks are excluded from the open licenses. See the [file-by-file scope](LICENSE).
