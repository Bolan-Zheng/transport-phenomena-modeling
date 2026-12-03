# Sphere results

The sphere CSV files were transcribed from COMSOL result-table screenshots, not exported directly from the solver. Values retain the displayed precision; no extra precision or new simulations are implied.

## Files

- [HW9_Sphere_Drag_Reynolds_Sweep.csv](data/HW9_Sphere_Drag_Reynolds_Sweep.csv): eleven original-channel cases, Re = 0.1 to 500. Total, pressure, viscous and reaction forces are in N; Cd is dimensionless. Pressure/viscous contributions at Re = 500 were not supplied and are left blank, not inferred or set to zero.
- [HW9_Sphere_Validation_Re0p1.csv](data/HW9_Sphere_Validation_Re0p1.csv): four sequential mesh/boundary/domain checks at Re = 0.1.
- [HW9_Sphere_Cd_vs_Re.png](figures/HW9_Sphere_Cd_vs_Re.png) / [SVG](figures/HW9_Sphere_Cd_vs_Re.svg): original-channel drag curve and the Stokes low-Re reference.
- [HW9_Sphere_Validation_Re0p1.png](figures/HW9_Sphere_Validation_Re0p1.png) / [SVG](figures/HW9_Sphere_Validation_Re0p1.svg): stress- and reaction-based coefficients for the four checks.

The two Python-generated sphere chart PNGs are 300 dpi. SVG files retain vector graphics and text for resizing. Titles, axis labels, legends and explanatory notes are included in both formats.

## Screenshot index

| File | Content |
| --- | --- |
| [HW9_Re10_Velocity_Longitudinal.png](figures/HW9_Re10_Velocity_Longitudinal.png) | Re = 10 velocity magnitude on the longitudinal plane through the sphere center. |
| [HW9_Re10_Velocity_Transverse.png](figures/HW9_Re10_Velocity_Transverse.png) | Re = 10 velocity magnitude on the transverse plane through the sphere center. |
| [HW9_Re10_Streamlines.png](figures/HW9_Re10_Streamlines.png) | Re = 10 streamlines across the channel. |
| [HW9_Re10_Velocity_Streamlines_Closeup.png](figures/HW9_Re10_Velocity_Streamlines_Closeup.png) | Close-up of the sphere with velocity magnitude and streamlines overlaid. |

## Definitions and conditions

Re = rho0 U0 (2R) / mu0; Cd = FD / (0.5 rho0 U0^2 pi R^2).

R = 0.05 m; rho0 = 1000 kg/m^3; mu0 = 0.001 Pa s. The original domain is x = 0 to 2.2 m and y,z = 0 to 1 m. The sphere center is (0.2, 0.5, 0.5) m. The inlet prescribes normal speed U0; the outlet uses zero traction (pressure set to zero, normal-flow and backflow-suppression options disabled). The original side walls and the sphere are no-slip. Sphere boundaries 6-13 are selected together for force extraction.

Stress-integrand expression for the body force in x:

```text
p*nx-mu0*(2*ux*nx+(uy+vx)*ny+(uz+wx)*nz)
```

Pressure contribution is `p*nx`; the remainder is viscous. Reaction force is `-reacf(u)`, evaluated by summation over nodes on the combined sphere selection. Reaction Cd values in the comparison figure are derived from the reaction/stress force ratio and the displayed stress-based Cd (rounded inputs).

## Interpretation and limitations

- In the original channel at Re = 0.1, refinement changed stress drag from 1.8464e-9 to 1.8539e-9 N (+0.41%) and reaction force from 1.8748e-9 to 1.8650e-9 N (-0.52%). This is a two-mesh sensitivity check, not a complete convergence study. The exact refined preset and element count were not captured in the supplied screenshots and remain unverified.
- On the refined mesh, replacing only the four side walls by Slip changed Cd from 472.09 to 333.14. The sphere remained no-slip.
- Moving the inlet upstream to x = -0.8 m, with the sphere and outlet unchanged, further changed Cd to 280.87. The geometry change requires remeshing, so the inlet-distance comparison is not perfectly isolated from mesh changes.
- At Re = 0.1 the Stokes value is 240. The extended/slip case is still 17.0% higher; an unbounded-domain limit has not been demonstrated.
- The checks support sensitivity to boundary conditions and finite-domain extent. They do not justify treating Slip as the correct wall model for a physical no-slip channel, nor replacing the original sweep with these diagnostic cases.
- Stokes' 24/Re is a low-Re, unbounded-uniform-flow reference, not a prediction across the entire plotted range.
- Screenshot rounding can cause small differences between summed components and total force. The script checks consistency within 0.01%.

## Higher-Re extension

The supplied extended table adds Re = 500 with FD = 6.9348e-5 N, reaction drag = 7.1198e-5 N and Cd = 0.70637. It precedes the failed Re = 1000 step in the reported sweep. Force-extraction methods differ by 2.67% at Re = 500; the low-Re mesh check does not establish mesh independence at this higher Re.

Re = 1000 reached 100 Newton iterations and the stationary solver reported: "Maximum number of Newton iterations reached" and "Returned solution is not converged." Although the parameter remained selectable and its final iterate could be evaluated, it is excluded from the valid-results CSV and curve. Re = 5000 and 10000 were requested but no completed results were supplied; they are not plotted. The failure is specific to this mesh, solver and parameter-stepping configuration, not proof of a physical critical Reynolds number or a universal convergence ceiling.

See [HW9_Sphere_Conclusions.md](../../report/HW9_Sphere_Conclusions.md) for conclusions and limitations.

Reproduce figures using `python hw09/src/plot_sphere_drag.py` with numpy and matplotlib installed. No COMSOL solve is performed.

