# ESP32 and MPU6050: first bench session

**Earlier status — 5 November (historical bring-up guide; see the tracker for current status):** initial bring-up and axis-response testing are
complete for the available HW-123. Read the [tracker](../planning/PROJECT_TRACKER.md)
for all stages. The latest six-position analysis produced a provisional candidate;
the [correction trial](HW123_CORRECTION_TRIAL.md) is now built and ready for the
next physical validation. The stages below document the original bring-up and
remain useful for a new module; they are not a request to repeat completed work.

Hardware availability reported on 2 November 2026: the ESP32 and MPU are now
with Joseph. He identified the available sensor board as **HW-123**; GY-521
modules remain planned purchases for the main prototypes. The present ESP32
reports 4 MB flash and has booted the standalone test. The HW-123 now responds
and streams readings; axis-response checks are complete and independent calibration validation remains pending.
This guide uses the selected
classic 38-pin ESP32 DevKit and the HW-123 MPU6050 breakout.

The [HW-123 manufacturer's listing](https://www.szhwmake.com/prod_view.aspx?FId=t3%3A95%3A3&Id=322&TypeId=95)
specifies MPU-6050, I2C and a 3–5 V module supply with an onboard low-dropout
regulator. The existing sensor test therefore needs no code change for this
documented module; its identity check will verify the responding device.

The first milestone is stable USB communication and plausible motion readings.

**Identification result reported 2 November 2026:** The USB bridge is CP2102
on `/dev/ttyUSB0`. esptool v4.12.0 identified ESP32-D0WD-V3 revision v3.1 and
4 MB flash (manufacturer 0x20, device 0x4016), with flash voltage selected as
3.3 V by a strapping pin. Stub upload succeeded. Crystal detection warned
that an estimated 15.55 MHz differed substantially from its normalized
26 MHz result. A subsequent clock check supports the current sensor test's
40 MHz setting (details below). The existing 2 MB firmware setting remains a
conservative image configuration, not the detected physical capacity.

The subsequent `--no-stub flash_id` check reproduced the same 15.55 MHz warning
and 4 MB flash result. The warning therefore occurs without executing the
uploaded stub; its cause is still unresolved.

**Follow-up:** The manual-reset 9600-baud attempt repeatedly failed to connect
with invalid packet header 0xEC. The automatic-reset/115200-baud clock diagnostic
then succeeded across three samples: UART divider `0x15f` yielded 40.435 MHz;
ROM calibration yielded 39.331, 39.288 and 39.288 MHz with `CK8M_CAL=0x38`.
Both estimates support a nominal **40 MHz crystal**. Keep the existing 40 MHz
configuration and proceed to stage 3; do not repeat the failed 9600-baud attempt.
The discrepancy with the earlier 15.55 MHz estimate remains unexplained.

Diagnostic command retained for reference (already completed):

```bash
python ~/Documents/Projects/microDrone/tools/esp32_clock_check.py --port /dev/ttyUSB0
```

This script does not upload a stub, flash firmware or change eFuses.
Its ROM-calibration calculation follows the installed esptool 4.12 ESP32
implementation; neither estimate alone is an independent physical measurement.

**First application boot reported 2 November 2026:** ESP-IDF v5.5 successfully
loaded `kubit_mpu6050_check` and reached `app_main()` at 160 MHz CPU frequency.
Neither I2C address responded, as expected for the first test with the sensor
disconnected; the application returned normally. The flash-size warning reports
4096 KB detected versus a 2048 KB image header, consistent with the conservative
build configuration. No reset or brownout appears in the supplied log. Proceed
to stage 4 was the next action at that point.

**Connected-sensor result reported 2 November 2026:** The HW-123 responded at
`0x68` with `WHO_AM_I=0x68`. The supplied log contains 393 readings over about
78 seconds, with no reported I2C read failures or intervening resets. The initial
148 readings before 30 seconds are stable: mean acceleration (X/Y/Z) is
`(+0.0652, -0.0209, +1.0783) g`, mean magnitude `1.0805 g`, and mean gyro is
`(-4.7350, +0.0595, +0.1143) degrees/second`. If the module was stationary as
instructed, the X gyro value indicates a substantial zero-rate offset; the
acceleration magnitude is about 8% above 1 g. Later readings change with motion,
including Y gyro from -8.30 to +12.82 and Z gyro from -30.54 to +27.81
degrees/second across the capture. The final stationary-looking segment returns
to approximately the original baseline. Communication and basic response are
demonstrated; this is not a calibration or flight-readiness result. Next, collect
stationary readings in six orientations (+X/-X/+Y/-Y/+Z/-Z upward) and a deliberate
rotation about X. Use those measurements to distinguish accelerometer offsets
from scale errors and verify the remaining gyro axis before firmware integration.

**Additional motion captures reported 2 November 2026:** The first capture has
124 samples over 24.6 seconds, dominated by Z rotation (approximately -171 to
+173 degrees/second). The second has 590 samples over 117.8 seconds and shows
response on all three gyro axes, with no reported read failures or resets.
Six approximate orientations can be inferred from the dominant acceleration
axis; the user did not label them. Selected short windows give +X 1.041 g
(11–14 s), -X -0.967 g (28–30 s), +Y 1.009 g (61–64 s), -Y -0.987 g
(42–44 s), +Z 1.079 g (1–4 s), and -Z -0.966 g (19–21 s). These are dominant-axis
means, not calibrated values. Residual movement and imperfect alignment make
them unsuitable as final calibration constants. The quiet opening segment
again has X gyro near -4.734 degrees/second. Y gyro reaches the configured
range endpoints (+250.13/-250.14 degrees/second) during three samples near
32–33 s, so those transitions are clipped and must be excluded from calibration.
Basic three-axis response is demonstrated; the next measurement task is a
labeled six-face capture with the module supported motionless in each pose.

**Further six-orientation capture — 2 November (historical):** A further 414-sample capture supports
[preliminary bench correction estimates](HW123_BENCH_CALIBRATION.md).
The six faces are inferred rather than labeled and some movement remains.
The quiet opening gyro baseline is approximately (-4.762, +0.034, +0.119)
degrees/second. Correction values and selected time windows are recorded in
the linked note; no firmware correction has yet been applied or independently
validated. There is enough information for an initial bench correction without
another identical capture.

**Integration step prepared on 2 November (subsequently tested):** Use the [ESP-Drone attitude bench](../../esp-drone/docs/kubit-imu-bench.md)
to evaluate the existing startup calibration, filtering and Mahony estimator.
Its separate configuration requires the additional INT-to-GPIO19 wire and leaves
motor/controller initialization disabled. It does not apply the preliminary
six-face corrections on top of the driver's existing correction.

Original first-session sequence (already completed on the bench HW-123):

1. Inspect the boards and prepare USB-only power.
2. Identify the USB serial port and read the ESP32's flash ID.
3. Flash the standalone sensor check with the MPU disconnected.
4. Unplug USB and wire the MPU module.
5. Verify its I2C address and device identity.
6. Check stationary and moving readings.
7. Record the results before adapting the ESP-Drone hardware profile.

## 1. Prepare the bench

Have the ESP32, MPU6050 breakout, USB data cable, five jumper wires and a
nonconductive work surface ready. Headers must be soldered reliably; loose
unsoldered headers are not dependable connections. A multimeter is useful for
checking power and pull-up voltages.

Read the module and pin labels. If the sensor is not the expected HW-123 with
VCC/GND/SCL/SDA/AD0 labels, identify it before applying this wiring table.
Keep the battery, boost converter, motor-driver wiring and motors disconnected.
Power only the ESP32 through USB for this session. Use GPIO labels rather than
counting physical header positions.

The [pinout reference](../../references/hardware/ESP32_DevKit_38pin_Pinout.jpg)
helps locate pins but must match the actual board. Espressif's
[DevKitC guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
describes USB power and the reference board's pin functions; clone boards can vary.

## 2. Establish USB communication

Connect the ESP32 alone with a data-capable cable. In a fresh terminal, outside
the cfclient environment:

```bash
esp_idf55
idf.py --version
ls -l /dev/serial/by-id/ /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
```

Expect ESP-IDF v5.5. Identify which serial entry appears when connecting the
board. Use that entry in place of the example below:

```bash
KUBIT_PORT=/dev/ttyUSB0
python -m esptool --chip esp32 --port "$KUBIT_PORT" flash_id
```

This reads identification information without replacing the stored firmware.
Record the chip description and detected flash capacity. A 2 MB build setting
does not mean the physical board has 2 MB; a larger flash can run this small test.
Stop if the detected chip is not classic ESP32 or its flash is smaller than 2 MB.


If no serial entry appears, try a known USB data cable and another USB port.
If opening it reports permission denied, inspect `ls -l "$KUBIT_PORT"` and
`groups`. On Ubuntu, when the device belongs to `dialout` and your user is not
a member, run `sudo usermod -aG dialout "$USER"`, then log out and log back in.
Reactivate IDF and set KUBIT_PORT again afterward. Do not run IDF as root.

If connection remains at `Connecting...`, close other serial monitors. Hold
BOOT, tap EN/RESET, release BOOT, and retry. This is the manual download sequence
in Espressif's [serial connection guide](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/establish-serial-connection.html).

## 3. Test the ESP32 alone

Keep the sensor disconnected for this first flash. The following installs a
small sensor-only program, replacing any existing firmware on the board:

```bash
cd ~/Documents/Projects/microDrone/bench-tests/esp32-mpu6050
idf.py build
idf.py -p "$KUBIT_PORT" -b 115200 flash monitor
```

Expected application messages include:

```text
Kubit ESP32 sensor-only check; no motor outputs or Wi-Fi
SDA=GPIO21 SCL=GPIO22, 100 kHz; INT is not used
No device at 0x68/0x69. With no sensor attached this is expected.
```

I2C timeout or missing-device messages are expected at this stage. Repeated
resets, brownouts or failure to reach the application are not; resolve the
ESP32/USB issue before adding the sensor. Exit the monitor with **Ctrl+]**.

The test is separate from `esp-drone/`. The existing ESP-Drone portable profile
skips sensor initialization, so it cannot perform this sensor check unchanged.

## 4. Wire the sensor with USB unplugged

For the HW-123 module, begin with a 3.3 V module supply and short wires:

| ESP32 pin | HW-123 pin | Purpose |
| --- | --- | --- |
| 3V3 | VCC | Module power |
| GND | GND | Shared ground |
| GPIO21 | SDA | I2C data |
| GPIO22 | SCL | I2C clock |
| GND | AD0 | Select I2C address 0x68 |

Leave INT, XDA and XCL unconnected for this polling test. GPIO19 is reserved as
the proposed interrupt connection for later ESP-Drone integration, but this
program does not use it. Two GND connections can share a ground rail.

Check VCC/GND and SDA/SCL carefully before reconnecting USB. The ESP32 I2C pins
must use 3.3 V logic. Do not switch VCC to 5 V as a blind fix if detection fails:
MPU6050 breakout variants can differ in regulator and pull-up wiring. With a meter, check the
module's regulated sensor supply and idle SDA/SCL levels against its actual
circuit. The bare MPU6050 supply range is 2.375–3.46 V; a high-dropout regulator
on a clone may leave too little voltage when its VCC is supplied with 3.3 V.
Stop to identify that module if the supply is inadequate or a signal exceeds
3.3 V. The usual module includes pull-ups; inspect them before adding more.

## 5. Confirm detection

Reconnect USB, recheck the port if it changed, and run:

```bash
idf.py -p "$KUBIT_PORT" monitor
```

Press EN once if the initial messages passed before the monitor opened.
With AD0 grounded, expect:

```text
Found device at 0x68; WHO_AM_I=0x68 (MPU6050 expects 0x68)
Readings at 5 Hz: acceleration in g; angular rate in degrees/second.
```

Address 0x69 suggests AD0 is high: inspect that connection. WHO_AM_I remains
0x68 even at address 0x69. An unexpected identity means this test will stop
without configuring the device. A responding address alone does not establish
sensor identity or function.

If nothing responds, unplug USB before adjusting wires. Check common ground,
solder joints, supply voltage, SDA/SCL order, AD0 and module pull-ups. Reconnect
or press EN to rerun detection. Do not repeatedly flash to fix a wiring fault.

## 6. Check motion readings

Leave the module motionless on the bench for 30 seconds. Example output format
(illustrative values, not measurements from your hardware):

```text
accel[g] x=+0.020 y=-0.010 z=+1.010 |a|=1.010  gyro[dps] x=+0.50 y=-0.20 z=+0.10
```

- At rest, acceleration magnitude `|a|` should be roughly 1 g, not zero,
  because gravity is measured. The individual axes depend on orientation.
- Gyro values should settle near zero angular rate, with some bias and noise.
  They measure rotation rate, not the angle at which the board is tilted.
- Gently tilt the module: acceleration moves between axes. Rotate it: gyro
  values change, then return near their resting values when you stop.
- Turn it over and hold it still: the gravity-bearing axis should reverse sign.
- Let it run for a minute without I2C errors, frozen readings or resets.

These are basic plausibility checks, not calibrated tolerances or flight
qualification. Record stationary offsets rather than assuming exact zeros.
Large repeated jumps while stationary, all-zero data or a fixed full-scale
reading need investigation before proceeding.

## 7. Record the result and integration boundary

Send or save:

- A clear description/photo of the actual ESP32 and MPU module markings.
- The chip description and flash-size result.
- The detected address and WHO_AM_I line.
- About ten stationary reading lines and a short note on the tilt/rotation test.
- Whether the one-minute run had communication errors or resets.

The next firmware step, after these checks pass, is to map the actual board
and integrate sensor orientation and data-ready interrupt handling into
ESP-Drone while keeping motor hardware disconnected. Do not enable an entire
reference-board profile just to make the MPU respond: that also selects
peripherals and output pins for a different board. The test does not implement
motor control, attitude estimation, automatic altitude hold or flight tuning.

Repeat the identity, motion and offset checks when the planned GY-521 modules
arrive. HW-123 bench results do not establish the new modules' offsets or
mounting orientation.

Sensor register reference:
[MPU-6000/6050 register map](../../esp-drone/hardware/datasheet/mpu6050/RM-MPU-6000A.pdf).
Supply reference:
[MPU-6000/6050 specification](../../esp-drone/hardware/datasheet/mpu6050/PS-MPU-6000A-00v3.4.pdf).
