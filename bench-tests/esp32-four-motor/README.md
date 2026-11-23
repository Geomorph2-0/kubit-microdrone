# Four-motor GPIO bench test (14 Nov 2026)

Separate classic-ESP32 image, **not ESP-Drone**. It drives the four gates
directly, one at a time, with plain on/off pulses (the same path as
`../esp32-one-motor`), so it tests the motor hardware without the ESP-Drone
flight path. **Propellers stay OFF.**

| Key | Motor | GPIO | Spin |
| --- | --- | --- | --- |
| 1 / a | M1 front-right | 13 | CCW (white/black) |
| 2 / b | M2 rear-right | 32 | CW (red/blue) |
| 3 / c | M3 rear-left | 19 | CCW (white/black) |
| 4 / d | M4 front-left | 4 | CW (red/blue) |

Digits give a 200 ms pulse, letters a 2 s pulse, `s` stops a running pulse.
One motor at a time, 1.5 s rest between pulses, 30 s total on-time per boot.
All gates are held low at boot.

**Note (23 Nov 2026, user decision, E46):** the user discarded the fuse and 150 Ω gate-resistor checks; this requirement is kept below as the original text and is not passed.

**Power (original text):** put a 1-1.5 A fuse (or a series resistor for first checks) and a
switch in the battery positive lead. A bare cell can push several amps into a
fault. Keep the motor supply **off while flashing**.

```bash
source ~/.espressif/v5.5/esp-idf/export.sh
cd ~/Documents/Projects/microDrone/bench-tests/esp32-four-motor
idf.py build
idf.py -p /dev/ttyUSB0 -b 115200 flash monitor
```

Status: flashed 14 Nov 2026; M3 driver burnt (reversed diode, bare cell, no fuse, E38). 15 Nov: user reports all four motors responding after repairs (E39). 16 Nov: user reports all four directions as expected (E43) and serial `s` working (E39). Fuse, 150 Ω gate resistors and diode orientation on M1/M2/M4 are still unconfirmed (18 Nov audit).
