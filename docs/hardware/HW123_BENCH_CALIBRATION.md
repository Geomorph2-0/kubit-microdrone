# HW-123 preliminary bench calibration — 2 November 2026

Source: user-supplied capture at
`/home/rbj/.codex/attachments/d31799a0-e81f-48b7-aac9-a1083f0fb68b/Pasted text.txt`.
The capture contains 414 readings spanning approximately 83 seconds. Device
address and WHO_AM_I are both 0x68; no read failure or reset is reported.
Positions were not labeled: the six orientations below are inferred from the
dominant acceleration component. These estimates have not been applied to
firmware or validated against a separate capture. 

## Sample selection

The opening 1–10 seconds contains 45 quiet readings. Mean gyro output is
X -4.7618, Y +0.0342, Z +0.1189 degrees/second, interpreted as resting bias
assuming the module was motionless.

For each inferred face, examine contiguous ten-sample windows with every
dominant-axis reading beyond +0.9 or -0.9 g as appropriate. Select the window
with the smallest maximum absolute gyro departure from the opening bias across
all three axes. This selects relatively quiet windows, not certified stationary
or precisely aligned poses. Times below are firmware log timestamps.

| Inferred face | Window (seconds) | Dominant-axis mean (g) | Maximum gyro departure (degrees/second) |
| --- | --- | --- | --- |
| +X | 50.702–52.502 | +1.0422 | 1.194 |
| -X | 36.102–37.902 | -0.9652 | 0.916 |
| +Y | 77.502–79.302 | +1.0099 | 1.478 |
| -Y | 66.902–68.702 | -0.9870 | 1.951 |
| +Z | 3.502–5.302 | +1.0789 | 0.051 |
| -Z | 24.702–26.502 | -0.9614 | 2.442 |

## Preliminary correction

For each acceleration axis, let p and n be the positive-face and negative-face
means. Compute bias = (p + n)/2 and scale = (p - n)/2. Correct readings already
expressed in g using corrected = (raw - bias)/scale.

| Axis | Bias (g) | Scale |
| --- | --- | --- |
| X | +0.03850 | 1.00370 |
| Y | +0.01145 | 0.99845 |
| Z | +0.05875 | 1.02015 |

For gyro readings already expressed in degrees/second, preliminary corrected
values are gx + 4.7618, gy - 0.0342, gz - 0.1189. A future implementation should
estimate gyro bias while stationary at startup, reject moving calibration
windows, and retain raw readings for comparison rather than assume this capture's
bias is permanent.

Residual movement, imperfect face alignment, and rounded logged measurements
limit these estimates. The simple acceleration model does not correct axis
misalignment or cross-axis coupling. Mapping the six selected dominant-axis
means to +/-1 g is true by construction, not independent validation. Use these
values only as an initial bench correction for this HW-123, not for other modules
or as evidence of flight readiness. Validate with new stationary and slow-motion
readings before ESP-Drone integration.
