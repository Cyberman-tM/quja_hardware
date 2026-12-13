#!/usr/bin/env python3
"""Time-weighted post-processing for the three Stufe-7a raw files."""

from __future__ import annotations

import bisect
import csv
import json
import math
import statistics
import zipfile
from array import array
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
NAMES = (
    "time", "v(pvin)", "v(en)", "v(ss_tr)", "v(def)", "v(fsw)",
    "v(fb)", "v(vout)", "v(sw)", "v(pg)", "i(v_in_sense)",
    "i(v_load_sense)",
)
CASES = {
    "5v_03a": {"artifact": "tps62130_5v_03a_artifacts.zip", "vin_nominal": 5.0, "iout_nominal": 0.3},
    "5v_3a": {"artifact": "tps62130_5v_3a_artifacts.zip", "vin_nominal": 5.0, "iout_nominal": 3.0},
    "4v_3a": {"artifact": "tps62130_4v_3a_artifacts.zip", "vin_nominal": 4.0, "iout_nominal": 3.0},
}
WINDOWS = ((400e-6, 450e-6), (450e-6, 500e-6))


def load_raw(handle) -> list[array]:
    columns = [array("d") for _ in NAMES]
    line = handle.readline()
    while line and line.rstrip(b"\r\n") != b"Values:":
        line = handle.readline()
    if not line:
        raise RuntimeError("raw stream has no Values section")
    while True:
        index_line = handle.readline()
        if not index_line:
            break
        if not index_line.strip():
            continue
        parts = index_line.split()
        if len(parts) != 2:
            raise RuntimeError(f"unexpected point header {index_line!r}")
        index = int(parts[0])
        if index != len(columns[0]):
            raise RuntimeError(f"point index {index} != {len(columns[0])}")
        columns[0].append(float(parts[1]))
        for column in columns[1:]:
            value_line = handle.readline()
            if not value_line:
                raise RuntimeError(f"truncated point {index}")
            column.append(float(value_line.strip()))
    for name, column in zip(NAMES, columns):
        if not column or not all(math.isfinite(value) for value in column):
            raise RuntimeError(f"missing or non-finite {name}")
    return columns


def interp(t: array, y: array, x: float) -> float:
    index = bisect.bisect_left(t, x)
    if index == 0:
        return y[0]
    if index == len(t):
        return y[-1]
    if t[index] == x:
        return y[index]
    f = (x - t[index - 1]) / (t[index] - t[index - 1])
    return y[index - 1] + f * (y[index] - y[index - 1])


def integral(t: array, y: array, start: float, stop: float) -> tuple[float, float, float, float]:
    points = [start]
    points.extend(t[bisect.bisect_right(t, start):bisect.bisect_left(t, stop)])
    points.append(stop)
    samples = [interp(t, y, x) for x in points]
    total = sum((b - a) * (y_a + y_b) / 2 for a, b, y_a, y_b in zip(points, points[1:], samples, samples[1:]))
    return total, stop - start, min(samples), max(samples)


def weighted(columns: dict[str, array], start: float, stop: float) -> dict[str, float | None]:
    t = columns["time"]
    p_in = array("d", (v * i for v, i in zip(columns["v(pvin)"], columns["i(v_in_sense)"])))
    p_out = array("d", (v * i for v, i in zip(columns["v(vout)"], columns["i(v_load_sense)"])))
    result: dict[str, float | None] = {"start_s": start, "stop_s": stop, "duration_s": stop - start}
    signals = {
        "i(v_in_sense)": "iin",
        "i(v_load_sense)": "iout",
        "v(vout)": "vout",
        "v(sw)": "sw",
        "v(fb)": "fb",
        "v(pg)": "pg",
    }
    for name, key in signals.items():
        total, duration, minimum, maximum = integral(t, columns[name], start, stop)
        result[f"{key}_weighted_mean"] = total / duration
        result[f"{key}_min"] = minimum
        result[f"{key}_max"] = maximum
        if key == "vout":
            result["vout_ripple_pp"] = maximum - minimum
    for signal, key in ((p_in, "pin"), (p_out, "pout")):
        total, duration, minimum, maximum = integral(t, signal, start, stop)
        result[f"{key}_weighted_mean"] = total / duration
        result[f"{key}_min"] = minimum
        result[f"{key}_max"] = maximum
        result[f"{key}_energy_j"] = total
    result["pout_pin_ratio"] = (result["pout_weighted_mean"] / result["pin_weighted_mean"]
                                if result["pin_weighted_mean"] and result["pin_weighted_mean"] > 0 else None)
    return result


def rising_edges(t: array, y: array, start: float, stop: float) -> tuple[float, list[float]]:
    low = min(y[bisect.bisect_left(t, start):bisect.bisect_right(t, stop)])
    high = max(y[bisect.bisect_left(t, start):bisect.bisect_right(t, stop)])
    threshold = (low + high) / 2
    edges = []
    first = max(1, bisect.bisect_left(t, start))
    last = min(len(t) - 1, bisect.bisect_right(t, stop))
    for index in range(first, last):
        if y[index - 1] < threshold <= y[index]:
            f = (threshold - y[index - 1]) / (y[index] - y[index - 1]) if y[index] != y[index - 1] else 0
            edges.append(t[index - 1] + f * (t[index] - t[index - 1]))
    return threshold, edges


def waveform(columns: dict[str, array], case: str, start: float = 480e-6, stop: float = 490e-6) -> str:
    t = columns["time"]
    first, last = bisect.bisect_left(t, start), bisect.bisect_right(t, stop)
    step = max(1, math.ceil((last - first) / 5000))
    path = OUT / f"{case}_sw_iin_480_490us.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("time_s", "sw_v", "iin_a", "vout_v"))
        for index in range(first, last, step):
            writer.writerow((t[index], columns["v(sw)"][index], columns["i(v_in_sense)"][index], columns["v(vout)"][index]))
    return str(path.relative_to(ROOT))


def main() -> None:
    summary = {"vectors": list(NAMES), "cases": {}}
    for case, config in CASES.items():
        artifact_path = OUT / config["artifact"]
        with zipfile.ZipFile(artifact_path) as artifact:
            raw_name = next(name for name in artifact.namelist() if name.endswith(".raw"))
            with artifact.open(raw_name) as raw_handle:
                columns_raw = load_raw(raw_handle)
        columns = dict(zip(NAMES, columns_raw))
        t = columns["time"]
        threshold, edges = rising_edges(t, columns["v(sw)"], 450e-6, 500e-6)
        raw_periods = [b - a for a, b in zip(edges, edges[1:])]
        nominal = statistics.median(raw_periods) if raw_periods else None
        valid_edges = [edges[0]] if edges else []
        if nominal is not None:
            for edge in edges[1:]:
                delta = edge - valid_edges[-1]
                if 0.5 * nominal <= delta <= 1.5 * nominal:
                    valid_edges.append(edge)
        aligned = (valid_edges[0], valid_edges[-1]) if len(valid_edges) >= 2 else None
        windows = [weighted(columns, *window) for window in WINDOWS]
        if aligned:
            windows.append(weighted(columns, *aligned))
        summary["cases"][case] = {
            **config,
            "artifact": str(artifact_path.relative_to(ROOT)),
            "raw_entry": raw_name,
            "point_count": len(t),
            "time_start_s": t[0],
            "time_end_s": t[-1],
            "stationary_windows": windows,
            "sw_threshold_v": threshold,
            "sw_rising_edges_raw": len(edges),
            "sw_rising_edges_valid": len(valid_edges),
            "sw_period_median_s": nominal,
            "sw_period_min_s": min((b - a for a, b in zip(valid_edges, valid_edges[1:])), default=None),
            "sw_period_max_s": max((b - a for a, b in zip(valid_edges, valid_edges[1:])), default=None),
            "complete_period_window_s": aligned,
            "waveform_csv": waveform(columns, case),
        }
    summary["sign_convention"] = {
        "iin_a": "raw i(v_in_sense), positive through V_IN_SENSE from VIN_SRC into PVIN",
        "iout_a": "raw i(v_load_sense), positive through V_LOAD_SENSE from VOUT into R_LOAD",
        "power": "Pin=v(PVIN)*i(v_in_sense), Pout=v(VOUT)*i(v_load_sense)",
    }
    summary["limits"] = [
        "The balance includes only exported PVIN/VOUT/SW/FB/PG and the two 0-V-sensor currents.",
        "Internal model branches, FB-divider current and complete stored-energy terms are not separately exported.",
        "These are reference-model results, not USB compliance, hardware efficiency or full rule-cell qualification.",
    ]
    (OUT / "stufe7a_time_weighted_results.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
