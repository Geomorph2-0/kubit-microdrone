#!/usr/bin/env python3
"""Report fresh HW-123 trial windows; never automatically accepts calibration.

Usage: python3 tools/analyze_hw123_trial.py serial.log --window LABEL START_MS END_MS
Repeat --window for each stationary pose. Bounds are inclusive device timestamps.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import statistics as stats

NUMBER = r"[+-]?\d+\.\d+"
VECTOR = rf"({NUMBER}),({NUMBER}),({NUMBER})"
SAMPLE = re.compile(
    rf"I \((\d+)\) mpu_check: raw_accel\[g\]={VECTOR} raw_norm=({NUMBER}) "
    rf"corrected_accel\[g\]={VECTOR} corrected_norm=({NUMBER}) gyro_raw\[dps\]={VECTOR}"
)
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def parse(data):
    samples, excluded, faults, startups = [], [], [], []
    previous = -1
    for line_no, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
        line = ANSI.sub("", line).strip()
        if "Kubit ESP32 sensor-only check" in line:
            startups.append(line_no)
        if any(token in line for token in (
            "INVALID", "Read failed:", "Guru Meditation", "Brownout", "abort()",
            "Unexpected identity", "Range configuration did not read back",
        )) or re.match(r"E \(\d+\)", line):
            faults.append({"line": line_no, "text": line})
        totals = re.search(r"valid=(\d+) invalid=(\d+) transport_failed=(\d+)", line)
        if totals and (int(totals[2]) or int(totals[3])):
            faults.append({"line": line_no, "text": line})
        if not any(token in line for token in ("raw_accel", "raw_norm=", "corrected_accel", "corrected_norm=", "gyro_raw[dps]=")):
            continue
        match = SAMPLE.fullmatch(line)
        if not match:
            excluded.append({"line": line_no, "reason": "malformed sample"})
            continue
        timestamp = int(match[1])
        numbers = list(map(float, match.groups()[1:]))
        raw, corrected, gyro = numbers[:3], numbers[4:7], numbers[8:]
        if timestamp <= previous:
            faults.append({"line": line_no, "text": "non-increasing sample timestamp"})
        previous = timestamp
        if not all(math.isfinite(v) for v in numbers):
            excluded.append({"line": line_no, "reason": "nonfinite sample"})
        elif not any(raw + gyro):
            faults.append({"line": line_no, "text": "all-six-channel-zero sample"})
            excluded.append({"line": line_no, "reason": "zero payload"})
        elif any(abs(v) >= 1.9999 for v in raw):
            excluded.append({"line": line_no, "reason": "clipped acceleration"})
        else:
            samples.append({"ms": timestamp, "raw": raw, "corrected": corrected, "gyro": gyro})
    return samples, excluded, faults, startups


def summarize(samples, label, start, end):
    rows = [r for r in samples if start <= r["ms"] <= end]
    result = {"label": label, "start_ms": start, "end_ms": end, "samples": len(rows)}
    if not rows:
        return result
    result["observed_span_ms"] = rows[-1]["ms"] - rows[0]["ms"]
    result["largest_gap_ms"] = max((b["ms"] - a["ms"] for a, b in zip(rows, rows[1:])), default=0)
    for field in ("raw", "corrected"):
        norms = [math.sqrt(sum(v*v for v in r[field])) for r in rows]
        mean = stats.mean(norms)
        result[field] = {"mean_norm_g": mean, "population_sd_g": stats.pstdev(norms),
                         "absolute_mean_error_g": abs(mean - 1),
                         "mean_axes_g": [stats.mean(r[field][axis] for r in rows) for axis in range(3)],
                         "population_sd_axes_g": [stats.pstdev(r[field][axis] for r in rows) for axis in range(3)]}
    result["gyro_raw"] = {
        "mean_axes_dps": [stats.mean(r["gyro"][axis] for r in rows) for axis in range(3)],
        "population_sd_axes_dps": [stats.pstdev(r["gyro"][axis] for r in rows) for axis in range(3)],
    }
    result["improvement_g"] = result["raw"]["absolute_mean_error_g"] - result["corrected"]["absolute_mean_error_g"]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("--window", nargs=3, action="append", default=[], metavar=("LABEL", "START_MS", "END_MS"))
    args = parser.parse_args()
    windows = []
    for label, start, end in args.window:
        try:
            start, end = int(start), int(end)
            if start < 0 or end <= start:
                raise ValueError
        except ValueError:
            parser.error("window bounds must be nonnegative integer milliseconds with END > START")
        if any(start <= old_end and end >= old_start for _, old_start, old_end in windows):
            parser.error("stationary windows must not overlap")
        windows.append((label, start, end))
    data = args.log.read_bytes()
    samples, excluded, faults, startups = parse(data)
    report = {"source": str(args.log), "sha256": hashlib.sha256(data).hexdigest(),
              "parsed_unclipped_samples": len(samples), "excluded_samples": excluded,
              "fault_records": faults, "application_start_lines": startups,
              "samples_outside_windows": sum(not any(a <= r["ms"] <= b for _, a, b in windows) for r in samples),
              "windows": [summarize(samples, *w) for w in windows],
              "acceptance": "Manual review required: fresh provenance, six stable faces, resets/faults, per-face improvement and return consistency."}
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
