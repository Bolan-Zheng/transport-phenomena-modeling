# Postprocessing

Run commands from the repository root with Python 3.10 or newer. Scripts resolve data paths relative to their own locations, not the working directory. They do not invoke COMSOL.

| File | Purpose | Dependencies |
| --- | --- | --- |
| [analyze_cylinder.py](analyze_cylinder.py) | Validate four original exports; merge identical lift/drag time grids; calculate late-time statistics | Python standard library |
| [test_analyze_cylinder.py](test_analyze_cylinder.py) | Seven regression tests covering grid mismatch, time weighting, constant-tail frequency handling, invalid input, and repository exports | Python standard library |
| [plot_sphere_drag.py](plot_sphere_drag.py) | Check screenshot-rounded sphere force arithmetic and reproduce two charts as PNG/SVG | NumPy, Matplotlib |
| [requirements.txt](requirements.txt) | Optional sphere-chart dependencies | Install with pip |

## Cylinder checks and regeneration

```bash
python hw09/src/analyze_cylinder.py --check
python -m unittest discover -s hw09/src -p 'test_*.py'
```

`--check` makes no changes. Omit it to regenerate the two merged histories and one summary in [cylinder/processed](../results/cylinder/processed/). The script never writes to [cylinder/raw](../results/cylinder/raw/). It rejects nonfinite values, duplicate/unordered times, inconsistent exported node counts, mismatched lift/drag time grids, and missing statistics endpoints.

The merged history columns are `time_s`, `CL` and `CD`; coefficients are dimensionless. The summary records Re, mean speed (m/s), sample counts, window endpoints (s), time-weighted means, sampled extrema, approximate frequencies (Hz), lift-based Strouhal number, and derived mean drag (N) for W = 1 m. A blank frequency or Strouhal entry means no sustained oscillation is resolved, not a missing raw data point. Full calculation definitions and limitations are in the [cylinder guide](../results/cylinder/README.md).

## Sphere charts

```bash
python -m pip install -r hw09/src/requirements.txt
python hw09/src/plot_sphere_drag.py
```

Inputs are the two tables in [sphere/data](../results/sphere/data/); outputs replace the two generated chart pairs in [sphere/figures](../results/sphere/figures/). The four original flow screenshots are not regenerated or overwritten. Force-component sums and drag normalization are checked to relative tolerance 1e-4, consistent with screenshot rounding; unavailable components remain blank/NaN. The plot script uses the Matplotlib Agg backend, suitable for headless execution. Installed plotting-library versions can affect image bytes; numerical source tables remain unchanged.
