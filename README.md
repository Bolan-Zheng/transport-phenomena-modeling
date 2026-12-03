# Advanced Transport Phenomena — Modeling

COMSOL modeling and Python postprocessing for Advanced Transport Phenomena coursework. Homework 9 compares finite-channel flow past a sphere with transient flow past a cylinder. Models were created in COMSOL Multiphysics 6.4 (ClassKit License); coefficient exports identify version 6.4.0.429.

## Homework 9 at a glance

| Study | Available results | Main finding | Discussion |
| --- | --- | --- | --- |
| Part 1: sphere, stationary 3D | Eleven retained cases, Re = 0.1–500; four baseline flow images; two comparison charts; low-Re sensitivity checks | Drag coefficient decreases with Re. The low-Re excess over Stokes' law is strongly sensitive to wall conditions and upstream domain extent. | [Sphere conclusions](hw09/report/HW9_Sphere_Conclusions.md) |
| Part 2: cylinder, transient 2D | Re = 10 and 100 models; four original coefficient CSVs; seven screenshots; merged histories and computed statistics | Re = 10 approaches constant force coefficients; Re = 100 sustains approximately periodic lift and drag. | [Cylinder conclusions](hw09/report/HW9_Cylinder_Conclusions.md) |

The unconverged sphere Re = 1000 iterate is excluded. A completed solve is not, by itself, evidence of mesh independence or physical stability; neither study includes a complete mesh/time-step-independence assessment.

## Sphere drag normalization

Equation (2) in the [HW9 assignment prompt](hw09/Homework%209.pdf) contains an extra factor of 2 in the denominator's sphere-area term (`2*pi*R^2`). The sphere's projected area is `pi*R^2`, so this repository follows Equation (1): `CD = 2*FD/(rho*U0^2*pi*R^2)`, consistent with the Stokes reference `CD = 24/Re`. This is a note on the assignment's typographical inconsistency; the existing calculations, data and figures are unchanged, and the original assignment PDF is retained unmodified.

## Repository guide

| Location | Contents |
| --- | --- |
| [Models](hw09/models/README.md) | Four `.mph` files, case settings, and rerun notes |
| [Results index](hw09/results/README.md) | Separate sphere/cylinder collections; links rather than embedded images |
| [Sphere data and figures](hw09/results/sphere/README.md) | Screenshot-transcribed force tables, flow screenshots, and generated PNG/SVG charts |
| [Cylinder data and figures](hw09/results/cylinder/README.md) | Unmodified COMSOL exports, processed CSVs, force histories, and velocity snapshots |
| [Discussion](hw09/report/) | Repository conclusions, separate from the homework submission PDF |
| [Postprocessing](hw09/src/README.md) | Scripts, requirements, and validation commands |

## Reproduce and check the exported data

From the repository root, with Python 3.10 or newer:

```bash
python hw09/src/analyze_cylinder.py --check
python -m unittest discover -s hw09/src -p 'test_*.py'
```

The cylinder check needs only Python's standard library. It verifies the raw time grids and compares the committed processed CSVs with fresh calculations. To regenerate those CSVs, omit `--check`.

To regenerate the two sphere charts:

```bash
python -m pip install -r hw09/src/requirements.txt
python hw09/src/plot_sphere_drag.py
```

These commands postprocess existing data; they do not run COMSOL or regenerate the original screenshots. Sphere tables retain screenshot precision, whereas cylinder histories are direct COMSOL exports. The [results guides](hw09/results/README.md) explain provenance and limitations.

## Software and submission notes

Opening and solving `.mph` files requires COMSOL and an appropriate license; neither software nor license files are included. Both cylinder `.mph` files were saved without computed solution data because the full solved files were too large to upload. Recompute them in COMSOL to regenerate transient field solutions; the separately exported coefficient CSVs and screenshots remain available. The saved solution-state completeness of the sphere models has not been independently verified in COMSOL during this repository review. Consult the [model guide](hw09/models/README.md) before rerunning or interpreting selectable parameter values.

ClassKit use is limited to authorized coursework. Do not commit credentials, license files, or COMSOL temporary lock files. The course-provided HW9 assignment prompt is included for context; it is distinct from the separately prepared submission report. The instructor's submission is a separately prepared discussion with relevant plot screenshots, not this model archive or a COMSOL-generated report. The homework submission PDF is intentionally not stored here.
