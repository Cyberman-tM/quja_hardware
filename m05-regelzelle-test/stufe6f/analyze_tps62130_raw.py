#!/usr/bin/env python3
"""Post-process the archived Stufe-6e TPS62130 raw data.

This script deliberately does not invoke ngspice.  It reads the ASCII raw
entry stored in the existing Stufe-6e ZIP archive and performs trapezoidal,
time-weighted calculations with interpolated window boundaries.
"""

from __future__ import annotations

import bisect
import csv
import json
import math
import statistics
import struct
import zipfile
from array import array
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "m05-regelzelle-test" / "stufe6e" / "tps62130_psa_corrected_artifacts.zip"
OUT = Path(__file__).resolve().parent
RAW_NAME = "tps62130_psa_corrected.raw"
N_EXPECTED = 1_462_738
WINDOWS = ((400e-6, 450e-6), (450e-6, 500e-6))

# Raw vector order is taken from the raw-file header, not guessed from the
# previous measurement log.
NAMES = (
    "time",
    "v(pvin)",
    "v(en)",
    "v(ss_tr)",
    "v(def)",
    "v(fsw)",
    "v(fb)",
    "v(vout)",
    "v(sw)",
    "v(pg)",
    "i(v_in_sense)",
    "i(v_load_sense)",
)


def load_raw() -> list[array]:
    values = [array("d") for _ in NAMES]
    with zipfile.ZipFile(ARCHIVE) as archive:
        with archive.open(RAW_NAME) as raw:
            line = raw.readline()
            while line and line.rstrip(b"\r\n") != b"Values:":
                line = raw.readline()
            if not line:
                raise RuntimeError("raw file has no Values section")
            first = True
            while True:
                index_line = raw.readline()
                if not index_line:
                    break
                if not index_line.strip():
                    continue
                parts = index_line.split()
                if len(parts) != 2:
                    raise RuntimeError(f"unexpected point header: {index_line!r}")
                index = int(parts[0])
                if index != len(values[0]):
                    raise RuntimeError(f"point index {index} != {len(values[0])}")
                values[0].append(float(parts[1]))
                for column in values[1:]:
                    value_line = raw.readline()
                    if not value_line:
                        raise RuntimeError("truncated raw vector data")
                    column.append(float(value_line.strip()))
                first = False
    if len(values[0]) != N_EXPECTED:
        raise RuntimeError(f"expected {N_EXPECTED} points, got {len(values[0])}")
    for column, name in zip(values, NAMES):
        if not all(math.isfinite(value) for value in column):
            raise RuntimeError(f"non-finite value in {name}")
    return values


def interp(t: array, y: array, x: float) -> float:
    index = bisect.bisect_left(t, x)
    if index == 0:
        return y[0]
    if index == len(t):
        return y[-1]
    if t[index] == x:
        return y[index]
    fraction = (x - t[index - 1]) / (t[index] - t[index - 1])
    return y[index - 1] + fraction * (y[index] - y[index - 1])


def integrate_window(t: array, y: array, start: float, stop: float) -> tuple[float, float, float, float]:
    """Return integral, duration, min and max using clipped trapezoids."""
    if not (t[0] <= start < stop <= t[-1]):
        raise ValueError("window outside raw time range")
    points = [start]
    first = bisect.bisect_right(t, start)
    last = bisect.bisect_left(t, stop)
    points.extend(t[first:last])
    points.append(stop)
    samples = [interp(t, y, x) for x in points]
    integral = 0.0
    for left, right, y_left, y_right in zip(points, points[1:], samples, samples[1:]):
        integral += (right - left) * (y_left + y_right) / 2.0
    return integral, stop - start, min(samples), max(samples)


def weighted_stats(t: array, columns: dict[str, array], start: float, stop: float) -> dict[str, float]:
    p_in = array("d", (v * i for v, i in zip(columns["v(pvin)"], columns["i(v_in_sense)"])))
    p_out = array("d", (v * i for v, i in zip(columns["v(vout)"], columns["i(v_load_sense)"])))
    result: dict[str, float] = {"start_s": start, "stop_s": stop, "duration_s": stop - start}
    for name in ("i(v_in_sense)", "i(v_load_sense)", "v(vout)", "v(sw)"):
        integral, duration, minimum, maximum = integrate_window(t, columns[name], start, stop)
        key = {"i(v_in_sense)": "iin", "i(v_load_sense)": "iout", "v(vout)": "vout", "v(sw)": "sw"}[name]
        result[f"{key}_weighted_mean"] = integral / duration
        result[f"{key}_min"] = minimum
        result[f"{key}_max"] = maximum
    for name, key in ((p_in, "pin"), (p_out, "pout")):
        integral, duration, minimum, maximum = integrate_window(t, name, start, stop)
        result[f"{key}_weighted_mean"] = integral / duration
        result[f"{key}_min"] = minimum
        result[f"{key}_max"] = maximum
        result[f"{key}_energy_j"] = integral
    if result["pin_weighted_mean"] > 0:
        result["pout_pin_ratio"] = result["pout_weighted_mean"] / result["pin_weighted_mean"]
    else:
        result["pout_pin_ratio"] = None
    return result


def crossing_times(t: array, y: array, threshold: float, start: float, stop: float) -> list[float]:
    result: list[float] = []
    first = max(1, bisect.bisect_left(t, start))
    last = min(len(t) - 1, bisect.bisect_right(t, stop))
    for index in range(first, last):
        if y[index - 1] < threshold <= y[index]:
            fraction = (threshold - y[index - 1]) / (y[index] - y[index - 1]) if y[index] != y[index - 1] else 0.0
            result.append(t[index - 1] + fraction * (t[index] - t[index - 1]))
    return result


def write_waveform(t: array, columns: dict[str, array], start: float, stop: float) -> dict[str, float | int]:
    first = bisect.bisect_left(t, start)
    last = bisect.bisect_right(t, stop)
    count = last - first
    step = max(1, math.ceil(count / 5000))
    rows = []
    for index in range(first, last, step):
        rows.append((t[index], columns["v(sw)"][index], columns["i(v_in_sense)"][index]))
    if rows[-1][0] != t[last - 1]:
        rows.append((t[last - 1], columns["v(sw)"][last - 1], columns["i(v_in_sense)"][last - 1]))
    csv_path = OUT / "tps62130_sw_iin_480_490us.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("time_s", "sw_v", "iin_a"))
        writer.writerows(rows)

    # A self-contained SVG gives a directly inspectable common time plot while
    # keeping the full-resolution raw archive untouched.
    width, height = 1200, 620
    left, top, plot_w, plot_h = 80, 35, 1050, 510
    sw_values = [row[1] for row in rows]
    iin_values = [row[2] for row in rows]
    sw_min, sw_max = min(sw_values), max(sw_values)
    iin_min, iin_max = min(iin_values), max(iin_values)
    def xmap(value: float) -> float: return left + (value - start) / (stop - start) * plot_w
    def ymap(value: float, low: float, high: float, y0: float, h: float) -> float: return y0 + h - (value - low) / (high - low) * h
    sw_poly = " ".join(f"{xmap(x):.2f},{ymap(y, sw_min, sw_max, top, plot_h):.2f}" for x, y, _ in rows)
    iin_poly = " ".join(f"{xmap(x):.2f},{ymap(y, iin_min, iin_max, top, plot_h):.2f}" for x, _, y in rows)
    svg_path = OUT / "tps62130_sw_iin_480_490us.svg"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="white"/><text x="80" y="22" font-family="sans-serif" font-size="16">TPS62130 Stufe 6e: Schaltknoten und Eingangsstrom (480–490 µs)</text>
<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="#fafafa" stroke="#444"/>
<polyline fill="none" stroke="#1464c0" stroke-width="1" points="{sw_poly}"/><polyline fill="none" stroke="#c23b22" stroke-width="1" points="{iin_poly}"/>
<text x="90" y="575" font-family="sans-serif" font-size="13">Zeit [µs]</text><text x="90" y="595" font-family="sans-serif" font-size="13">blau: SW [{sw_min:.3g}, {sw_max:.3g}] V; rot: Iin [{iin_min:.3g}, {iin_max:.3g}] A</text>
<text x="{left + plot_w - 155}" y="{top + 20}" font-family="sans-serif" font-size="13" fill="#1464c0">SW [V]</text><text x="{left + plot_w - 155}" y="{top + 40}" font-family="sans-serif" font-size="13" fill="#c23b22">Iin [A]</text>
</svg>'''
    svg_path.write_text(svg, encoding="utf-8")
    return {"start_s": start, "stop_s": stop, "raw_points": count, "output_points": len(rows), "csv": str(csv_path.relative_to(ROOT)), "svg": str(svg_path.relative_to(ROOT))}


def main() -> None:
    columns_raw = load_raw()
    columns = dict(zip(NAMES, columns_raw))
    t = columns["time"]
    stats = [weighted_stats(t, columns, start, stop) for start, stop in WINDOWS]
    threshold = (min(columns["v(sw)"]) + max(columns["v(sw)"])) / 2.0
    edges = crossing_times(t, columns["v(sw)"], threshold, 450e-6, 500e-6)
    raw_periods = [b - a for a, b in zip(edges, edges[1:])]
    nominal_period = statistics.median(raw_periods)
    # A few numerical threshold recrossings are much shorter than a switching
    # period.  Keep only crossings consistent with the dominant period for the
    # complete-period check; the raw crossing count remains reported below.
    valid_edges = [edges[0]] if edges else []
    for edge in edges[1:]:
        delta = edge - valid_edges[-1]
        if 0.5 * nominal_period <= delta <= 1.5 * nominal_period:
            valid_edges.append(edge)
    periods = [b - a for a, b in zip(valid_edges, valid_edges[1:])]
    aligned_window = (valid_edges[0], valid_edges[-1]) if len(valid_edges) >= 2 else None
    if aligned_window is not None:
        stats.append(weighted_stats(t, columns, *aligned_window))
    waveform = write_waveform(t, columns, 480e-6, 490e-6)
    result = {
        "archive": str(ARCHIVE.relative_to(ROOT)),
        "raw_entry": RAW_NAME,
        "point_count": len(t),
        "time_start_s": t[0],
        "time_end_s": t[-1],
        "vectors": list(NAMES),
        "sign_convention": {
            "iin_a": "raw i(v_in_sense), positive from VIN_SRC through V_IN_SENSE into PVIN",
            "iout_a": "raw i(v_load_sense), positive from VOUT through V_LOAD_SENSE into R_LOAD",
            "ascii_export": "wrdata used -i(V_IN_SENSE) and -i(V_LOAD_SENSE); those are positive load-facing export values",
        },
        "sw_threshold_v": threshold,
        "sw_rising_edges_count": len(edges),
        "sw_period_median_s": nominal_period if raw_periods else None,
        "sw_period_min_s": min(periods) if periods else None,
        "sw_period_max_s": max(periods) if periods else None,
        "sw_valid_rising_edges_count": len(valid_edges),
        "complete_period_window_s": aligned_window,
        "windows": stats,
        "waveform": waveform,
        "limitations": [
            "Only exported PVIN/VOUT/SW and the two sensor currents are used for the external balance.",
            "Input/output capacitor and inductor stored-energy changes are not fully reconstructable from the archived vectors.",
            "EN/PG/DEF/FSW supply currents, internal model branches, and FB-divider current are not exported as separate balance terms.",
            "No hardware efficiency or complete power-stage qualification is inferred from this macro-model post-processing.",
        ],
    }
    (OUT / "tps62130_time_weighted_results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
