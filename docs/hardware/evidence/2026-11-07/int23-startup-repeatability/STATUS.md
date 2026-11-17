# Startup repeatability status — complete

All three planned starts meet the predefined observed-start criteria. Each
calibration completed at 18320 ms. Each capture provided over 41 seconds of
attitude streaming and final periodic counters 5032 successful / 0 failed /
0 invalid. Total parsed attitude rows: 595. Trials 1 and 3 each excluded one
partial closing line; trial 2 had no malformed attitude rows.

All three boots reported POWERON_RESET. No additional readable application
startup or critical fault occurred. Port-open transients remain unmeasured.
All recorders are closed. No firmware flash, ROM diagnostic or extra deliberate
reset occurred during this three-trial series. The slow motor-disabled image
remains installed. Prior I2C/serial failure cause remains unresolved.

See PROTOCOL.md, summary.json and each trial's raw log, analysis and manifest.
The analysis window 25000–55000 ms is descriptive; start criteria use whole-log
startup, calibration, continuous attitude span and fault/counter records.
This is a small observed series, not a general reliability guarantee.
