"""Validate COMSOL exports and reproduce the cylinder processed CSVs (stdlib only).

Run from any directory: python hw09/src/analyze_cylinder.py [--check]
Raw exports are never modified. --check compares existing outputs without writing.
"""
from pathlib import Path
import argparse
import csv
import io
import math

RESULTS = Path(__file__).resolve().parents[1] / "results" / "cylinder"
PARAMETERS = {"rho": 1.0, "mu": 0.001, "D": 0.1, "W": 1.0}
WINDOWS = {10: (50.0, 70.0), 100: (4.0, 7.0)}


def read_export(path):
    """Return original numeric tokens; reject malformed or unordered exports."""
    rows = []
    nodes = None
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.reader(handle):
            if not row or not any(cell.strip() for cell in row):
                continue
            if row[0].lstrip().startswith("%"):
                if row[0].strip() == "% Nodes":
                    nodes = int(row[1])
                continue
            if len(row) != 2:
                raise ValueError(f"Expected time and coefficient in {path}: {row}")
            time, value = map(float, row)
            if not all(map(math.isfinite, (time, value))):
                raise ValueError(f"Nonfinite value in {path}")
            if rows and time <= float(rows[-1][0]):
                raise ValueError(f"Times must increase strictly in {path}")
            rows.append(tuple(cell.strip() for cell in row))
    if len(rows) < 2 or (nodes is not None and len(rows) != nodes):
        raise ValueError(f"Missing rows or inconsistent node count in {path}")
    return rows


def merge(lift, drag):
    if len(lift) != len(drag) or any(float(l[0]) != float(d[0])
                                       for l, d in zip(lift, drag)):
        raise ValueError("Lift and drag time grids differ; no interpolation is performed")
    return [(l[0], l[1], d[1]) for l, d in zip(lift, drag)]


def time_mean(times, values):
    duration = times[-1] - times[0]
    if duration <= 0:
        raise ValueError("Statistics require a positive-duration interval")
    return math.fsum((b - a) * (x + y) / 2
                     for a, b, x, y in zip(times, times[1:], values, values[1:])) / duration


def frequency(times, values, mean):
    # A near-constant tail has no resolved oscillation, not a measurable frequency.
    if max(values) - min(values) <= 1e-10 * max(1.0, max(map(abs, values))):
        return None
    crossings = []
    for a, b, x, y in zip(times, times[1:], values, values[1:]):
        if x <= mean < y:
            crossings.append(a + (mean - x) * (b - a) / (y - x))
    if len(crossings) < 3:
        return None
    return (len(crossings) - 1) / (crossings[-1] - crossings[0])


def statistics(rows, start, end):
    chosen = [r for r in rows if start - 1e-10 <= float(r[0]) <= end + 1e-10]
    if len(chosen) < 2 or not math.isclose(float(chosen[0][0]), start, abs_tol=1e-10) \
            or not math.isclose(float(chosen[-1][0]), end, abs_tol=1e-10):
        raise ValueError("Window endpoints must be present in the sampled data")
    times = [float(r[0]) for r in chosen]
    result = {"window_start_s": start, "window_end_s": end, "window_samples": len(chosen)}
    for column, name in ((1, "CL"), (2, "CD")):
        values = [float(r[column]) for r in chosen]
        mean = time_mean(times, values)
        result.update({f"{name}_time_mean": mean, f"{name}_sample_min": min(values),
                       f"{name}_sample_max": max(values),
                       f"{name}_frequency_Hz": frequency(times, values, mean)})
    return result


def render_csv(header, rows):
    handle = io.StringIO(newline="")
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow(["" if x is None else format(x, ".17g") if isinstance(x, float)
                         else x for x in row])
    return handle.getvalue()


def build_outputs(root=RESULTS):
    outputs = {}
    summary = []
    for reynolds, (start, end) in WINDOWS.items():
        prefix = f"HW9_Cylinder_Re{reynolds}"
        lift = read_export(root / "raw" / f"{prefix}_Lift.csv")
        drag = read_export(root / "raw" / f"{prefix}_Drag.csv")
        merged = merge(lift, drag)
        expected_n, expected_end = (351, 70.0) if reynolds == 10 else (194, 7.0)
        if len(merged) != expected_n or float(merged[0][0]) != 0 \
                or float(merged[-1][0]) != expected_end:
            raise ValueError(f"Unexpected time coverage for Re = {reynolds}")
        speed = reynolds * PARAMETERS["mu"] / (PARAMETERS["rho"] * PARAMETERS["D"])
        stats = statistics(merged, start, end)
        stats["CL_Strouhal"] = (stats["CL_frequency_Hz"] * PARAMETERS["D"] / speed
                                if stats["CL_frequency_Hz"] is not None else None)
        stats["mean_drag_N_for_W_1m"] = (stats["CD_time_mean"] * 0.5 * PARAMETERS["rho"]
                                             * speed**2 * PARAMETERS["D"] * PARAMETERS["W"])
        entry = {"Re": reynolds, "U_mean_m_s": speed, "total_samples": len(merged), **stats}
        summary.append(entry)
        outputs[root / "processed" / f"{prefix}_Coefficients.csv"] = render_csv(
            ["time_s", "CL", "CD"], merged)
    header = list(summary[0])
    outputs[root / "processed" / "HW9_Cylinder_Summary.csv"] = render_csv(
        header, [[entry[k] for k in header] for entry in summary])
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate outputs without changing files")
    args = parser.parse_args()
    for path, content in build_outputs().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Missing or stale processed file: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    print("Cylinder checks passed: 4 raw exports, aligned time grids, 2 histories, 1 summary.")


if __name__ == "__main__":
    main()
