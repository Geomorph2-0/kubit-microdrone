# One-motor GPIO25 bench test

This is a **separate** classic ESP32 firmware image. It does not read the
MPU-6050 or run ESP-Drone. It waits for `t` (200 ms) or `l` (2 seconds) on
UART0, then holds GPIO25 off. While the motor runs, `s` stops it early. Each
boot accepts only one run; a reset arms one further run but does not start it
automatically. No PWM, radio control, or flight logic is included.

## Before flashing

- Remove the propeller and secure the motor and insulated AO3400 assembly.
- Check AO3400 gate/source/drain, 150 Ω gate resistor, 10 kΩ gate-source
  pull-down, and a flyback diode with its striped cathode at motor positive.
- Use a current-limited motor supply set for the actual motor's rated voltage.
  Connect supply negative to ESP32 ground. Do not use the ESP32 3V3 or 5V pin
  to supply motor current.
- Keep the motor supply **off while flashing**. The ESP32 can be powered from
  USB for this bench test. Do not connect an unverified second 5 V source to
  the development board while USB is connected.

## Build and run

From a terminal with ESP-IDF v5.5 active:

```bash
cd ~/Documents/Projects/microDrone/bench-tests/esp32-one-motor
idf.py build
idf.py -p /dev/ttyUSB0 -b 115200 flash monitor
```

Use the board's actual serial port if different. After the boot log says
`GPIO25 LOW`, turn on the current-limited motor supply. Confirm the motor stays
off, including while EN/reset is held. First type lowercase `t` in the monitor
to check the replacement MOSFET with a 200 ms pulse. Turn motor power off;
reset the ESP32 to rearm, then turn motor power on after the `GPIO25 LOW` log.
Type lowercase `l` for a run capped at 2 seconds. Type `s` to stop it early;
disconnect motor power immediately if the serial stop does not work. Turn motor
power off after the run. Record supply voltage, current-limit setting, observed
current if measurable, whether the motor started, and whether the MOSFET or
wiring warmed. Stop immediately if current limit trips persistently, the motor
continues running, the ESP32 resets, or anything heats unexpectedly.

This flash replaces the current sensor-only firmware. Flash that image again
to return to sensor readings.

## Bench observation — 11 November 2026

The first AO3400 measured 30.9 Ω between gate and source, and the motor ran
while EN/reset was held. After replacing that AO3400, the user reports that
the motor stays off during reset. The commanded `t` pulse has not yet been
reported for the replacement device. Record its result and measured supply
current separately from the earlier pulse on the first device.

## If the motor runs while EN/reset is held

Stop the motor supply and do not repeat a powered reset yet. GPIO25 is
high-impedance during reset, so firmware cannot keep the MOSFET off then. The
external 10 kΩ resistor must connect **gate to source** at the AO3400, with
source connected to the shared ground. A pull-down on the ESP32 side of the
150 Ω resistor is less reliable if the gate lead or resistor joint is open.

With all power disconnected, measure resistance directly between the MOSFET
gate and source. Expect about 10 kΩ; a high/open reading means the pull-down
is absent, misplaced, or has a bad joint. Then check continuity from source to
the motor supply negative and ESP32 GND, and verify the SOT-23 orientation.
If that checks out, leave the motor supply disconnected and measure gate-to-
source voltage while holding EN with the ESP32 powered. It should remain near
0 V. If the motor still runs with a confirmed near-zero gate-to-source voltage,
inspect the drain/source wiring and MOSFET for a fault. Restore motor power
only after a held-reset test leaves the motor stopped.
