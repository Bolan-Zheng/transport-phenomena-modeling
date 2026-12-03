# Homework 9 results

Results are grouped by physical model, with source data separated from derived outputs. All figure entries are links; original screenshots retain their titles, axes, and color scales.

| Collection | Data | Figures | Discussion |
| --- | --- | --- | --- |
| [Part 1: sphere](sphere/README.md) | [Two screenshot-transcribed tables](sphere/data/) | [Four flow screenshots and two PNG/SVG comparison charts](sphere/figures/) | [Sphere conclusions](../report/HW9_Sphere_Conclusions.md) |
| [Part 2: cylinder](cylinder/README.md) | [Four raw COMSOL exports](cylinder/raw/) and [three processed CSVs](cylinder/processed/) | [Four Re = 100 and three Re = 10 screenshots](cylinder/figures/) | [Cylinder conclusions](../report/HW9_Cylinder_Conclusions.md) |

Sphere sweep data retain Re = 0.1–500 only; the failed Re = 1000 iterate is not a valid result. Blank pressure/viscous entries at Re = 500 mean unavailable, not zero.

Cylinder processed histories merge matching time samples without interpolation or smoothing. Summary means are time-weighted over documented late-time windows; frequencies are approximate crossing-based estimates, not a convergence assessment. See the cylinder guide for definitions and numerical values.

The [model archive](../models/README.md) contains all four `.mph` files. The [postprocessing guide](../src/README.md) documents regeneration and checks. No homework submission PDF is included.
