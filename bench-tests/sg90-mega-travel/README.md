# SG90 travel verification — restored 180-degree tester

The extended-range experiment has been cancelled at the user's request.
The custom pulse driver, 270/360 sweep profiles, unrestricted mode and probes
have been removed. The sketch now uses the standard Arduino Servo library and
rejects commands outside **500–2500 us**.

**Upload this restored sketch to replace any experimental firmware already on
the Mega. Editing these files does not change firmware currently running on it.**
If a previous sweep is running, send `!` in Serial Monitor to stop its pulses.

## 1. Wiring for the available USB-only setup

Unplug USB while wiring. Use **one servo only**, unloaded apart from its supplied
horn and a very light paper pointer. Leave the other servo completely disconnected.

| SG90 lead, usual color | Mega connection |
|---|---|
| Signal: orange/yellow | **D9** |
| Supply: red | **5V** |
| Ground: brown/black | **GND** |

Confirm the actual lead functions if the colors differ. Connect the Mega to USB
after checking the wiring. The servo must not be powered from D9, 3.3V or VIN.

A USB-powered Mega can often support a preliminary check of one unloaded micro
servo, but available current depends on the computer, cable, board and servo.
Stalling or abrupt load changes can cause voltage drops. If the board restarts,
the startup banner repeats, USB disconnects, or the servo chatters/moves erratically,
stop and treat the result as **power-limited**, not proof of its mechanical range.
If it buzzes persistently, clicks, heats up or stops advancing despite additional
commands, stop immediately; do not hold it against an endpoint.

The `!` command stops control pulses when received, **not power**. Disconnect USB
if the servo continues straining. An idle timeout also stops pulses, but it is
not stall detection. The sketch has no current, temperature or shaft sensor.

If USB power proves inadequate, repeat with a regulated 5V external servo supply
with appropriate current capacity (a 2A-rated supply is a useful one-servo bench
choice). Servo red goes to that supply's +5V; servo ground and Mega GND share the
supply ground; D9 remains the signal. Keep the externally supplied +5V separate
from the Mega's 5V pin while the Mega is USB powered. Repeat final travel checks
with the intended actuator power source before fixing the platform geometry.

## 2. Upload the sketch

1. Open `sg90-mega-travel.ino` in Arduino IDE.
2. Select **Arduino Mega or Mega 2560**, processor **ATmega2560**, and its actual port.
3. Use the Arduino Servo library. Install it through Library Manager if missing.
4. Upload. Open Serial Monitor at **115200 baud**, with **Newline** or **Both NL & CR**.
5. Confirm the startup message says output is **OFF**. Opening Serial Monitor
   commonly resets the Mega; this sketch does not automatically start motion.

Compile command on this workspace (compiles only, does not upload):

```bash
arduino-cli compile --fqbn arduino:avr:mega \
  --library /home/rbj/.arduino15/libraries/Servo \
  --build-path /tmp/microdrone-sg90-mega-build \
  bench-tests/sg90-mega-travel
```

## 3. Set up the angle measurement

- Tape/clamp the servo **case** so it cannot rotate. Keep its output shaft visible.
- Secure the supplied horn with its supplied center screw. Attach a light paper
  pointer, approximately 50–60 mm long measured from the shaft center. Do not use
  a heavy lever or push the shaft around by hand.
- Hold a protractor or the supplied printable full-circle scale stationary,
  centered on the shaft and perpendicular to it. The pointer must rotate freely
  above the scale without rubbing. View straight along the shaft to reduce parallax.
- Initially keep hands clear and send `c`. The first move to the 1500-us reference
  can be abrupt because the starting physical angle is unknown. Once settled,
  rotate/align the **scale**, not the powered shaft, to set the pointer reading to 0.
- 1500 us is only our reference; it is not assumed to be the true mechanical midpoint.

For the printable SVG, print at **100% / actual size** and check the 100 mm line
with a ruler. Its center circle is an optional shaft clearance opening, not a
servo mounting-hole specification. A commercial protractor works equally well.

## 4. Start with small movements

Send **one command at a time**, observe the motion, and wait for `AT COMMAND` plus
physical settling before recording an angle. Do not paste a command sequence.

| Command | Action |
|---|---|
| `c` | Start at 1500 us; if already on, return gradually to 1500 us |
| `+` / `-` | Increase/decrease the pulse by 10 us |
| `]` / `[` | Increase/decrease by 2 us |
| `p 1400` | Request that pulse; limited to 100 us change in default mode |
| `wide` | Enable 500–2500 us and larger manual targets; does not move the servo |
| `s` | Show status and refresh the 60-second activity timeout |
| `!` | Stop pulses as soon as the character is received |
| `h` | Print help |

First try `c`, then `+`, then `-`, then `c`, separately. Confirm that the servo
holds a position, moves in both directions and returns consistently. If it keeps
spinning instead of holding, stop and report that behavior; it may not be the
expected positional servo.

Once these small movements are healthy, approach lower pulse values in 50–100 us
increments **only while comfortably away from an endpoint** (for example, `p 1400`
from 1500 us). Near a suspected endpoint use 10 us, then 2 us increments. Record
pulse and signed angle. Return to `c`, then investigate higher pulses the same way.

The initial software window is 1000–2000 us. **Those are not guaranteed-safe
mechanical endpoints.** Stop earlier if the physical behavior demands it. The
sketch ramps pulse commands at 5 us per 20 ms, but cannot guarantee a particular
shaft speed or detect a collision.

Send `wide` to enable the measured 500–2500 us interval directly, without
repeated window extensions. It allows larger manual targets with the gradual
ramp retained. `lo` and `hi` can still expand the initial window incrementally,
but never past 500/2500 us. Re-arming after stop resets to 1000–2000 us.

After 60 seconds without a command, output stops. `s` refreshes that timeout.
There are no automatic sweeps, endpoint probes, free mode or configurable sweep
profiles. Out-of-range `p` commands and the removed commands are rejected.

## Measurement conclusion and next step

The user reports 500 us → 0°, 1500 us → 90°, 2500 us → 180°, with only minimal
extra motion beyond this interval, and has chosen to treat the servos as 180°
actuators. No further endpoint exploration is planned. These are user-observed
angles, not readings acquired by this software. Keep per-unit pulse calibration
and endpoint reserve in the final mechanism; do not assume both units have
identical direction or linearity.

The verified fixture layout needs 90° pitch and 270° roll. Its roll joint therefore
needs a wider-travel actuator, travel-increasing transmission, or two serial
roll servos sharing the motion. See the updated hardware design decision.

The payload remains the complete IMU breakout board. No IMU is needed for this
standalone servo tester. The Mega remains temporary verification equipment.

## Validation

See `VALIDATION.md`. Compilation and host tests do not establish loaded accuracy.
The printable `protractor.svg` and its 100 mm check bar remain available.
