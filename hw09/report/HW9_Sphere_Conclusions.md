# HW9 — Sphere-flow conclusions

## Model and baseline result

A stationary, incompressible laminar-flow model was constructed for a sphere of radius 0.05 m in a finite square channel. Water properties were rho = 1000 kg/m^3 and mu = 0.001 Pa s. The prescribed baseline conditions were no slip on the channel walls and sphere surface, a uniform normal inlet speed, and zero outlet traction. Reynolds number and drag coefficient were defined using the sphere diameter and projected area:

Re = rho U0 (2R) / mu; Cd = FD / (0.5 rho U0^2 pi R^2).

At the baseline Re = 10 (U0 = 1e-4 m/s), surface integration gave FD = 2.1124e-7 N and Cd = 5.3792. The pressure and viscous contributions were 7.7268e-8 N and 1.3397e-7 N, respectively. These constitute approximately 36.6% and 63.4% of the total drag.

## Velocity distribution and streamlines

The baseline velocity plots show a low-speed region near the upstream-facing sphere surface and a downstream velocity-deficit wake. Streamlines bend around the sphere, illustrating diversion of the flow around the obstacle. The sphere and channel walls impose zero velocity at their surfaces, and the channel cross-section shows lower speeds near the walls than in its interior. These features are consistent with the prescribed no-slip conditions and viscous flow around an obstacle.

The upstream low-speed region may appear wedge-shaped in a planar color plot; it should not be described as a geometrically defined triangular cone. An increase in wake length with Reynolds number has not been quantified from the supplied images and is not claimed here. Velocity-magnitude plots alone do not establish reverse flow, separation, or vortex shedding, and automatically rescaled colors should not be compared as equal absolute velocities across cases.

## Drag coefficient versus Reynolds number

![Drag coefficient versus Reynolds number](../results/sphere/figures/HW9_Sphere_Cd_vs_Re.png)

Across the retained sweep from Re = 0.1 to 500, Cd decreases from 470.17 to 0.70637, while the dimensional drag increases from 1.8464e-9 to 6.9348e-5 N. Thus, a decreasing drag coefficient does not imply a decreasing force: the reference dynamic pressure grows with the square of inlet speed.

At low Reynolds numbers the results approximately follow an inverse-Re trend but remain systematically above the Stokes prediction, Cd = 24/Re. For example, Cd Re is 47.017 at Re = 0.1 and 46.622 at Re = 0.2, compared with 24 for ideal Stokes flow. The offset is not constant over the full sweep. At larger Re the computed coefficient decreases more slowly than 24/Re, consistent with the increasing importance of inertial effects, which Stokes' law neglects. Stokes' law is therefore a low-Re reference, not an accurate prediction throughout the scanned range.

## Mesh and boundary-condition sensitivity

![Mesh and boundary-condition checks](../results/sphere/figures/HW9_Sphere_Validation_Re0p1.png)

At Re = 0.1, refining the mesh changed stress-integrated drag by only +0.41% and reaction drag by -0.52%. The two extraction methods differed by approximately 0.60% on the refined mesh. These checks suggest that neither the tested mesh refinement nor the chosen force-extraction method accounts for the much larger low-Re discrepancy from Stokes' law. Two meshes are not sufficient to demonstrate complete mesh independence, especially at higher Re.

Changing only the four outer side walls from no slip to slip reduced Cd from 472.09 to 333.14. Extending the upstream domain by 0.8 m, while retaining slip outer walls and keeping the sphere and outlet positions unchanged, reduced Cd further to 280.87. This is 17.0% above the Stokes value of 240. The geometry change required remeshing, so that comparison is not perfectly isolated from discretization changes.

Taken together, the tests support a substantial influence of the finite computational domain and imposed boundary conditions on the low-Re drag. The assigned no-slip channel differs from the unbounded uniform stream assumed in Stokes' derivation. Remaining discrepancy cannot be assigned uniquely to a single cause, and domain independence has not been demonstrated. Slip-wall and extended-domain cases are diagnostic comparisons, not replacements for the prescribed baseline channel.

## High-Re convergence limit encountered

Re = 500 was the last completed case reported before the failed Re = 1000 step in this sweep. At Re = 500, stress integration and reaction summation gave 6.9348e-5 N and 7.1198e-5 N, respectively, differing by 2.67%. This cross-check does not replace a high-Re mesh or time-dependent validation.

At Re = 1000 the stationary solver reached its maximum of 100 Newton iterations and explicitly returned an unconverged solution. Its final iterate is excluded from the drag curve even though COMSOL allowed the parameter to be selected and evaluated. No completed results are reported for the requested Re = 5000 or 10000 cases. This is a numerical convergence limitation under the chosen mesh, solver settings and parameter increments; it does not identify a physical transition threshold, establish the absence of a steady solution, or show that the converged higher-Re stationary solution would be dynamically stable.

## Overall conclusion

The model captures the baseline velocity deficit, streamline deflection and decreasing drag-coefficient trend over the retained Reynolds-number range. The systematic low-Re excess above Stokes' law is strongly sensitive to side-wall conditions and upstream domain extent, whereas the tested mesh refinement has a much smaller effect. At higher Reynolds numbers, inertia also limits the applicability of Stokes' law. Consequently, disagreement with 24/Re should be interpreted in light of differing physical assumptions and numerical limitations, rather than automatically as an error in the drag-force formula.

## Data provenance

All numerical values were transcribed at the precision displayed in the supplied COMSOL screenshots. The exact refined-mesh preset and element count were not documented in those screenshots. No missing force components were invented. See the [sphere results guide](../results/sphere/README.md) for figures, CSV data and definitions, and the [plotting script](../src/plot_sphere_drag.py) for chart reproduction. These notes cover the sphere-flow portion only, not the separate cylinder-flow model.
