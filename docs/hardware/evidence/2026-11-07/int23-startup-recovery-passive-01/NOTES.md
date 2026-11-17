# Passive serial read after successful ROM diagnostic — 7 November 2026

Opened the serial device with DTR/RTS requested deasserted before open and no
explicit reset command. OS/USB-driver transients were not measured. Despite no
explicit reset, one fresh application startup is visible in the captured data;
therefore do not claim uninterrupted firmware operation from the prior session.
No flash or sensor configuration change was requested.

Readable ESP-Drone startup and sample output returned. Slow mode, INT23 and range
readback appear. The calibration-complete line is not readable in this capture,
but attitude samples imply that the task passed its calibration gate.
Results are in analysis.json. The short 24000–29000 ms window was selected after
capture for descriptive startup confirmation, not independent static acceptance.
Preboot repeated suffix fragments remain preserved, origin unresolved.

This establishes recovered readability and a successful startup in this capture,
not the root cause or a permanent fix for previous I2C/UART failures. A new
continuous motion capture uses the same deasserted-signal option in the helper.
The helper now supports --no-reset while preserving its default reset behavior.
