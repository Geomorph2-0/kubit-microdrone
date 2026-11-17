# INT23 attitude tilt/return attempt 03 — 7 November 2026

COMPLETE. Recorder closed normally after the final hands-free return window.
USB only; motors, drivers and battery disconnected. Original soldered/taped
HW-123, slow INT23 image unchanged, no flash.

See [full report](../../../HW123_ATTITUDE_TILT_RETURN_2026-11-07.md).
Readable startup and calibration recovered after E29. Capture requested no
explicit reset, but one actual fresh boot was observed; port-open transients
were not measured. No subsequent readable application startup occurred.

User confirmed each manual cycle completed and returned hands-free. Header-edge
cycle primarily moved pitch, −32.33 to +28.49 degrees. Other side-edge cycle
primarily moved roll, −13.01 to +21.26 degrees. No independent angle reference.

windows.json preserves the preselected flat windows and marked motion intervals.
Each named JSON analysis was regenerated against the final closed serial.log.
Files ending snapshot.json describe earlier prefixes; their source hashes are
intentionally different from the final raw log. Preserve these snapshots.
return-comparison.json compares initial and final mean acceleration vectors.
Direction difference 0.460886 degrees; magnitude delta +0.000117583 g.

3751 parsed attitude rows. Three damaged serial rows and the partial final row
were excluded. Final counters: 79681 successful, zero failed, zero invalid reads.
No readable sensor fault records. Three flat windows each contain 143 rows.
Raw serial bytes and operator markers are preserved. No vibration/flight or
stationary edge acceptance. Earlier startup failure cause remains unresolved.

capture-tool.json records the new optional --no-reset capture helper. This source
change follows the frozen repository audit. Default reset behavior is retained.
