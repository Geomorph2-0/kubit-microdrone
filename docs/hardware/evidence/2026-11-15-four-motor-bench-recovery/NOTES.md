# Four-motor bench test: all four channels responding (15 Nov 2026, Africa/Lagos)

Source: the user's chat report. No capture, photo or meter log was supplied;
nothing here was measured by Claude. Follows E38 (burnt M3 driver).

## Reported
- After replacing the burnt AO3400 on M3 (gate-to-source then read 10 kohm),
  correcting the reversed flyback diode on that channel, and re-checking the
  gate wiring and the 10 kohm pull-downs on the four channels, the user reports
  that **every motor is responsive 100 % of the time "for now"**.
- Image used: the four-motor GPIO test image (`bench-tests/esp32-four-motor`).
- Earlier in the same session only one of four channels read the expected
  about 10.15 kohm from GPIO to GND. The user reports the other channels had
  **solder bridges**, now fixed. Interpretation (Claude, not measured): a bridge
  across the 150 ohm gate resistor would explain the 0 ohm gate-to-GPIO readings,
  and bridges can also explain channels that did not respond. Which pads were
  bridged on which channel was not reported.

## Reported 16 Nov
- The user reports that **all motors turn in their expected directions** (M1/M3
  CCW, M2/M4 CW, seen from above, props off). How it was checked (key, run time,
  marker on the shaft) was not described.

- The user reports that the serial `s` command stops a pulse (four-motor image).
  Which motor, run length and how quickly it stopped were not described.

## Not reported (open)
- Which keys were pressed, and for how long.
- Whether a fuse or series resistor was fitted this time, and the supply used.

- Whether the 2 s pulse limit ended each run by itself.
- Whether the ESP-Drone path (parameters, cfclient) works now with the same
  hardware; it never moved a motor earlier, cause not established.
- Whether GPIO19 passed the drive check after the M3 failure.
- Duration and number of runs behind "100 % of the time".
