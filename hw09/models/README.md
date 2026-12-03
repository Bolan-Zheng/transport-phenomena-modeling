# COMSOL model archive

All four model files are available. They were created with COMSOL Multiphysics 6.4 (ClassKit License); opening and solving them requires compatible COMSOL software and an appropriate license.

| Model | Case | Companion results |
| --- | --- | --- |
| [HW9_Sphere_Re10_Results.mph](HW9_Sphere_Re10_Results.mph) | Baseline stationary 3D sphere, Re = 10 | [Sphere guide](../results/sphere/README.md) |
| [HW9_Sphere_Reynolds_Sweep.mph](HW9_Sphere_Reynolds_Sweep.mph) | Stationary sphere parameter sweep | [Retained Re = 0.1–500 data](../results/sphere/data/HW9_Sphere_Drag_Reynolds_Sweep.csv) |
| [HW9_Cylinder_Re10_Transient.mph](HW9_Cylinder_Re10_Transient.mph) | Transient 2D cylinder, Re = 10; 0–70 s | [Re = 10 coefficients](../results/cylinder/processed/HW9_Cylinder_Re10_Coefficients.csv) |
| [HW9_Cylinder_Re100_Transient.mph](HW9_Cylinder_Re100_Transient.mph) | Transient 2D cylinder, Re = 100; 0–7 s | [Re = 100 coefficients](../results/cylinder/processed/HW9_Cylinder_Re100_Coefficients.csv) |

## Before rerunning

Both `HW9_Cylinder_Re10_Transient.mph` and `HW9_Cylinder_Re100_Transient.mph` were intentionally saved **without computed solution data** because the full solved files were too large to upload. The uploaded files retain the model setup, but transient field solutions must be recomputed in COMSOL before field-based postprocessing or regenerating velocity plots. The separately exported coefficient CSVs and screenshots are preserved in [cylinder results](../results/cylinder/README.md).

The internal model settings and saved solution-state completeness of the sphere models were not independently inspected or re-solved in COMSOL during this repository review. Keep a copy before replacing existing solutions.

Check material properties, geometry selections, coefficient reference area, and study times against the [sphere](../results/sphere/README.md) or [cylinder](../results/cylinder/README.md) guide. In particular, the cylinder uses rho = 1 kg/m^3, mu = 0.001 Pa s and mean speed 0.1/1 m/s; its projected area is 2R*W, not pi*R^2. The sphere uses rho = 1000 kg/m^3, mu = 0.001 Pa s and projected area pi*R^2.

The sphere Re = 1000 stationary step failed to converge and may remain selectable in the saved sweep. Selectability does not make its last iterate valid; use only the eleven retained cases in the data table. Re = 500 was the last reported completed sweep point, not a demonstrated physical stability limit.

No guarantee of identical solver output across reruns, versions, meshes or tolerances is implied. The repository's raw exports and screenshots remain the record of the reported results. ClassKit restrictions still apply; no software, license file, or credentials are distributed. These model files are not the homework submission package.
