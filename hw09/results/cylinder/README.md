# Cylinder results — transient 2D flow

Two cases use the same finite-channel geometry and material properties, changing the target diameter-based Reynolds number. The original COMSOL CSV exports and seven screenshots are retained unchanged. Derived histories and statistics are stored separately.

## Conditions and definitions

| Quantity | Both cases | Re = 10 | Re = 100 |
| --- | --- | --- | --- |
| Channel length and height | L = 2.2 m; H = 0.41 m | — | — |
| Cylinder radius and center | R = 0.05 m; (x, y) = (0.2, 0.2) m | — | — |
| Out-of-plane reference width | W = 1 m; not geometrically modeled | — | — |
| Density and dynamic viscosity | rho0 = 1 kg/m^3; mu0 = 0.001 Pa s | — | — |
| Mean inlet velocity | U_mean = ReD*mu0/(rho0*2*R) | 0.1 m/s | 1 m/s |
| Time coverage | Time-dependent Laminar Flow | 0–70 s | 0–7 s |
| Exported samples per coefficient | Matching lift/drag time grids | 351 | 194 |
| Statistics interval | Late-time window, not the entire startup record | 50–70 s | 4–7 s |

Walls and cylinder are no-slip; the outlet uses zero gauge pressure. The inlet prescribes a parabolic profile with a smoothed startup:

```text
U_in(y,t) = 6*U_mean*y*(H-y)/H^2*step1(t[1/s])
```

The step function changes from 0 to 1 with location 0.05. The cylinder center is 0.005 m below the channel midline. The documented setup uses the physics-controlled Finer mesh, BDF with maximum order 2, and Intermediate solver steps. These settings have not been independently re-solved during repository review.

Coefficients use the final prescribed mean speed and projected area A = 2*R*W = 0.1 m^2:

```text
ReD = rho0*U_mean*(2*R)/mu0
CL = FL/(0.5*rho0*U_mean^2*A)
CD = FD/(0.5*rho0*U_mean^2*A)
```

Reaction-force extraction uses an Integral dataset on the combined cylinder boundaries 5–8, with Line geometry and Auto method. The point-graph integrands follow the [COMSOL 6.4 cylinder tutorial](https://doc.comsol.com/6.4/doc/com.comsol.help.models.mph.cylinder_flow/cylinder_flow.html):

```text
CL: -2*reacf(v)[N/m^2]*W/(spf.rho*U_mean^2*(2*R*W))
CD: -2*reacf(u)[N/m^2]*W/(spf.rho*U_mean^2*(2*R*W))
```

## CSV index and provenance

| Case | Original COMSOL exports | Processed history |
| --- | --- | --- |
| Re = 10 | [Lift](raw/HW9_Cylinder_Re10_Lift.csv), [drag](raw/HW9_Cylinder_Re10_Drag.csv) | [time_s, CL, CD](processed/HW9_Cylinder_Re10_Coefficients.csv) |
| Re = 100 | [Lift](raw/HW9_Cylinder_Re100_Lift.csv), [drag](raw/HW9_Cylinder_Re100_Drag.csv) | [time_s, CL, CD](processed/HW9_Cylinder_Re100_Coefficients.csv) |
| Summary | Derived from the four exports above | [Window statistics and derived mean drag](processed/HW9_Cylinder_Summary.csv) |

Raw files preserve COMSOL metadata, numeric precision and original bytes. Each has two numeric columns: time in seconds and a dimensionless coefficient; lines starting with `%` are metadata. The metadata `Dimension,1` describes the exported curve, not the dimensionality of the flow model. Processed histories retain the numeric tokens and join only identical time grids; no points are interpolated, smoothed, dropped, or forced to zero. Printed precision does not imply corresponding physical accuracy.

For Re = 10, output times were `range(0,0.2,70)`. For Re = 100, they were `range(0,0.2,3.4) range(3.5,0.02,7)`: coarse early samples can make startup traces angular or alias oscillations. The density change at 3.5 s is an output-sampling change, not evidence of an abrupt physical transition. Output intervals are not identical to the solver's adaptive internal steps.

## CSV-derived late-time results

| Quantity | Re = 10, 50–70 s | Re = 100, 4–7 s |
| --- | --- | --- |
| Time-weighted mean CL | 0.078628 | -0.004237 |
| Sampled CL range | Essentially constant at 0.078628 | -0.903451 to 0.869222 |
| Time-weighted mean CD | 8.434810 | 3.160429 |
| Sampled CD range | Essentially constant at 8.434810 | 3.133052 to 3.185240 |
| Approximate lift frequency | No sustained oscillation resolved | 2.906 Hz |
| Approximate drag frequency | No sustained oscillation resolved | 5.828 Hz |
| St = f_lift*(2R)/U_mean | Not assigned | 0.2906 |
| Derived mean drag, W = 1 m | 0.0042174 N | 0.15802 N |

Means use trapezoidal integration divided by window duration, not an unweighted sample average. Extrema are exported sample values, not continuous-time peak estimates. Frequencies use linearly interpolated upward crossings of the window mean: (number of crossings - 1)/(last crossing time - first crossing time). Nearly constant tails are not assigned a frequency; floating-point-scale fluctuations are not interpreted as shedding. The Re = 100 window contains a non-integer number of cycles, so its mean lift is not an exact cycle mean. Mean forces are derived using the coefficient normalization above, not independently measured forces.

## Screenshot index

| Figure | Description |
| --- | --- |
| [Re = 10 lift](figures/HW9_Cylinder_Re10_Lift.png) | Startup response decays to a small, nonzero constant lift. |
| [Re = 10 drag](figures/HW9_Cylinder_Re10_Drag.png) | Startup overshoot settles to a constant drag coefficient. |
| [Re = 10 velocity, 70 s](figures/HW9_Cylinder_Re10_Velocity_t70s.png) | Approximately straight velocity-deficit wake without the alternating Re = 100 pattern. |
| [Re = 100 lift](figures/HW9_Cylinder_Re100_Lift.png) | Growing startup oscillations develop into a repeatable late-time response. |
| [Re = 100 drag](figures/HW9_Cylinder_Re100_Drag.png) | Full 0–7 s record, including startup. |
| [Re = 100 drag, zoom](figures/HW9_Cylinder_Re100_Drag_Zoom.png) | Same result with enlarged axes, revealing small periodic fluctuations. |
| [Re = 100 velocity, 7 s](figures/HW9_Cylinder_Re100_Velocity_t7s.png) | Alternating, winding wake consistent with the periodic force histories. |

## Interpretation and limits

The Re = 10 histories approach constants; Re = 100 retains approximately periodic forces, with drag varying at about twice the lift frequency. Together with the velocity snapshots, this supports a steady low-Re response versus periodic shedding at Re = 100 in this configuration. The nonzero low-Re lift is consistent with the cylinder's vertical offset; it has not been isolated from discretization effects by a symmetry or mesh study.

The snapshots show speed magnitude, not vorticity sign or rotation direction, and use different color-bar ranges. Their colors cannot be compared as equal speeds. A larger CD at Re = 10 does not mean larger force: U_mean is ten times smaller, reducing the reference dynamic pressure by a factor of 100.

No mesh- or time-step-independence study, exact benchmark agreement, critical-Re determination, or unbounded-cylinder prediction is claimed. Stokes' sphere formula 24/Re is not a cylinder reference. See the [cylinder conclusions](../../report/HW9_Cylinder_Conclusions.md), [model notes](../../models/README.md), and [postprocessing instructions](../../src/README.md).
