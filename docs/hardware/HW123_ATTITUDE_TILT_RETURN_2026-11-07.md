# HW-123 controlled tilt and return — 7 November 2026

The slow INT23 image responded to both pitch directions and both roll directions.
It returned to steady flat readings in the same capture. No sensor fault was
reported. This completes the available manual motion check, not flight acceptance.

## Setup and recovery

Joseph confirmed USB only, with motors, drivers and battery disconnected.
The original HW-123 remains soldered and taped to the ESP32. Wiring is SDA21,
SCL22, INT23, power 3V3 and AD0 grounded. Flat windows were hands-free, with
cable slack. Tilts were manual and had no independent angle reference.

Earlier attempts E27 and E28 failed to provide usable motion data. Following
another confirmed USB power cycle, a normal-reset recording was still unreadable.
A single read-only ROM diagnostic then communicated successfully. Its estimates
supported nominal 40 MHz. No clock, eFuse or flash setting was written.
A subsequent passive read recovered readable startup and attitude messages.
See [recovery notes](evidence/2026-11-07/int23-startup-recovery-01/NOTES.md)
and [passive-read notes](evidence/2026-11-07/int23-startup-recovery-passive-01/NOTES.md).
The cause of the earlier I2C and serial failures remains unresolved.

The capture helper gained optional `--no-reset`. This option requests deasserted
DTR/RTS before opening and omits the deliberate reset. Default behavior is unchanged.
A fresh application boot was nevertheless observed on opening. Driver signal
transients were not measured. This is not proof that opening causes no reset.
CLI help and live use verified the option. No firmware change or reflash occurred.
This helper change follows the frozen 76-item repository audit; that snapshot
has not been rewritten.

## Results

The [raw evidence and analysis](evidence/2026-11-07/int23-attitude-tilt-return-03/NOTES.md)
cover approximately 13.4 minutes. One readable application startup and calibration
completion at 18320 ms precede the motion sequence. There is no later recorded
application startup. Final periodic counters at 801796 ms are 79681 successful,
zero failed and zero invalid reads. Logged rows are not every internal sample.

There are 3751 fully parsed attitude rows. Three corrupted serial rows and one
partial line at recorder closure were excluded. Serial corruption is not a
reported sensor failure. The raw bytes remain unchanged. No sensor error, timeout,
invalid-payload alert or timestamp reversal appears in the readable records.

| Manual cycle | Roll range | Pitch range | Interpretation |
| --- | --- | --- | --- |
| Header edge and opposite edge | −6.49 to +2.31° | −32.33 to +28.49° | Main response is pitch, in both directions |
| Other side edge and opposite edge | −13.01 to +21.26° | −3.67 to −0.99° | Main response is roll, in both directions |

These ranges describe the complete marked intervals, including handling and rest.
The second interval includes a 420 ms gap between fully parsed attitude rows.
The other logged spacing is normally about 210 ms. Manual cross-axis movement
and unequal tilt sizes prevent an angle-accuracy or coupling specification.

Each preselected flat window contains 143 parsed rows over about 30 seconds.

| Flat window, device ms | Mean roll | Mean pitch | Mean yaw | Mean acceleration magnitude | Magnitude SD |
| --- | --- | --- | --- | --- | --- |
| Initial, 30000–60000 | +0.630° | −2.284° | +0.013° | 1.003833 g | 0.001699 g |
| After header cycle, 451500–481500 | +0.471° | −2.642° | +1.259° | 1.003733 g | 0.001240 g |
| Final, 758611–788611 | +0.517° | −2.713° | +1.313° | 1.003950 g | 0.001175 g |

The initial attitude estimate was still settling. Final minus initial mean roll
is −0.113°, and pitch is −0.429°. The mean acceleration vectors differ by 0.461°.
Mean magnitude changes by +0.000118 g. This supports close return agreement under
these conditions; the surface is not a measured level reference. Final roll and
pitch SD are 0.0168° and 0.0070°. Yaw changes by about 1.30° and has no absolute
heading reference. A six-axis IMU cannot establish compass heading from gravity.

## Status and next work

The available slow-mode motion and flat-return check is complete. The recorder
is closed. The same motor-disabled slow image remains installed.

Keep T08 stationary edge acceptance deferred until hands-free support exists.
Keep T09 provisional: transfer of the correction to ±16 g, controlled dynamic
accuracy and reliable startup still require evidence. Earlier fast-mode results
remain stationary results. This test does not prove tolerance to motor vibration.

The subsequent [three-start repeatability check](HW123_STARTUP_REPEATABILITY_2026-11-07.md)
is complete: all three planned starts calibrated and streamed without reported
failed or invalid reads. Earlier failure cause remains unresolved. Next is actual
motor-driver parts and wiring confirmation before a separate propeller-free
one-channel test. Motor vibration and flight remain untested.
