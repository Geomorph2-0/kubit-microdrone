# HW-123 correction trial — next physical task T08

Updated 5 November 2026. [Master tracker](../planning/PROJECT_TRACKER.md) ·
[Candidate analysis](HW123_CALIBRATION_2026-11-05.md).

**Flashed; independent validation remains inconclusive.** See the
[5 November physical results and remaining steps](HW123_VALIDATION_2026-11-05.md).
Fresh six-face means improved, but +Z/−X were held or steadied by hand. Joseph
deferred the hands-free +Z → −X → +Z check and confirmation of the other faces.
The candidate is already installed. The full procedure below remains a reference
for a new session or module; no reflash is needed unless the installed image changes.

Joseph subsequently authorized [provisional ESP-Drone software progression](../../esp-drone/docs/kubit-hw123-integration.md)
using the current readings while hands-free support is unavailable. T08 remains
inconclusive. The standalone image is installed; the separate ESP-Drone candidate
has been built and checked but not flashed.

## What this build does

The standalone diagnostic in `bench-tests/esp32-mpu6050/` applies only the
5 November candidate for the particular HW-123 measured in the report:

| Axis | Offset (g) | Scale |
| --- | ---: | ---: |
| X | +0.03817 | 1.00415 |
| Y | +0.01150 | 0.99530 |
| Z | +0.05154 | 1.02034 |

`corrected_g = (raw_g - offset_g) / scale`.

It retains SDA21/SCL22, 100 kHz I2C, the existing 100 Hz sensor setting and
approximately 5 Hz polling/logging, +/-2 g acceleration, +/-250 degrees/second
gyro and existing filtering. INT is unused. No motor, radio or battery code is
included. Gyro output remains raw; no fixed gyro offset was added.

This candidate is specific to the measured HW-123. For a different
module, raw fields remain useful, but disregard the corrected fields until that
module has its own measured calibration. A separate opt-in ESP-Drone bench image
now includes the provisional candidate with scalar normalization bypassed; it
has been built but not flashed. Physical transfer to its +/-16 g range still
needs validation; startup gyro-bias estimation is preserved.

A successful transaction with all six motion channels exactly zero is logged
as `INVALID`, without corrected output, and excluded from valid readings. The
temperature bytes are ignored by that detector. Individual zero axes are valid.
This catches the observed fault pattern, not every possible sensor failure.

## Session — about 10–15 minutes

Keep the tested wiring arrangement. USB-only power; motor drivers, motors and
battery disconnected. Unplug USB before any wiring change.

| ESP32 | HW-123 |
| --- | --- |
| 3V3 | VCC |
| GND | GND |
| GPIO21 | SDA |
| GPIO22 | SCL |
| GND | AD0 |

An existing INT-to-GPIO19 connection may remain; this diagnostic does not use it.
Leave XDA/XCL unconnected. Record the wiring repair if known; do not invent a
specific faulty jumper or breadboard contact from the successful test alone.

In a fresh terminal:

```bash
esp_idf55
cd /home/rbj/Documents/Projects/microDrone/bench-tests/esp32-mpu6050
idf.py -p /dev/ttyUSB0 monitor
```

Use the actual detected port if different. Close other monitors first. Only if
the candidate is no longer installed, use `idf.py -p /dev/ttyUSB0 -b 115200 flash monitor`.
Flashing replaces the image on the ESP32; it does not alter the separate ESP-Drone build.
Exit the monitor with Ctrl+].

1. Confirm `5 November HW-123 candidate` in the banner and address/identity `0x68`.
2. Save the complete output, beginning at startup. Record 30 seconds stationary.
3. Move through component side up/down, header edge up/down, then the other two
   opposite edges. Note each physical pose and its log timestamp; do not assume
   this physical order is +X/-X/+Y/-Y/+Z/-Z.
4. Allow five seconds settling, then record ten seconds supported and motionless
   per face. Move slowly; do not reset between poses or strain the wires.
5. Give the previously noisy +Z pose a firm nonconductive support. Do not infer
   accuracy from a hand-held or visibly tilted pose.
6. Return to the starting pose and record another 30 seconds.
7. Save the log as a new dated evidence file, with the pose/timestamp notes in a
   companion Markdown file. Never overwrite the source calibration capture.

Output fields on every valid sample are:

```text
raw_accel[g]=x,y,z raw_norm=... corrected_accel[g]=x,y,z corrected_norm=... gyro_raw[dps]=x,y,z
```

Approximately every five seconds, cumulative polling totals report:

```text
Read totals: valid=... invalid=... transport_failed=...
```

`valid` counts samples passing this specific payload check. It is not a flight
health certification or a count of all internal 100 Hz sensor acquisitions.
Invalid payloads have a separate error line and no corrected sample line.
Transport failures are logged separately; five consecutive transport failures
stop acquisition. An invalid payload is not an I2C error and does not trigger an
automatic reset. If either kind of failure appears, preserve the surrounding log,
stop this validation attempt and inspect the connection with power disconnected.

## Analysis and acceptance

For each labelled stationary window, calculate raw/corrected mean magnitude,
population standard deviation and absolute departure of the mean from 1 g.
Exclude transitions, clipped handling samples, invalid messages and malformed
lines; report excluded counts and any faults rather than silently hiding them.
Use fresh windows, not the fitting capture. Preserve all raw logs.

Require all six identifiable stable faces, no all-zero episode/read failure or
unexplained reset, improvement toward 1 g across faces without a meaningful
regression hidden by overall averaging, and return-to-start consistency with
observed stationary variation. If movement/noise makes improvement ambiguous,
mark T08 inconclusive and repeat the affected supported pose. A noisy +Z result
requires better data before coefficients are changed. Numeric flight-accuracy
limits are not established by this bench-improvement test.

The next engineering work after acceptance is ESP-Drone range/normalization
integration and flight-rate reliability (T09). Re-test every GY-521 separately.

## Software verification — 5 November 2026

The [verification record](evidence/2026-11-05/software-verification.json) includes
source/image hashes and the scope of checks performed.

- Host C regression passed: six source-report means map to +/-1 g within raw
  quantization tolerance; signed extrema, raw gyro and individual zero axes work;
  all-six-zero input is rejected even with nonzero temperature; stale corrected
  output is cleared on rejection. This checks arithmetic, not physical accuracy.
- ESP-IDF v5.5 build for classic ESP32 passed. Application size: 183040 bytes
  (`0x2cb00`), with 83% of the 1 MiB application partition free.
- No hardware was flashed during implementation. ESP-Drone runtime code and
  sensor settings were not changed.

Reproduce the focused host check from the workspace root:

```bash
cc -std=c11 -Wall -Wextra -Werror -I bench-tests/esp32-mpu6050/main \
  bench-tests/esp32-mpu6050/tests/test_candidate.c -lm -o /tmp/kubit-test-candidate
/tmp/kubit-test-candidate
```
