# Soldered original HW-123 motion trial — 7 November 2026

IN PROGRESS. Original HW-123 reported reinstalled, soldered and glued to ESP32.
USB-only, all other power/motor hardware disconnected. User confirmed component
side up, hands-free on support before capture. See markers for pose timing.

Restored verified `kubit_mpu6050_check.bin`, SHA-256
`cd95573ccb10464c8fd6e75d7b253d9e996ecd8b91c7009cd58cbf75349e4232`.
Flash hashes verified; startup confirms expected identity 0x68 and raw/corrected
candidate firmware. Coefficients unchanged from 5 November. INT unused.

Capture contains repeated incomplete fragments before the complete startup;
origin unresolved, retained verbatim and excluded from stationary analysis.
One intentional reset on capture open. Do not count these fragments as motion
samples or claim repeated boots without complete boot evidence.

Initial component-up warm-up followed by settled baseline; six-face and return
checks pending. No motor vibration test or flight acceptance.

## Initial baseline completed

Predefined device window 90,000–120,000 ms: 150 parseable readings, largest
sample gap 210 ms. Raw mean magnitude 1.071954 g; corrected mean 1.000652 g,
population SD 0.002094 g. Mean corrected axes [-0.037172, 0.005074, 0.999945] g.
Uncorrected gyro mean [-5.360407, -0.634367, -0.359167] degrees/s; these are
stationary bias observations, not calibrated gyro outputs.

Snapshot analysis found no fault records, one complete application startup and
one malformed sample during warm-up (outside the baseline). The preboot fragments
are also retained. `baseline-snapshot.json` hashes the live-log prefix as read at
analysis time; final log will grow. No final integrity manifest until capture ends.

Next requested pose: component side down, hands-free; readiness pending.

## Component-down window completed

User confirmed hands-free; marker at device 219163 ms. Preselected window
224200–244200 ms: 99 samples, raw mean magnitude 0.974203 g, corrected mean
1.003573 g, corrected population SD 0.003671 g. Gyro population SD
[0.254972, 1.241655, 0.469147] degrees/s is elevated relative to initial baseline;
retain this variability and do not declare stationary acceptance from magnitude
alone. No sensor faults reported through this window. Header-edge-up readiness
requested next. Serial capture session remains active, with a 30-minute limit.

## Component-down repeat requested and completed

Joseph requested another face-down capture instead of proceeding to header up.
Five-second settling allowance, then predefined device window 310400–340400 ms:
149 samples; raw mean magnitude 0.973274 g, corrected mean 1.003158 g,
corrected population SD 0.002225 g (earlier down window 0.003671 g).
Gyro population SD [0.066847, 0.250475, 0.034229] degrees/s; reduced relative to
first down recording but still above initial up baseline on two axes. Both
windows retained in `pose-progress.json`; no coefficients changed.
No reported sensor faults and no additional malformed sample as of 363853 ms.
The user had explicitly confirmed hands-free for the first down pose; this repeat
was requested directly, and hands-free instructions were reiterated. The marker's
`hands_free_pose_retained` wording is an assumption, not a fresh confirmation;
movement occurred between the first down window and this repeat. Header up
readiness requested again. Recording continues in serial session 62400.

## Capture closure discovered on next request

Serial process 62400 was no longer available. Log ends at device 454633 ms,
without a capture_end marker; cause unknown. No claim of uninterrupted logging
after that point. Saved windows precede this endpoint. A separate motion-02
capture was started with one intentional reset; no reflash.
