# HW-123 startup repeatability — 7 November 2026

All three planned startup trials met the predefined observed-start criteria.
No flash, ROM diagnostic, wiring change or extra deliberate reset occurred
within this series. All recorders are closed. The slow motor-disabled INT23
image remains installed.

Joseph confirmed a five-second USB power cycle before each trial. The assembly
was component side up, flat and hands-free, with cable slack. Motors, drivers
and battery remained disconnected. Each trial used a 60-second capture with
`--no-reset`. Each boot reported `POWERON_RESET`. The helper requested deasserted
DTR/RTS before opening; actual port-open signal transients were not measured.
Results apply to this combined power-cycle and serial-open procedure.

The [protocol](evidence/2026-11-07/int23-startup-repeatability/PROTOCOL.md)
was saved before trial 1. Criteria required readable startup, INT23 and range
configuration, calibration within the firmware limit, at least 30 seconds of
attitude readings, and no reported sensor failure or critical fault.

| Trial | Calibration complete, device time | Parsed attitude rows | Attitude span | Last periodic successful/failed/invalid counters | Excluded partial closing rows |
| --- | --- | --- | --- | --- | --- |
| 1 | 18.320 s | 198 | 41.365 s | 5032 / 0 / 0 | 1 |
| 2 | 18.320 s | 199 | 41.575 s | 5032 / 0 / 0 | 0 |
| 3 | 18.320 s | 198 | 41.365 s | 5032 / 0 / 0 | 1 |

All three logs confirm SDA21, SCL22, INT23, 100 Hz slow sampling and the
±16 g/±2000 dps ranges. Each contains one readable application startup and
one calibration-complete message. No readable critical fault or timestamp
reversal was found. Final periodic counters occur near 55.386 seconds, before
capture closure. Their sum is 15096 successful reads, zero failed and zero
invalid. These counters do not count every internal sensor conversion.

There are 595 fully parsed attitude rows across the three logs. Two partial
lines at timed recorder closure were excluded. These are not sensor-failure
reports. The descriptive 25000–55000 ms windows in analysis.json do not replace
the whole-log startup criteria. Raw bytes, operator markers, result checks and
SHA-256 manifests are saved in the [evidence folder](evidence/2026-11-07/int23-startup-repeatability/STATUS.md).

Three successful starts support this small observed series. They do not identify
or permanently fix the earlier E27 I2C timeout or E28 unreadable output. The
series followed E29 recovery. Preserve those failed records alongside these
successes; do not infer a general failure rate from three trials.

The planned startup check is complete. T08 stationary edge validation and T09
cross-range/dynamic accuracy remain open. Manual tilt/return and static fast-mode
results remain valid within their recorded limits. Motor vibration is untested.

Next work is to confirm the actual motor-driver parts and one-channel wiring
under T12–T15, before assembling and testing one propeller-free driver channel
under T20. Keep the current sensor-only image until a separate motor-test setup
and firmware are ready. Flight control integration still depends on T09.
