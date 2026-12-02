# Advanced Transport Phenomena Course Project — Modeling

COMSOL simulations, Python numerical modeling, and result verification for Advanced Transport Phenomena coursework.

## Repository layout

| Path | Purpose |
| --- | --- |
| `hw09/models/` | COMSOL `.mph` models |
| `hw09/src/` | Exported COMSOL Java code and Python scripts |
| `hw09/results/` | Figures and exported numerical data |
| `hw09/report/` | Original reports and discussion |

## Homework 9

The project covers flow past a sphere and transient flow past a cylinder. The current upload is an initial sphere-flow model created with COMSOL Multiphysics 6.4 (ClassKit License). Solver convergence, drag coefficients, and mesh independence have not yet been verified in this repository.

Open `hw09/models/HW9_Sphere_Re10.mph` in a compatible, licensed COMSOL installation. Java source, results, and reports will be added as work progresses; `.gitkeep` files only preserve the empty directories.

COMSOL is required to solve the model; the repository does not include the software or a license. ClassKit use is limited to authorized coursework. Do not commit credentials, license files, or temporary lock files. Course-provided assignment documents are not included.
