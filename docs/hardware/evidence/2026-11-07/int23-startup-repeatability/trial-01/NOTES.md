# Startup repeatability trial 1

User confirmed five-second USB disconnection and reconnection, component-up,
flat and hands-free, USB only. No explicit reset requested; readable boot says
POWERON_RESET. Port-open signal transients remain unmeasured.

Readable INT23, slow mode, MPU connection OK and ±16 g/±2000 dps range readback.
Calibration completed at 18320 ms. 198 fully parsed attitude rows span
18320–59685 ms (41.365 seconds). Final periodic counters at 55386 ms:
5032 successful, zero failed, zero invalid. No readable critical faults.
One partial line at timed recorder closure was excluded.

Trial meets the predefined observed-start criteria. Recorder closed normally
after 60 seconds. No firmware flash, ROM diagnostic or extra reset. Next physical
power cycle requires user confirmation. This single result does not resolve
prior I2C/serial failures. analysis.json selects a descriptive 25000–55000 ms
window; its whole-log fields cover the complete closed capture.
