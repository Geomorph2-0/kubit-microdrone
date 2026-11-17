# Final restored INT23 slow image — 7 November 2026

After both stationary runs, re-flashed the previously verified slow candidate.
Esptool verified all written image hashes. Current application SHA-256:
9597c964e20587415c79348fa6848844dc02390ac5861e47c0b1bd9b6839f579.
No motor/controller/PWM or radio outputs. User-authorized unattended check.

One-minute capture confirms SDA21/SCL22/INT23, 100 kHz/100 Hz slow mode,
±16 g/±2000 dps readback, gyro calibration at 18320 ms and attitude stream.
198 parsed attitude rows, no malformed rows, no reported faults; last periodic
counters ok=5032 failed=0 invalid=0 at 55386 ms. One complete startup after the
intentional capture-open reset. Preboot incomplete fragments retained, not
interpreted as additional complete startups. Capture ended at its time limit
and recorder closed. Firmware remains running while USB supplies power.

The 25000–40000 ms summary window was selected after capture only for descriptive
startup verification, not an independent acceptance/noise trial. Main five-minute
slow and fast windows were selected in advance. No further hardware action while
user absent; next is user-assisted attitude tilt/return with motors disconnected.
