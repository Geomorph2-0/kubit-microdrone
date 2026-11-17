# HW-123 six-position calibration candidate — 5 November 2026

Source capture:
`/home/rbj/.codex/attachments/0d7013c2-7291-4305-b480-3a37d568b3b4/Pasted text.txt`.

The raw sensor-only diagnostic logged 788 fully parseable samples from 0.492
to 158.302 seconds. No read failures, all-six-channel zero samples, or subsequent
boots appear. Two lines have corrupted prefixes and were excluded; their cause
is not established. These counts describe logged readings, not all internal MPU
samples. The diagnostic uses +/-2 g acceleration and +/-250 degrees/second gyro.

## Selected windows

Orientations are identified from the dominant measured acceleration axis, not
assumed from the requested physical sequence. Each window contains 50 samples.
Transitions were excluded. Residual hand movement and alignment error remain.

| Face | Log time (seconds) | Dominant mean (g) | Population standard deviation (g) |
| --- | --- | --- | --- |
| +X | 5–15 | +1.04232 | 0.00146 |
| -X | 35–45 | -0.96598 | 0.00156 |
| -Z | 65–75 | -0.96880 | 0.00189 |
| +Z | 90–100 | +1.07188 | 0.01433 |
| +Y | 115–125 | +1.00680 | 0.00174 |
| -Y | 140–150 | -0.98380 | 0.00141 |

Window ends are exclusive. The +Z window is substantially noisier and has mean
Y acceleration +0.11394 g, so it is not a precisely aligned or fully still pose.
This limits the accuracy of the simple per-axis estimate, especially Z.

## Candidate correction, not applied

For each axis with opposite-face means p and n:

    offset = (p + n) / 2
    scale = (p - n) / 2
    corrected_g = (raw_g - offset) / scale

| Axis | Offset (g) | Scale (dimensionless) |
| --- | --- | --- |
| X | +0.03817 | 1.00415 |
| Y | +0.01150 | 0.99530 |
| Z | +0.05154 | 1.02034 |

Digits are retained for reproducibility, not claimed measurement precision.
Values apply only to this HW-123 candidate. They are consistent in broad terms
with the earlier preliminary measurements; they are not a substitute for an
independent corrected-data capture.

Applying the candidate offline to these same selected samples gives mean vector
magnitudes of 1.00046, 1.00086, 1.00010, 1.00534, 1.00436 and 1.00478 g respectively
in table order. These are fitting checks on the source data, not independent
validation. The corrected +Z magnitude spans 0.97818–1.03896 g in its noisy window.

## Next validation

Validate a bench-only implementation against new stationary orientations,
showing raw and corrected acceleration side by side. Preserve startup gyro-bias
estimation. Do not combine these acceleration corrections with the ESP-Drone
driver's existing scalar normalization without explicitly accounting for it.
Validate again in the ESP-Drone +/-16 g sensor configuration before using the
values there. No firmware or calibration settings were changed in this analysis.


## Implementation follow-up — 5 November 2026

The analysis above records the candidate before implementation. It is now included
only in the standalone +/-2 g diagnostic, with raw/corrected values side by side
and invalid-zero detection. Host checks and ESP-IDF build passed; no trial flash
or independent physical validation has occurred. Follow the
[correction-trial guide](HW123_CORRECTION_TRIAL.md). ESP-Drone's calibration and
configuration remain unchanged. The source capture is also preserved locally in
[the evidence archive](evidence/2026-11-05/2026-11-05-six-poses.txt).
