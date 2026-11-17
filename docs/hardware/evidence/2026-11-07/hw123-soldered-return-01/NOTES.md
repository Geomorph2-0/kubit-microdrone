# HW-123 continuous flat baseline/return — 7 November 2026

COMPLETED. User confirmed component side up, hands-free on the same firm
nonconductive surface, USB cable slack. Same USB-only setup and original
correction firmware; no reflash. One intentional reset on opening this capture.
Expected identity 0x68 and candidate banner confirmed. Incomplete repeated
preboot fragments preserved; origin unresolved. Do not infer multiple complete
boots from fragments alone.

Preselected initial hands-free window 30000–60000 ms. After that window, request
brief deliberate tilting and return to the same support position. Record a fresh
confirmation marker, allow at least five seconds settling, then thirty seconds.
No port close/reset between windows. Do not claim continuous return if capture
interrupts or a reset occurs. No stationary edge or motor-vibration acceptance.

## Initial baseline captured

30000–60000 ms: 149 readings; corrected mean magnitude 1.002385 g, population
SD 0.002157 g, mean axes [-0.028149, 0.008738, 1.001950] g. No fault records or
malformed samples at baseline snapshot. `baseline-snapshot.json` hashes the live
log prefix at analysis time; final log will grow.

User prompted to gently tilt in two directions, then return to same spot and
orientation, release hands and leave cable slack, without reset/unplugging.
Return readiness pending. Active serial session 91733; ten-minute capture limit.

## Completed return comparison

User confirmed same spot/orientation, hands-free, no unplug/reset. Marker at
131393 ms; preselected return window 136500–166500 ms: 150 readings, corrected
mean 1.002205 g, population SD 0.001844 g. Initial window: 149 readings,
corrected mean 1.002385 g, SD 0.002157 g. Mean magnitude delta -0.000180 g;
mean-vector delta norm 0.001299 g; mean-vector direction difference 0.073542°.
This is close return agreement in this run, not isolated sensor drift or absolute
accuracy. Both flat windows were explicitly hands-free.

Entire capture: 1001 parseable readings, no malformed/excluded sample records,
no reported sensor faults, one complete application startup, monotonic sample
timestamps, maximum inter-sample gap 220 ms. Deliberate tilt data remain between
windows. No observed application restart between baseline and return. Preboot
fragments remain uninterpreted; the single intentional initial reset is recorded.
STOP/capture_end present; recorder closed normally. Firmware remains unchanged.

This closes the continuous flat return check for this session. Stationary edge
calibration remains deferred; all edge readings were hand-supported. ESP-Drone
range/rate, gyro calibration in that pipeline, motor-vibration and flight checks
remain separate. See final analysis and return-comparison.json.
