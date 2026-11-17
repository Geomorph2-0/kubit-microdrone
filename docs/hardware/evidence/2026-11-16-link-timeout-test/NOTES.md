# ESP-Drone link-timeout (setpoint watchdog) bench test (16 Nov 2026, Africa/Lagos)

Source: the user's pasted script output and serial-monitor text. No capture
file. Image: `esp-drone/build-kubit-motor-bench` (USB-forward pins). Props off.
The user passed `--fuse-fitted`; whether a fuse or current limit is actually in
the battery lead was asserted by that flag, not otherwise reported.

Script: `tools/kubit_link_timeout_test.py` sends thrust 15000 to all four motors
for 1.5 s at 20 Hz, stops sending setpoints (link stays open) and logs
`motor.m1-m4` and the controller thrust.

## Reported result (third version of the script, with keep-alive reads)
- Logged mixer outputs went from nonzero to **0 about 2.06 s after the last
  setpoint** (expected about 2.0 s from `COMMANDER_WDT_TIMEOUT_SHUTDOWN`).
  `cmd_thrust` and `actuatorThrust` stayed 15000 until about +2.0 s and read 0 at
  +2.11 s. The user saw and heard all four motors move.
- Peaks of the logged mixer outputs: m1 11355, m2 22939, m3 41559, m4 13399.
  These are before the firmware's 30 % cap (19660). The spread is large because
  the attitude controller reacts to the board's tilt on the bench; m1 reads 0
  for most of the run.

## Earlier runs (not usable)
- Two earlier runs, and a third with a timeline, reported "did not reach 0". In
  the timeline run the log stream stopped about 1.0 s after the last setpoint, so
  those verdicts were data gaps, not evidence of failure. Cause of the gaps not
  proven. Sending a keep-alive parameter read every 0.1 s in the watch phase fixed
  it, which is consistent with the laptop's Wi-Fi going idle when it stopped
  transmitting (earlier pings spiked to 0.4-1 s). Not confirmed.

## Serial monitor notes
- The pasted monitor was started from `bench-tests/esp32-four-motor`, so its
  "Checksum mismatch between flashed and built applications" warning is explained:
  it compared the board against the four-motor ELF. Harmless for this test.
- The paste starts with hundreds of truncated lines (`is: 192.168.43.43`,
  `rst:ets Jul 29 2019 12:21:46`, partial bootloader fragments) before a normal
  boot. That looks like many fast resets or a serial attach glitch. **Cause not
  established and not yet asked about.** After it the board booted normally and
  stayed up through two script runs (two `cksum unmatched` connect lines, no
  reboot between them).

## Limits
- One successful timing run; logs are mixer outputs before the 30 % cap; no
  current measurement; props off; direction on this image not reported.
- The 5 s run cap on this image is still untested.
