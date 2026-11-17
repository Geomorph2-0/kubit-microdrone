# ESP32 + MPU6050 bench check

Standalone ESP-IDF v5.5 project for classic ESP32. Follow the
[step-by-step bench guide](../../docs/hardware/ESP32_MPU6050_BRINGUP.md).

The current bench module is HW-123, documented as MPU6050-based. The planned
main prototypes use GY-521 modules. Both use this MPU6050 register interface;
check identity, power, pin labels and motion readings on each actual module.

This program uses GPIO21/22 for 100 kHz I2C, probes 0x68 and 0x69, checks
WHO_AM_I, configures +/-2 g and +/-250 degrees/second, and prints readings at
5 Hz. INT is unused. No motor, battery-monitoring or radio code is included.
As of 5 November it also prints a provisional HW-123-specific acceleration
correction beside raw values. It is a bench trial, not flight firmware or validated
calibration. Follow the [current trial procedure](../../docs/hardware/HW123_CORRECTION_TRIAL.md)
for the next physical session and the [tracker](../../docs/planning/PROJECT_TRACKER.md)
for status. Gyro remains raw. Do not use these coefficients on another module.

The conservative DIO/40 MHz/2 MB flash configuration is a build setting, not
a measurement of the attached board. Read its flash ID before flashing.

From a terminal with ESP-IDF v5.5 active:

```bash
cd ~/Documents/Projects/microDrone/bench-tests/esp32-mpu6050
idf.py build
idf.py -p /dev/ttyUSB0 -b 115200 flash monitor
```

Replace the port with the detected device. Flashing replaces the firmware
currently running on that board. The separate ESP-Drone source and build
remain intact. Exit the monitor with Ctrl+].

Register definitions and scale factors were checked against the MPU-6000/6050
register map bundled at
`../../esp-drone/hardware/datasheet/mpu6050/RM-MPU-6000A.pdf` and the local
ESP-IDF v5.5 I2C master API.

## Build verification — 2 November 2026

Built successfully with ESP-IDF v5.5 for `esp32`. Application size is
`0x2c740` bytes (182,080 bytes), with 83% of the 1 MiB application partition
free. At that build-verification point no board had been flashed. Later raw and attitude
captures are indexed in the [evidence record](../../docs/planning/PROJECT_EVIDENCE.md).

## Correction trial — 5 November 2026

Build passed: 183040-byte image (`0x2cb00`), 83% application partition free.
Host regression passed source-report arithmetic, zero-payload rejection, individual
zero axes, signed conversion and unchanged raw gyro. The candidate was subsequently
flashed and fresh data collected. [Physical results](../../docs/hardware/HW123_VALIDATION_2026-11-05.md)
show improved six-face means, but validation remains inconclusive because +Z/−X
were hand steadied. The remaining task is a hands-free +Z → −X → +Z repeat and
confirmation of the other four faces; the firmware is already installed.

Valid sample fields are `raw_accel[g]`, `raw_norm`, `corrected_accel[g]`,
`corrected_norm` and `gyro_raw[dps]`. This replaces the old raw-only log format.
Read totals separate valid samples, all-six-channel-zero invalid payloads and
transport failures. Invalid payloads have no corrected output and must not be
included in validation statistics. A transaction success alone is not validity.
The [trial guide](../../docs/hardware/HW123_CORRECTION_TRIAL.md) includes test commands,
limits and the supported-pose capture procedure.
