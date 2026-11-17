# Milestone 1: HW-123 readings and one brushed motor

This ESP-IDF v5.5 firmware is a **bench demonstration**, not flight control.
It reads the soldered HW-123 at SDA GPIO21/SCL GPIO22 and drives one AO3400
motor channel from GPIO25. The existing INT GPIO23 wire may stay connected;
this image uses I²C polling and does not use INT. The motor is always off at
startup. No Wi-Fi, propeller, or charger is required.

## What the readings mean

- `accel_candidate_g` applies the existing, HW-123-specific six-face candidate
  offsets/scales from `../esp32-mpu6050/main/hw123_candidate.h`. The project's
  six-face acceptance is still inconclusive; this is **not flight-validated**.
- `gyro_zeroed_dps` subtracts a fresh stationary gyro average at startup. Keep
  the sensor motionless until `READY`. This is a zero-rate correction, not a
  full temperature or motion calibration.
- An all-six-axis-zero payload, I²C read failure, or failed startup gyro-zero
  check disables motor commands. A failed sensor read during a run stops the
  motor.
- `motor=%` is PWM duty, not measured RPM.

## Before flashing

Remove the propeller and secure the motor and MOSFET on a nonconductive
support. The corrected reset test with the replacement AO3400 showed that
the motor stayed off while EN was held. Check the 10 kΩ gate-to-source
pull-down, 150 Ω series gate resistor, flyback diode (stripe at motor +),
and shared ground again before this session. Use a current-limited motor
supply set within the actual motor's rated voltage. Keep motor power off while
flashing. The ESP32 may use USB; do not connect a second unverified 5 V source
to the DevKit at the same time.

## Flash and control

```bash
source ~/.espressif/v5.5/esp-idf/export.sh
cd ~/Documents/Projects/microDrone/bench-tests/esp32-milestone-demo
idf.py build
idf.py -p /dev/ttyUSB0 -b 115200 flash monitor
```

Use the actual serial port if different. Flashing replaces the previous
one-motor image. Wait for `GYRO ZERO` and `READY` before turning on motor
power. Sensor data then prints about five times a second. The ESP-IDF monitor
passes keystrokes to the ESP32 even while log lines are printing. The easiest
controls are **single keys, with no Enter needed**:

| Key | Effect |
| --- | --- |
| `v` | Pause/resume displayed sensor lines; sensor reads and fault checks continue |
| `1` | 70% PWM for up to 2 seconds |
| `2` | 100% PWM for up to 0.5 seconds |
| `x` | Stop motor immediately and clear a partly typed command |

For a custom duty and time, press `v` to pause the scrolling display, then
type a command followed by Enter:

| Command | Effect |
| --- | --- |
| `m 70 2000` | 70% PWM for up to 2 seconds |
| `m 100 500` | 100% PWM for up to 0.5 seconds |
| `stop` | Motor off immediately when the command is received |
| `help` | Print command syntax |

Accepted motor commands are `m <30..100> <100..5000>`. The firmware refuses
out-of-range values and commands to change duty while a run is active. Each
run has a 5-second maximum; a `stop` command or sensor error ends it earlier.
For an emergency, **disconnect motor power** rather than relying on the
serial link. If the motor stays on after the time limit, the supply limit
trips persistently, the ESP32 resets, or the driver/wires heat unexpectedly,
cut motor power and inspect the circuit.

## A truthful 60-second recording sequence

1. **0–15 s:** Show the propeller removed, the secured motor, and the serial
   output reaching `READY` with stationary sensor readings.
2. **15–30 s:** Gently tilt the sensor assembly in two directions. Show
   `accel_candidate_g` and `gyro_zeroed_dps` changing and returning near the
   initial values. Keep the motor supply off during handling.
3. **30–50 s:** Put the assembly down securely, switch on the current-limited
   motor supply, and press `1`. Show the motor and `MOTOR ON/OFF` logs. If
   that is clean, press `2` for a second brief run. Press `v` to pause/resume
   the displayed sensor lines if the screen scrolls too quickly.
4. **50–60 s:** Show the motor stopped while sensor readings continue. Turn
   motor power off. State the supply voltage/current and any observed reset or
   warming accurately.

The milestone email supplied by the user calls for a public post tagging
Microscale with `#BuildNigeria2026` and `#BNOpen`, plus a roughly 60-second
video link and three lines on the milestone page: what works, what changed
and why, and what comes next. Do not claim a video, measurements, or a
submission until actually recorded and posted.
