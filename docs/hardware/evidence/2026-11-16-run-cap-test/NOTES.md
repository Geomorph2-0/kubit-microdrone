# ESP-Drone 5 s run-cap test (16 Nov 2026, Africa/Lagos)

Source: the user's pasted script output and serial-monitor text, plus a stopwatch
reading. No capture file. Image: `esp-drone/build-kubit-motor-bench`. Props off.

Command: `KUBIT_ALLOW_LONG=1 python tools/kubit_motor_test.py 1 16000 7`
(motor 1, about 24 % duty, 7 s requested through the `motorPowerSet` path).

## Reported
- Monitor printed `KUBIT MOTORS LATCHED OFF: maximum run time. Reset to clear.`
  at board time 19887 ms, with no reboot and no other KUBIT line.
- The user timed the motor by stopwatch at about **5.5-6.5 s**, allowing for
  about 1 s of start-up delay in starting the stopwatch.

## Reading (Claude)
- The 7 s request would have run the motor for 7 s if nothing else stopped it.
  A run shorter than that, plus the latch line, means the firmware cap stopped
  it, not the script.
- The firmware setting is 5000 ms from the first nonzero output. A hand stopwatch
  with about 1 s uncertainty is consistent with 5 s but cannot confirm the exact
  value. The board log does not show when the run began.

## Limits
- One run, one motor (M1), props off, `motorPowerSet` path (not a thrust-setpoint
  run). Latch cleared only by reset; whether a reset restores motor control was
  not reported for this run. Motor current not measured.
