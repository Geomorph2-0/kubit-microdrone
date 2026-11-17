# Four-motor GPIO bench test: burnt driver on M3 (14 Nov 2026, Africa/Lagos)

Source: user's chat reports and bench readings. No capture file; nothing here
was measured by Claude.

Setup (user-reported): `bench-tests/esp32-four-motor` image flashed to
`/dev/ttyUSB0` (Claude ran the flash, user approved). Power: bare 1S Li-ion cell
(3.91 V afterwards), **no fuse, resistor or switch**. Props off. All four motors
wired and soldered to their channels.

## Reported
- During a 1-4 key pulse, the AO3400 on the rear-left channel (M3, GPIO19) gave
  off smoke and was destroyed. User identified the cause as a **reversed flyback
  diode** on that channel.
- After the failure, gate-to-source on the burnt channel reads about 5.8 kohm
  (about 10 kohm before). The cell still reads 3.91 V.
- Gate-to-GPIO reads 0 ohm on all four channels (a 150 ohm series resistor was
  expected). Not yet resolved.
- Earlier ESP-Drone motor-bench attempts (parameter writes, user-run script) did
  not move any motor; the serial log showed no latch or reset. Cause not
  established. A reversed diode on this channel could not have been the whole
  story if other channels also failed to spin; this stays open.

## Interpretation (Claude, not measured)
A reversed diode across the motor conducts when the FET turns on, shorting the
cell through the diode and FET. That fits the smoke. The first AO3400 failure on
the one-motor bench (13 Nov) may have had the same kind of cause; unconfirmed.

## Limits and open items
- Diode orientation on the other three channels, motor lead resistances and the
  gate resistors were not yet checked at the time of writing.
- GPIO19 health after the failure was not reported.
- No motor has been confirmed to spin on any of the four channels.
