# INT23 startup repeatability — 7 November 2026

Plan before collection: three user-confirmed USB power cycles, with five seconds
unpowered each time. USB only; motors, drivers and battery disconnected. Assembly
component side up, flat, hands-free, cable slack. Retain the current slow INT23
image. No firmware flash, ROM intervention or wiring change during this series.

After each confirmation, open one 60-second capture with --no-reset. This omits
the helper's explicit reset and requests DTR/RTS deasserted before opening.
Port-open transients are not measured and can still reset the board. Therefore
these trials test the combined power-cycle/serial-open procedure, not power-on
behavior independent of the USB host. If the boot precedes capture and startup
is missing, classify it as incomplete evidence, not a sensor failure or pass.

For each trial require readable startup, correct INT23/range configuration,
calibration completion within the firmware's 30-second calibration limit,
at least 30 seconds of subsequent attitude streaming, and zero reported
failed/invalid sensor reads or critical errors. Report corrupted serial records
separately. Stop on a critical IMU failure; preserve it before further diagnosis.
Do not hide failures with extra resets or selective trial replacement.

Three successful starts support only this small observed series. They do not
identify the previous failure cause or establish a general failure probability.
User confirmation is required before each physical power cycle. Close each
recorder before requesting the next power cycle. No motor/flight acceptance.
