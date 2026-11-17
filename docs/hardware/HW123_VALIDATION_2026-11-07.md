# Soldered original HW-123 verification — 7 November 2026

**Result: all six directions observed and continuous hands-free flat return
completed. Stationary six-face calibration acceptance remains inconclusive.** GY-87 was removed; original HW-123 reinstalled soldered
and glued to ESP32. Three address/identity scans passed. USB-only original
raw/corrected diagnostic retained, coefficients unchanged. No reported sensor
faults in these motion captures. Serial corruption/truncation exclusions and
recorder interruptions remain documented in linked notes.

## Selected pose windows

Mean acceleration magnitudes and population SD in g. These are observations,
not absolute accuracy bounds. The user confirmed flat up/down recordings were
hands-free and all subsequent edge recordings were hand-supported. Earlier down
attempts and superseded/transition windows remain in source records.

| Pose (measured axis) | Support | Rows | Raw mean | Corrected mean | Corrected SD |
| --- | --- | ---: | ---: | ---: | ---: |
| [Component up (+Z)](evidence/2026-11-07/hw123-soldered-motion-01/NOTES.md) | Hands-free | 150 | 1.071954 | 1.000652 | 0.002094 |
| [Component down (−Z), latest repeat](evidence/2026-11-07/hw123-soldered-motion-02/NOTES.md) | Hands-free | 149 | 0.972679 | 1.002384 | 0.001956 |
| [Reported header up (−X)](evidence/2026-11-07/hw123-soldered-header-up-01/NOTES.md) | Hand-supported | 149 | 0.970218 | 1.003217 | 0.001937 |
| [Reported header down (+X), restarted](evidence/2026-11-07/hw123-soldered-header-down-01/NOTES.md) | Hand-supported | 149 | 1.043075 | 0.998745 | 0.001685 |
| [First side (+Y)](evidence/2026-11-07/hw123-soldered-side-01/NOTES.md) | Hand-supported | 149 | 1.015700 | 1.004012 | 0.001535 |
| [Opposite side (−Y)](evidence/2026-11-07/hw123-soldered-side-02/NOTES.md) | Hand-supported | 149 | 0.994184 | 1.007071 | 0.019000 |

The −Y hand-supported window has substantial motion variation and its corrected
mean is farther from 1 g than its raw mean. Therefore there is no claim that the
candidate improves every new face. Hand-supported statistics cannot establish
stationary sensor noise or calibration accuracy. No coefficients were changed.

The first recorder ended without an end marker (cause unknown); subsequent
poses were separate captures with intentional resets. They do not establish a
continuous return-to-start result. A separate continuous flat return capture
was subsequently completed as described below.

Stationary edge checks await a suitable support. Motor-vibration tolerance,
ESP-Drone range/rate validation and flight acceptance remain untested here.

## Continuous hands-free flat return (E22)

[Capture notes](evidence/2026-11-07/hw123-soldered-return-01/NOTES.md),
[analysis](evidence/2026-11-07/hw123-soldered-return-01/analysis.json) and
[comparison](evidence/2026-11-07/hw123-soldered-return-01/return-comparison.json).
One initial reset; no observed application restart between windows. User lifted
and tilted the assembly, then returned it to the same spot/orientation and
released it. The raw motion data between windows remain preserved.

| Window | Device time (s) | Samples | Corrected mean (g) | Population SD (g) |
| --- | --- | ---: | ---: | ---: |
| Initial flat, hands-free | 30–60 | 149 | 1.002385 | 0.002157 |
| Returned flat, hands-free | 136.5–166.5 | 150 | 1.002205 | 0.001844 |

Mean magnitude change: −0.000180 g; mean-vector change norm: 0.001299 g;
angle between mean vectors: 0.073542°. This supports close flat return agreement
within this run; it does not isolate sensor drift from small placement changes.
Whole capture: 1001 parseable readings, no excluded/malformed sample records or
reported sensor faults, one complete startup, maximum sample gap 220 ms.
Recorder closed normally; original sensor-only firmware remains installed.

## Next phase and remaining limits

The USB-only bring-up, six-direction response and flat return work is complete
for the available support. Proceed provisionally to the prepared ESP-Drone
sensor-only attitude/range bench, retaining the unchanged candidate coefficients.
Confirm/connect MPU6050 INT to GPIO23 with USB unplugged before that interrupt-
driven bench. GPIO23 replaces the earlier GPIO19 plan at Joseph’s request
for soldering convenience; physical connection is not yet confirmed. This is not required for the
polling tests just completed. Keep motors/drivers/battery disconnected.

T08 remains inconclusive for stationary six-face calibration. Supported edge
measurements, including the variable −Y result, are deferred until a fixture is
available. T09 software preparation is complete, but physical ±16 g transfer and
intended-rate reliability are still pending. No motor or flight acceptance.

**Subsequent work:** [INT23 attitude bench](HW123_INT23_ATTITUDE_2026-11-07.md)
now confirms runtime interrupt delivery, range bits and static slow/fast streams.
The tested slow candidate replaced the standalone image. Dynamic/range acceptance
remains open; this does not change the support limits of the earlier six poses.
