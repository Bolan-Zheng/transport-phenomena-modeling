# Advanced Transport Phenomena Course Project — Modeling

COMSOL simulations, Python numerical modeling, and result verification for Advanced Transport Phenomena coursework. Models were created with COMSOL Multiphysics 6.4 (ClassKit License).

## Repository layout

| Path | Purpose |
| --- | --- |
| [hw09/models/](hw09/models/) | COMSOL `.mph` models |
| [hw09/src/](hw09/src/) | Python postprocessing scripts |
| [hw09/results/](hw09/results/) | Screenshots, generated figures, exported/transcribed data, and a detailed results guide |
| [hw09/report/](hw09/report/) | Repository analysis and discussion; separate from the homework submission PDF |

## Homework 9

### Part 1 — Flow past a sphere

- [Baseline Re = 10 model](hw09/models/HW9_Sphere_Re10_Results.mph) and [Reynolds-number sweep model](hw09/models/HW9_Sphere_Reynolds_Sweep.mph).
- Reported sweep data cover Re = 0.1–500. The unconverged Re = 1000 iterate is excluded from the valid-results CSV and curve.
- Four baseline flow screenshots, two generated comparison charts, and low-Re mesh/boundary/domain sensitivity checks are available.
- [Detailed sphere discussion](hw09/report/HW9_Sphere_Conclusions.md) and [data, definitions, provenance and limitations](hw09/results/README.md#part-1--sphere-drag-data-and-figures).
- The low-Re refinement check is not a complete mesh-independence study and does not validate the high-Re mesh.

### Part 2 — Transient flow past a cylinder

The Re = 100 case uses a 2D time-dependent model with rho = 1 kg/m^3, mu = 0.001 Pa s, cylinder diameter 0.1 m and mean inlet velocity 1 m/s.

Four [Re = 100 screenshots and brief descriptions](hw09/results/README.md#part-2--transient-cylinder-flow-re--100) are available: lift history, drag history, zoomed drag history, and velocity magnitude at 7 s. The later force histories show approximately periodic behavior; screenshot-based numerical estimates are approximate.

Three [Re = 10 comparison screenshots](hw09/results/README.md#re--10-comparison) are also available: lift history, drag history and velocity magnitude at 70 s. With mean inlet velocity 0.1 m/s, startup fluctuations decay and the coefficients approach approximately CL = 0.079 and CD = 8.4, without the sustained periodic oscillations seen at Re = 100.

The two solved cylinder `.mph` files are not uploaded because the user reports that their sizes prevent the attempted upload; they should be kept in local backups. No exported cylinder coefficient time-series data are available. The repository therefore documents screenshot-level results and settings, not a complete reproducible cylinder solver archive. No cylinder mesh- or time-step-independence claim is made.

## Reproducing the sphere charts

With Python, NumPy and Matplotlib installed, run from the repository root:

```bash
python hw09/src/plot_sphere_drag.py
```

This regenerates the sphere charts from the CSV files; it does not solve COMSOL models. The cylinder figures are original screenshots rather than script-generated curves.

## Software and submission notes

COMSOL is required to open and solve the `.mph` models; the repository does not include the software or a license. ClassKit use is limited to authorized coursework. Do not commit credentials, license files, or temporary lock files. Course-provided assignment documents are not included.

The models are retained as working/reproducibility files, not as the submission package. The instructor requests discussion and relevant plot screenshots rather than full simulation files or COMSOL-generated reports. The separately prepared homework submission PDF is not added here.
