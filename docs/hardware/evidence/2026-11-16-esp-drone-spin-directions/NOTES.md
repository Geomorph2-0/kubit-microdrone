# ESP-Drone spin-direction check (16 Nov 2026, Africa/Lagos)

Source: user report in chat. No capture file. Image: `esp-drone/build-kubit-motor-bench`. Props off.

Method (as instructed): board reset (EN) to clear the run latch, then
`python tools/kubit_motor_test.py <n> 8000 2` for each motor n = 1..4, viewing each
motor from above with the USB end forward.

Expected: M1 (GPIO13) CCW, M2 (GPIO32) CW, M3 (GPIO19) CCW, M4 (GPIO4) CW.

## Reported
- "All motors spin appropriately": the user reported each of the four spins in its
  expected direction.

## Limits
- User-reported; per-motor observations were not itemised. Value 8000, 2 s each,
  props off. No current, thrust or temperature measured. Direction with props
  fitted and under load is untested. Fuse in the battery lead is still unconfirmed.
