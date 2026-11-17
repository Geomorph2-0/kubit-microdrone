# HW-123 component-down repeat after reset — 7 November 2026

User requested another reading and explicitly confirmed component side down,
hands-free. Previous capture process ended without an end marker, cause unknown.
This separate capture resets once, no reflash, same original HW-123 coefficients.
Startup confirms expected MPU6050 identity and raw/corrected firmware. Repeated
preboot fragments are preserved; not considered full samples or repeated boots.

Preselected window 33400–63400 ms follows confirmation marker at 28383 ms.
This is not a continuous return check against motion-01 baseline.

## Result

149 samples in the predefined window: raw mean magnitude 0.972679 g, corrected
mean 1.002384 g, corrected population SD 0.001956 g. Gyro population SD
[0.028066, 0.031565, 0.034184] degrees/s, similar to initial component-up baseline.
These observations support a steadier face-down recording, not full calibration
acceptance. Both prior face-down windows remain preserved.

411 parseable samples in the complete capture, one application startup, no
reported sensor faults. One trailing sample at 82893 ms is truncated when capture
closes; it is outside the selected window and excluded. Preboot fragments remain
uninterpreted. STOP/capture_end markers present; no active recorder remains.

Next: four edge poses, then an up baseline and return comparison within one
continuous capture because the original up baseline is separated by a reset.
