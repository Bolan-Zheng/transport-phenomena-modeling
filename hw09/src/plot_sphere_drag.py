"""Reproduce the two HW9 sphere-drag figures from screenshot-transcribed CSVs.

Run: python hw09/src/plot_sphere_drag.py
Requires: numpy, matplotlib. No COMSOL model or solver is accessed.
"""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter

RESULTS = Path(__file__).resolve().parents[1] / "results" / "sphere"
DATA = RESULTS / "data"
FIGURES = RESULTS / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

def read_rows(filename):
    with (DATA / filename).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def values(rows, key):
    return np.array([float(row[key]) if row[key] else np.nan for row in rows])

def save(fig, name):
    fig.savefig(FIGURES / (name + ".png"), dpi=300, facecolor="white")
    fig.savefig(FIGURES / (name + ".svg"), facecolor="white",
                metadata={"Date": None})
    plt.close(fig)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "axes.titlesize": 16, "axes.labelsize": 12,
    "axes.spines.top": False, "axes.spines.right": False,
    "svg.fonttype": "none", "svg.hashsalt": "hw9-sphere-drag",
    "legend.frameon": False,
})
sweep = read_rows("HW9_Sphere_Drag_Reynolds_Sweep.csv")
checks = read_rows("HW9_Sphere_Validation_Re0p1.csv")

# Check arithmetic to the precision available in the screenshots.
for rows in (sweep, checks):
    drag = values(rows, "Drag_Total_N")
    components = values(rows, "Drag_Pressure_N") + values(rows, "Drag_Viscous_N")
    available = np.isfinite(components)
    assert np.allclose(drag[available], components[available], rtol=1e-4, atol=0)
    re = values(rows, "Re")
    speed = re * 0.001 / (1000 * 2 * 0.05)
    denominator = 0.5 * 1000 * speed**2 * np.pi * 0.05**2
    assert np.allclose(values(rows, "Cd"), drag / denominator, rtol=1e-4, atol=0)

fig, ax = plt.subplots(figsize=(9, 6.2))
fig.subplots_adjust(left=.12, right=.96, top=.83, bottom=.20)
fig.suptitle("Sphere Drag Coefficient vs Reynolds Number", y=.97, fontweight="bold")
fig.text(.5, .90, "Original finite channel | no-slip outer walls | Normal mesh",
         ha="center", color="#526170", fontsize=11)
re = values(sweep, "Re")
ax.loglog(re, values(sweep, "Cd"), "o-", color="#1764a0", lw=2,
          ms=6, label="COMSOL: total-stress integration", zorder=3)
reference_re = np.geomspace(.1, 500, 400)
ax.loglog(reference_re, 24 / reference_re, "--", color="#d27629", lw=2,
          label=r"Stokes reference: $C_D=24/Re$ (low-$Re$ limit)")
ax.set(xlabel=r"Reynolds number, $Re=\rho U_0(2R)/\mu$ [-]",
       ylabel=r"Drag coefficient, $C_D$ [-]", xlim=(.08, 700), ylim=(.03, 750))
ax.xaxis.set_major_locator(FixedLocator([.1, 1, 10, 100, 500]))
ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}"))
ax.grid(which="major", alpha=.27)
ax.grid(which="minor", alpha=.10)
ax.legend(loc="lower left", fontsize=10)
fig.text(.12, .055,
         r"$C_D=F_D/(\frac{1}{2}\rho U_0^2\pi R^2)$; $R=0.05$ m."
         "  Symbols are computed cases; connecting lines guide the eye.\n"
         "Stokes is a low-Re reference only. Re = 1000 did not converge and is excluded.",
         fontsize=9, color="#526170", linespacing=1.6)
save(fig, "HW9_Sphere_Cd_vs_Re")

fig, ax = plt.subplots(figsize=(10, 6.6))
fig.subplots_adjust(left=.10, right=.97, top=.80, bottom=.26)
fig.suptitle(r"Sphere Drag: Mesh and Boundary-Condition Checks", y=.97, fontweight="bold")
fig.text(.5, .90, r"$Re=0.1$ | sphere surface remains no-slip in every case",
         ha="center", color="#526170", fontsize=11)
indices = np.arange(len(checks))
cd_stress = values(checks, "Cd")
cd_reaction = cd_stress * values(checks, "Drag_Reaction_N") / values(checks, "Drag_Total_N")
bars1 = ax.bar(indices-.19, cd_stress, width=.36, color="#1764a0",
               label="Total-stress integration", zorder=3)
bars2 = ax.bar(indices+.19, cd_reaction, width=.36, color="#61aca4",
               label="Reaction-force summation", zorder=3)
ax.axhline(240, color="#d27629", lw=2, linestyle="--", label=r"Stokes: $24/Re=240$")
ax.bar_label(bars1, fmt="%.2f", padding=4, fontsize=9)
ax.bar_label(bars2, fmt="%.2f", padding=4, fontsize=9)
ax.set_xticks(indices, ["Original channel\nNormal mesh", "Original channel\nRefined mesh",
                        "Slip outer walls\nRefined mesh", "Slip outer walls\nLonger upstream domain"])
ax.set(ylabel=r"Drag coefficient, $C_D$ [-]", ylim=(0, 550))
ax.tick_params(axis="x", length=0, pad=10, labelsize=10)
ax.grid(axis="y", alpha=.23, zorder=0)
ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.14), ncol=3, fontsize=9)
fig.text(.10, .055,
         "Sequential diagnostic changes, not interchangeable versions of the assigned channel.\n"
         "Last case: inlet moved from x = 0 to -0.8 m; sphere center x = 0.2 m and outlet x = 2.2 m unchanged.\n"
         "Reaction-based coefficients use the same reference speed and projected area as the stress result.",
         fontsize=9, color="#526170", linespacing=1.6)
save(fig, "HW9_Sphere_Validation_Re0p1")
print("Arithmetic checks passed; exported two figures as PNG (300 dpi) and SVG.")
