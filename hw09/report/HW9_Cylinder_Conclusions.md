# HW9 — Cylinder-flow conclusions

## Model and comparison

A two-dimensional, incompressible transient model was used for a cylinder of diameter 0.1 m in a 2.2 m by 0.41 m channel. Density was 1 kg/m^3 and dynamic viscosity was 0.001 Pa s. A ramped parabolic inlet, no-slip channel/cylinder surfaces, and a zero-gauge-pressure outlet were retained in both cases. Mean inlet speeds of 0.1 and 1 m/s give diameter-based Re = 10 and 100, respectively.

Lift and drag coefficients use the mean inlet speed and cylinder projected area, 2R*W, with reference width W = 1 m. They were extracted using reaction-force operators on the combined cylinder boundary. The [results guide](../results/cylinder/README.md) documents the expressions, output sampling, data files, and all seven figures. The workflow follows the [COMSOL Flow Past a Cylinder tutorial](https://doc.comsol.com/6.4/doc/com.comsol.help.models.mph.cylinder_flow/cylinder_flow.html); the numerical values below are calculated from this repository's own exported histories, not taken from a reference benchmark.

## Re = 10: approach to a steady response

The [lift history](../results/cylinder/figures/HW9_Cylinder_Re10_Lift.png) and [drag history](../results/cylinder/figures/HW9_Cylinder_Re10_Drag.png) show startup overshoots followed by decaying fluctuations. In the 50–70 s interval, the time-weighted means are CL = 0.078628 and CD = 8.434810, with no resolved sustained oscillation. The [velocity field at 70 s](../results/cylinder/figures/HW9_Cylinder_Re10_Velocity_t70s.png) has an approximately straight downstream velocity-deficit wake, supporting a steady late-time response.

The small nonzero lift is consistent with the cylinder center at y = 0.2 m being offset from the channel midline, y = 0.205 m. Exact zero lift is therefore not required by geometric symmetry. A separate symmetry/mesh comparison would be needed to quantify numerical contributions to this offset.

## Re = 100: periodic force response and alternating wake

The [lift history](../results/cylinder/figures/HW9_Cylinder_Re100_Lift.png) develops approximately periodic oscillations. Over 4–7 s, sampled CL ranges from -0.903451 to 0.869222. Upward mean-crossing times give an approximate lift frequency of 2.906 Hz, equivalent to a period of about 0.344 s and St = f*(2R)/U_mean = 0.2906.

The [full drag history](../results/cylinder/figures/HW9_Cylinder_Re100_Drag.png) and [zoomed drag history](../results/cylinder/figures/HW9_Cylinder_Re100_Drag_Zoom.png) show smaller fluctuations around a time-weighted mean CD = 3.160429. Sampled CD ranges from 3.133052 to 3.185240 over the same interval. Its estimated frequency is 5.828 Hz, approximately twice the lift frequency, consistent with the streamwise response repeating for shedding from either side while lift changes sign.

The [velocity magnitude at 7 s](../results/cylinder/figures/HW9_Cylinder_Re100_Velocity_t7s.png) shows a winding, alternating wake. Together with the repeatable force oscillations, this is consistent with periodic vortex shedding. Speed magnitude alone does not show the sign of vorticity or establish rotation direction, so the snapshot is interpreted alongside the force histories.

## Overall conclusion and limitations

For the modeled channel, lowering Re from 100 to 10 changes the late-time response from approximately periodic forces and an alternating wake to nearly constant forces and an approximately straight wake. Although CD is larger at Re = 10, the derived mean drag for W = 1 m is smaller: approximately 0.0042174 N versus 0.15802 N at Re = 100, because the coefficient normalization contains U_mean squared. Stokes' 24/Re law for an isolated sphere is not an appropriate quantitative cylinder comparison.

These findings establish the observed contrast between the two computed cases, not a critical Reynolds number or an exact benchmark match. The finite no-slip channel and off-center cylinder matter. Neither mesh independence nor time-step independence has been demonstrated, and no new COMSOL solve was performed during the repository review.

Statistics use the [original CSV exports](../results/cylinder/raw/) and the reproducible [summary CSV](../results/cylinder/processed/HW9_Cylinder_Summary.csv). Means are time-weighted by trapezoidal integration; extrema are sampled values; frequency estimates interpolate mean crossings. The Re = 100 mean lift (-0.004237) is a finite-window mean, not an exact cycle average. Coarse startup output is insufficient for a reliable early-time frequency estimate; the sampling change at 3.5 s is not interpreted as a physical discontinuity. The two velocity plots also use different color scales.
