# Homework 9 results

This folder contains the sphere-flow data and figures (Part 1) and cylinder-flow screenshots (Part 2).

## Part 1 — Sphere drag data and figures

The sphere CSV files were transcribed from the user's COMSOL result-table screenshots, not exported directly from the solver. Values retain the displayed precision; no extra precision or new simulations are implied.

### Files

- [HW9_Sphere_Drag_Reynolds_Sweep.csv](HW9_Sphere_Drag_Reynolds_Sweep.csv): eleven original-channel cases, Re = 0.1 to 500. Total, pressure, viscous and reaction forces are in N; Cd is dimensionless. Pressure/viscous contributions at Re = 500 were not supplied and are left blank, not inferred or set to zero.
- [HW9_Sphere_Validation_Re0p1.csv](HW9_Sphere_Validation_Re0p1.csv): four sequential mesh/boundary/domain checks at Re = 0.1.
- [HW9_Sphere_Cd_vs_Re.png](HW9_Sphere_Cd_vs_Re.png) / [SVG](HW9_Sphere_Cd_vs_Re.svg): original-channel drag curve and the Stokes low-Re reference.
- [HW9_Sphere_Validation_Re0p1.png](HW9_Sphere_Validation_Re0p1.png) / [SVG](HW9_Sphere_Validation_Re0p1.svg): stress- and reaction-based coefficients for the four checks.

The two Python-generated sphere chart PNGs are 300 dpi. SVG files retain vector graphics and text for resizing. Titles, axis labels, legends and explanatory notes are included in both formats.

### Screenshot index

| File | Content |
| --- | --- |
| [HW9_Re10_Velocity_Longitudinal.png](HW9_Re10_Velocity_Longitudinal.png) | Re = 10 velocity magnitude on the longitudinal plane through the sphere center. |
| [HW9_Re10_Velocity_Transverse.png](HW9_Re10_Velocity_Transverse.png) | Re = 10 velocity magnitude on the transverse plane through the sphere center. |
| [HW9_Re10_Streamlines.png](HW9_Re10_Streamlines.png) | Re = 10 streamlines across the channel. |
| [HW9_Re10_Velocity_Streamlines_Closeup.png](HW9_Re10_Velocity_Streamlines_Closeup.png) | Close-up of the sphere with velocity magnitude and streamlines overlaid. |

### Definitions and conditions

Re = rho0 U0 (2R) / mu0; Cd = FD / (0.5 rho0 U0^2 pi R^2).

R = 0.05 m; rho0 = 1000 kg/m^3; mu0 = 0.001 Pa s. The original domain is x = 0 to 2.2 m and y,z = 0 to 1 m. The sphere center is (0.2, 0.5, 0.5) m. The inlet prescribes normal speed U0; the outlet uses zero static gauge pressure. The original side walls and the sphere are no-slip. Sphere boundaries 6-13 are selected together for force extraction.

Stress-integrand expression for the body force in x:

```text
p*nx-mu0*(2*ux*nx+(uy+vx)*ny+(uz+wx)*nz)
```

Pressure contribution is `p*nx`; the remainder is viscous. Reaction force is `-reacf(u)`, evaluated by summation over nodes on the combined sphere selection. Reaction Cd values in the comparison figure are derived from the reaction/stress force ratio and the displayed stress-based Cd (rounded inputs).

### Interpretation and limitations

- In the original channel at Re = 0.1, refinement changed stress drag from 1.8464e-9 to 1.8539e-9 N (+0.41%) and reaction force from 1.8748e-9 to 1.8650e-9 N (-0.52%). This is a two-mesh sensitivity check, not a complete convergence study. The exact refined preset and element count were not captured in the supplied screenshots and remain unverified.
- On the refined mesh, replacing only the four side walls by Slip changed Cd from 472.09 to 333.14. The sphere remained no-slip.
- Moving the inlet upstream to x = -0.8 m, with the sphere and outlet unchanged, further changed Cd to 280.87. The geometry change requires remeshing, so the inlet-distance comparison is not perfectly isolated from mesh changes.
- At Re = 0.1 the Stokes value is 240. The extended/slip case is still 17.0% higher; an unbounded-domain limit has not been demonstrated.
- The checks support sensitivity to boundary conditions and finite-domain extent. They do not justify treating Slip as the correct wall model for a physical no-slip channel, nor replacing the original sweep with these diagnostic cases.
- Stokes' 24/Re is a low-Re, unbounded-uniform-flow reference, not a prediction across the entire plotted range.
- Screenshot rounding can cause small differences between summed components and total force. The script checks consistency within 0.01%.

### Higher-Re extension

The supplied extended table adds Re = 500 with FD = 6.9348e-5 N, reaction drag = 7.1198e-5 N and Cd = 0.70637. It precedes the failed Re = 1000 step in the reported sweep. Force-extraction methods differ by 2.67% at Re = 500; the low-Re mesh check does not establish mesh independence at this higher Re.

Re = 1000 reached 100 Newton iterations and the stationary solver reported: "Maximum number of Newton iterations reached" and "Returned solution is not converged." Although the parameter remained selectable and its final iterate could be evaluated, it is excluded from the valid-results CSV and curve. Re = 5000 and 10000 were requested but no completed results were supplied; they are not plotted. The failure is specific to this mesh, solver and parameter-stepping configuration, not proof of a physical critical Reynolds number or a universal convergence ceiling.

See [HW9_Sphere_Conclusions.md](../report/HW9_Sphere_Conclusions.md) for report-ready conclusions and limitations.

Reproduce figures using `python hw09/src/plot_sphere_drag.py` with numpy and matplotlib installed. No COMSOL solve is performed.

## Part 2 — Transient cylinder flow, Re = 100

The four PNGs below are original COMSOL screenshots, renamed without modifying their image contents. They show the corrected case with dynamic viscosity 0.001 Pa s and mean inlet velocity 1 m/s. They are not the earlier diagnostic run with viscosity 0.01 Pa s and velocity 10 m/s.

### Conditions and coefficient definitions

| Quantity | Value |
| --- | --- |
| Channel length, L | 2.2 m |
| Channel height, H | 0.41 m |
| Cylinder radius, R | 0.05 m |
| Cylinder center | (0.2, 0.2) m |
| Out-of-plane width, W | 1 m (not geometrically modeled) |
| Density, rho0 | 1 kg/m^3 |
| Dynamic viscosity, mu0 | 0.001 Pa s |
| Mean inlet velocity, U_mean | 1 m/s |
| Diameter-based Reynolds number | 100 |
| Study | 2D, Laminar Flow, Time Dependent, 0–7 s |
| Mesh | Physics-controlled, Finer |

The channel walls and cylinder are no-slip. The inlet is a smoothly ramped parabolic profile; the outlet uses zero gauge pressure.

```text
U_mean = ReD*mu0/(rho0*2*R)
U_in(y,t) = 6*U_mean*y*(H-y)/H^2*step1(t[1/s])
```

The step function has location 0.05 and transitions from 0 to 1. The coefficient normalization is CL = FL/(0.5*rho0*U_mean^2*(2*R*W)) and CD = FD/(0.5*rho0*U_mean^2*(2*R*W)); it uses cylinder projected area, not the sphere area pi*R^2.

Reaction forces are evaluated on the combined cylinder boundaries 5–8 using an Integral dataset and the tutorial expressions:

```text
CL integrand: -2*reacf(v)[N/m^2]*W/(spf.rho*U_mean^2*(2*R*W))
CD integrand: -2*reacf(u)[N/m^2]*W/(spf.rho*U_mean^2*(2*R*W))
```

Reference workflow: [COMSOL — Flow Past a Cylinder](https://doc.comsol.com/6.4/doc/com.comsol.help.models.mph.cylinder_flow/cylinder_flow.html).

### Screenshot index

| File | Content |
| --- | --- |
| [HW9_Cylinder_Re100_Lift.png](HW9_Cylinder_Re100_Lift.png) | Lift coefficient over 0–7 s; oscillations grow and become approximately periodic. |
| [HW9_Cylinder_Re100_Drag.png](HW9_Cylinder_Re100_Drag.png) | Drag coefficient over 0–7 s, including startup and the later periodic response. |
| [HW9_Cylinder_Re100_Drag_Zoom.png](HW9_Cylinder_Re100_Drag_Zoom.png) | The same drag result with a zoomed display (approximately 2.5–7 s); no additional solve or smoothing. |
| [HW9_Cylinder_Re100_Velocity_t7s.png](HW9_Cylinder_Re100_Velocity_t7s.png) | Velocity magnitude at t = 7 s, with the channel, alternating wake pattern, coordinates and color scale. |

### Brief observations

- Lift: later oscillations are approximately -0.90 to +0.86, with a visually estimated period of 0.34–0.35 s (about 2.9 Hz).
- Drag: after startup, small periodic variations occur around approximately 3.16; later values are approximately 3.14–3.18.
- The visually estimated drag period is about 0.17 s, approximately half the lift period.
- The winding, alternating wake pattern is consistent with the periodic force histories. Colors show speed magnitude, not vorticity sign or rotation direction.

### Re = 10 comparison

The same geometry, material properties, mesh and boundary-condition types were retained. ReD was reduced to 10, giving U_mean = 0.1 m/s with rho0 = 1 kg/m^3 and mu0 = 0.001 Pa s. The time-dependent calculation used output times `range(0,0.2,70)` and was extended to 70 s to allow the slower flow to settle.

| File | Content |
| --- | --- |
| [HW9_Cylinder_Re10_Lift.png](HW9_Cylinder_Re10_Lift.png) | Lift coefficient over 0–70 s; startup oscillations decay and the coefficient approaches approximately 0.079. |
| [HW9_Cylinder_Re10_Drag.png](HW9_Cylinder_Re10_Drag.png) | Drag coefficient over 0–70 s; the startup response settles to approximately 8.4. |
| [HW9_Cylinder_Re10_Velocity_t70s.png](HW9_Cylinder_Re10_Velocity_t70s.png) | Velocity magnitude at t = 70 s; the wake is approximately straight rather than alternating as in the Re = 100 snapshot. |

At the plotted resolution, the force coefficients are essentially constant after approximately 10 s, with no sustained periodic oscillation visible. In contrast, the Re = 100 force histories retain periodic oscillations. Together with the wake snapshots, this supports suppression of periodic vortex shedding when Re is reduced to 10 for this configuration. The small nonzero lift is consistent with the cylinder center at y = 0.2 m being offset from the channel midline at y = 0.205 m.

These are approximate screenshot readings, not statistics calculated from exported time series. The two velocity figures use different color-bar ranges; colors indicate speed magnitude and cannot by themselves establish rotation direction. The larger Re = 10 drag coefficient does not imply a larger drag force, because the normalizing velocity is ten times smaller.

### Sampling, provenance and status

- For Re = 100, output times were `range(0,0.2,3.4) range(3.5,0.02,7)`, with solver steps set to Intermediate. Coarse early output produces angular/aliased traces; the change in plotted point density at 3.5 s is not a sudden physical transition.
- All numerical estimates above are read approximately from screenshots, not computed from exported time-series data. No cylinder time-series CSV has been uploaded.
- These plots provide a qualitative check, not a cylinder mesh- or time-step-independence study.
- Both the Re = 100 (0–7 s) and Re = 10 (0–70 s) screenshot sets are available; the low-Re comparison does not locate a critical Reynolds number.
- Neither cylinder `.mph` file is uploaded: the user reports that both solved transient models are too large for the attempted upload. Keep the Re = 100 and Re = 10 models in local backups. The screenshots and documented settings are available here, but they are not substitutes for the full transient solutions and do not enable exact solver-level reproduction. No model file was deleted or modified by the screenshot renames.
- This README is a repository results guide. The separately prepared homework submission PDF is not included in this update.
