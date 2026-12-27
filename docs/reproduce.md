# Reproducing the snapshot

Use a disposable clone of tag `v0.1.0-alpha`. Scripts write to the local cad, plates, results and work directories. Keep raw measurements and downloaded reference files separate from regenerated output. No script connects to a printer.

## Read-only checks

Run `python verify.py` with Python 3.11 or later. This checks saved records, the 20-row truth table and hashes of six calibration files using only the standard library. It does not run a CAD kernel. The optional full STEP hash is checked only when that file exists.

[Witness-R12C.zip](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Witness-R12C.zip) contains the assembly at `cad/Witness_R12.step` and individual parts in assembly coordinates. Extract to a temporary folder and copy the STEP into the clone if desired. The R12 filename is retained so scripts can locate it. The revision in this tag is R12C.

## Motion and brake calculations

Extract [Motion.zip](https://github.com/Sikisiii/Project-Flora/releases/download/v0.1.0-alpha/Motion.zip) separately. Open `Mechanism.blend` in Blender 4.5 LTS. The two scenes share components. Choose Wide or Portrait, inspect frame 264 for a complete view, or play frames 1 through 1920. This is the 80-second source study. The 94.875-second films rearrange shots and include separate close-ups, captions and audio. Section masks, exploded offsets, idealized coils and camera motions are for clarity.

Copy only `results/mesh.json` from Motion.zip to the repository's results directory. The corresponding object map is already tracked. In a separate virtual environment with NumPy installed, run the following from the project root.

```sh
python motion/check.py
python lab/braking.py
python verify.py
```

The motion check samples both camera paths and all component transforms at 24 Hz. The brake calculation reads ring and dog positions from the mesh. The scalar in [stress.json](../results/stress.json) is an inherited torque assumption, not a measured quantity. The [brake input table](../results/brake.csv) is retained for the replicated comparison grid. The commands rewrite brake reports in your disposable clone.

For an editable animation rebuild, use a separate Python 3.11 environment with the Blender 4.5.4 `bpy` module and a compatible NumPy. Run `python motion/prepare.py`, then `python motion/bake.py`. The second script writes `work/Mechanism.blend`, reopens the scene and checks 14 poses per camera. Run them as scripts in a fresh process. The first resets Blender to an empty scene.

## Parametric hardware

[requirements.txt](../requirements.txt) records the original CAD environment. Use an isolated environment with wheels available for those versions. Blender is a separate environment. Preserve the distributed evidence before rebuilding.

```sh
python -m pip install -r requirements.txt
python lab/device.py emit
python lab/exchange.py
python lab/calibration.py
python lab/manufacture.py
python lab/sweep.py
python lab/trip.py
python lab/braking.py
```

- The device generator constructs nominal solids, checks selected fits and writes the parked STEP and motion meshes. Exchange exports individual parts and compares the STEP readback against the assembly.
- Calibration exports test rigs and coupons. Manufacture generates geometry-only layouts, including **unreleased experimental** plates. E is a separate regression adapter. Only L, Q and M are calibration candidates.
- Sweep checks sampled poses with the CAD kernel. Trip deliberately forces faults, so expected contact depends on the case. Review both reports, including the failed list.
- STEP and 3MF container dates, the tessellation and the order of exported faces can change file hashes. Compare dimensions, validity, volume, row counts and failed cases against an untouched clone. A changed model requires its own test plan.

The release checks exercise the supplied snapshot, motion replay and brake calculation. No fresh full CAD build or physical test is implied. See [evidence boundaries](evidence.md).
