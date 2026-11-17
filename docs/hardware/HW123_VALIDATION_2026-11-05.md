# HW-123 independent correction trial — 5 November 2026

**Outcome: inconclusive; T08 remains in progress.** The prepared correction
firmware was flashed and the fresh capture shows improvement in all six face
means. Joseph subsequently clarified that he was holding or steadying the
header-edge-down and component-side-up poses, including the attempted repeat.
Those windows cannot establish hands-free stationary accuracy or repeatability.
He requested saving the results and postponing the remaining supported checks.
No coefficients were changed and no correction was integrated into ESP-Drone.

**Later decision, 5 November:** Joseph authorized using these readings for
[provisional ESP-Drone software integration](../../esp-drone/docs/kubit-hw123-integration.md)
because hands-free support is currently unavailable. This supersedes the earlier
ordering constraint for software preparation only. T08 remains inconclusive;
range/rate hardware tests and calibration acceptance remain open. The acquisition
results and original session evidence below are unchanged.

## Hardware and acquisition

ESP32-D0WD-V3 rev 3.1, 40 MHz crystal, detected 4 MB flash, CP2102 on
`/dev/ttyUSB0`. The existing DIO/40 MHz/2 MB image configuration was retained.
Application image: 183040 bytes, SHA-256
`cd95573ccb10464c8fd6e75d7b253d9e996ecd8b91c7009cd58cbf75349e4232`.
Esptool verified the written bootloader, partition table and application.
Runtime confirmed the candidate banner and sensor address/identity 0x68.
USB-only sensor test; no motor firmware. The user confirmed the requested bench setup.

- [Attempt 01](evidence/2026-11-05/correction-trial-01/NOTES.md): 297 valid readings,
  zero exact-zero payload detections, then five I2C transport failures. Acquisition
  stopped as designed. The underlying connection fault was not isolated.
- Joseph reported unplugging USB, checking/reseating connections and reconnecting.
- [Attempt 02 raw log](evidence/2026-11-05/correction-trial-02/serial.log): recorded
  10:25:48–10:36:24 Africa/Lagos. One application startup; no subsequent logged
  reset or sensor read failure. Last periodic totals: 3150 valid, 0 invalid,
  0 transport failures, followed by 19 additional sample records. Of 3169 sample
  records, 3165 are parseable and four have garbled prefixes; all four are excluded.
  No clipped acceleration rows were found by the analyzer's rail check. Movement
  between poses is excluded through explicit time windows, not by deleting raw data.
- [Pose markers](evidence/2026-11-05/correction-trial-02/markers.jsonl) preserve
  user-ready confirmations, end markers and the intentional initial reset.
  Marker timestamps are the last observed device timestamp at receipt; analysis
  windows start at least five seconds later. Capture stopped normally; firmware
  remains installed. Closing the serial port is not a firmware change.

## Fresh-window results

Values below are means of individual acceleration-vector magnitudes, recomputed
from printed axis values. SD is population standard deviation, not standard error.
The windows are independent of the source calibration fit. Windows were chosen
from pose markers; noisy windows are retained and labelled, not silently replaced.

| Pose | Window (device seconds) | Rows | Raw mean (g) | Corrected mean (g) | Corrected population SD (g) |
| --- | --- | ---: | ---: | ---: | ---: |
| Component up (+Z), hand steadied | 13.000–43.000 | 149 | 1.075583 | 1.000996 | 0.007851 |
| Component down (−Z) | 129.200–139.200 | 48 | 0.970364 | 1.000593 | 0.001998 |
| Header up (+X) | 220.800–230.800 | 50 | 1.045192 | 0.999888 | 0.001452 |
| Header down (−X), hand steadied | 310.200–320.200 | 50 | 0.962968 | 1.000494 | 0.016084 |
| Remaining edge (−Y) | 420.400–430.400 | 50 | 0.988997 | 1.004187 | 0.004438 |
| Opposite edge (+Y) | 462.500–472.500 | 50 | 1.011301 | 1.004582 | 0.001411 |
| Header down repeat (−X), hand steadied | 533.800–543.800 | 49 | 0.966875 | 1.002317 | 0.010589 |
| Return component up (+Z), hand steadied | 588.000–618.000 | 150 | 1.075913 | 1.001936 | 0.006889 |

The corrected mean's absolute departure from 1 g is smaller in every listed
window. For the six original faces, corrected means range from 0.999888 to
1.004582 g. This is encouraging evidence for the candidate, not established
stationary accuracy: the +Z/−X windows include hand influence.

Return magnitude changed by 0.000940 g, smaller than the observed magnitude SD,
but the mean-vector direction changed by approximately 10.2 degrees. Therefore
the nominal return pose did not reproduce the original orientation. Do not
interpret this angle as measured sensor drift or use hand motion to set noise limits.
The repeated −X magnitude SD decreased from 0.016084 to 0.010589 g, but that
repeat was also hand steadied and does not close the stationary check.

## Remaining next session — no reflash needed if this firmware remains installed

1. Prepare a firm nonconductive cradle that supports the board hands-free,
   without pressing exposed contacts or pulling the leads. Power off before
   changing wiring; keep motors, drivers and battery disconnected.
2. Start a new uniquely named capture with the installed candidate. Preserve its
   startup and confirm 0x68 identity and the candidate banner.
3. Component side up (+Z): allow 5 seconds settling, record 30 seconds hands-free.
4. Header edge down (−X): allow 5 seconds settling, record at least 10 seconds
   hands-free; retain pose/timestamp notes.
5. Return to the same component-up cradle placement: settle 5 seconds and record
   another 30 seconds. Compare both magnitudes and mean vectors with the opening
   stationary variation.
6. Retain this capture's −Z/+X/−Y/+Y windows for the review only if those were
   hands-free too; if any were also held/steadied, repeat those faces. Stop on
   any read failure or invalid payload, preserving the surrounding log.
7. Review all six supported faces and return consistency before closing T08.
   Only then proceed to T09 range/normalization integration and flight-rate tests.

For an assisted capture from the workspace root (use a new directory name/date
for every run, and close any other serial monitor first):

```bash
/home/rbj/.espressif/python_env/idf5.5_py3.12_env/bin/python \
  tools/capture_hw123_trial.py \
  --output-dir docs/hardware/evidence/2026-11-05/correction-trial-03
```

Type each pose label and Enter after placing it, wait through settling and the
capture interval, then mark its end. Type `STOP` to close the recording. The helper
intentionally resets at startup but does not flash. A new run on another day
should use that day's evidence directory. Do not start an additional monitor
while this helper owns the port.

## Reproduction and evidence

[Analysis JSON](evidence/2026-11-05/correction-trial-02/analysis.json) contains
per-window raw/corrected means, SDs, absolute errors, axis/gyro statistics and
explicit exclusions. [Windows](evidence/2026-11-05/correction-trial-02/windows.json)
contain the exact labelled boundaries. Four malformed rows occur at log lines
757, 1162, 1529 and 2726; one lies inside the −Z window. No fault records were
suppressed. Source logs and markers are preserved, with hashes in the
[session manifest](evidence/2026-11-05/correction-trial-manifest.json).

New helpers: `tools/capture_hw123_trial.py` saves binary serial bytes and JSONL
markers to a new directory, intentionally resets once at capture start, and stops
on `STOP` or its 20-minute limit. `tools/analyze_hw123_trial.py` uses only Python's
standard library and accepts repeated `--window LABEL START_MS END_MS` arguments.
It reports evidence and requires manual acceptance; it does not calibrate or
write coefficients. Use the ESP-IDF Python environment for capture (pyserial).

Analyzer checks passed for known correction arithmetic, empty windows, duplicate
timestamps, malformed rows, zero payloads, clipped acceleration and nonzero fault
counters. Live capture/markers/STOP were exercised on both attempts. These checks
validate tooling behavior, not sensor accuracy.
