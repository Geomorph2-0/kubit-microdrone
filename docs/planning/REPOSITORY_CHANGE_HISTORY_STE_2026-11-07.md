# Kubit repository change history

Date: 7 November 2026. Time zone: Africa/Lagos.

## 1. Purpose and limits of this report

This report explains the changes that the retained files can show.
It covers both source repositories and the files in the parent workspace.
It also explains the hardware decisions that caused those changes.

The earliest project records refer to 16 October 2026.
Both source repositories were cloned on 31 October 2026.
Their Git records contain no local commits after those clones.
Thus, Git shows the present source differences, but not each intermediate edit.

The parent workspace has no usable Git history.
A saved snapshot from 2 November provides an additional comparison point.
That snapshot contains earlier files, repository states, and checksums.
Some canceled experiments have no retained source copy.
Their descriptions below use the retained cancellation records.
The source hashes were checked again after the report was prepared.

**Complete line-by-line history is unavailable for files without an original version.**
The report does not assign an exact edit date when no record supplies it.
File dates alone do not establish who made a change.

Read the report with these audit files:

- [File index](repository-audit-2026-11-07/FILE_INDEX.md): each retained file in the audit scope and its purpose.
- [Snapshot](repository-audit-2026-11-07/snapshot.json): file sizes, SHA-256 checksums, repository states, and clone commits.
- [ESP-Drone source differences](repository-audit-2026-11-07/esp-drone.patch): exact changes to tracked files since the clone.
- [Added ESP-Drone source](repository-audit-2026-11-07/esp-drone-added.patch): complete text of added files.
- [Client source differences](repository-audit-2026-11-07/crazyflie-clients-python.patch): exact changes to tracked client files.
- [Workspace differences](repository-audit-2026-11-07/workspace-since-2026-11-02.patch): changes against the saved originals.

The index lists 280 retained project files at audit closure.
The audit deliverables have a separate list because this report was made after the initial snapshot.
The index excludes unchanged library source, package downloads, Python bytecode, and compiler intermediate files.
It includes local configuration files and the principal firmware images when available.
A class description explains repeated evidence files; the index identifies each file separately.

## 2. Language used in this report

This report uses short sentences, direct verbs, and consistent technical names.
It applies ASD-STE100 writing guidance from the official [description](https://www.asd-ste100.org/about_STE.html) and [FAQ](https://www.asd-ste100.org/STE_faq.html).
The official full PDF could not be retrieved during this audit.
A complete check against its dictionary was therefore unavailable.
This document is an STE review draft, not a claim of certified conformity.

Technical nouns include firmware, repository, commit, checksum, interrupt, payload, calibration, filter, servo, and telemetry.
File names, command names, software symbols, and product names retain their exact spelling.
They are technical identifiers.

| Term | Meaning in this report |
| --- | --- |
| Repository | Source files that Git controls. |
| Workspace | Both repositories and the parent project files. |
| Clone commit | The source revision obtained when the repository was copied. |
| Build | Conversion of source code into a firmware image. |
| Flash | Copy a firmware image to the controller. |
| Bench mode | A diagnostic mode with motor control disabled. |
| Payload | The sensor bytes from one read operation. |
| Bias | A repeatable offset in a measurement. |
| Scale factor | A multiplier or divisor used to correct measurement size. |
| Calibration candidate | Correction values that still require independent checks. |
| Read counter | A count of read operations serviced by the firmware. |
| Evidence | A retained log, source comparison, result, or user report. |

## 3. Source origins and project direction

| Date or period | Main recorded change |
| --- | --- |
| 16–23 October | Defined the kit, audience, team work, and early project documents. |
| 25–31 October | Prepared public and application text; selected existing applications and reusable firmware. |
| 31 October | Cloned both repositories, repaired the client installation, and prepared controller builds. |
| 1 November | Updated component choices, supporting parts, prices, and the procurement plan. |
| 2 November | Organized the workspace and completed initial controller and IMU checks. |
| 2–4 November | Added the attitude bench and recorded faults, motion responses, and slow-mode results. |
| 5 November | Added the correction candidate, independent-trial records, regression tests, and provisional integration. |
| 6 November | Added the servo tester, canceled endpoint extension, and prepared fixture Reviews A and B. |
| 7 November | Checked soldered modules, restored the HW-123, changed INT to GPIO23, and recorded new results. |
| This audit | Added the complete retained-change report, source comparisons, and file index. |

### C01. We selected ESP-Drone as the firmware base

The firmware repository came from `espressif/esp-drone`.
Its clone commit is `9d5a4f85199ea056f40472b2248e10dcb6988b5c`.
We reused its sensor drivers, attitude estimator, communication system, and control code.
We added diagnostic functions for the available hardware.

The clone already contained support for the selected ESP-IDF versions and several controller families.
Those upstream changes are not local Kubit changes.
In particular, this work did not write the existing ADC driver or battery telemetry implementation.

### C02. We selected an existing desktop client

The client repository came from `qljz1993/crazyflie-clients-python`.
Its clone commit is `76d509343d37bd6e0292adb62295d8deb0fc7d1a`.
The selected client already contained ESP-Drone communication support.
We repaired its local installation instead of making a new control application.

Existing phone applications remain part of the project plan.
The retained files do not establish a completed phone-to-drone acceptance test.

### C03. We selected the classic ESP32 for the current prototype

An earlier diagnostic build targeted ESP32-S3.
We then prepared the available classic ESP32-WROOM-32 development board.
Identification showed an ESP32-D0WD-V3, revision 3.1, with 4 MB flash.
The USB bridge is a CP2102.

The firmware image still uses a conservative 2 MB flash layout.
This explains the startup message about the larger physical flash.
It does not mean that the controller has only 2 MB flash.

### C04. We retained the earlier S3 build

The directory `firmware-archives/esp32s3-diagnostic-2026-10-31/` contains the earlier configuration and image files.
It also retains the dependency lock and flash arguments.
This prevents the change to classic ESP32 from removing the earlier result.
The S3 archive records a successful build, not a hardware test.

## 4. Desktop client changes

### C05. We limited the setuptools version

In `crazyflie-clients-python/setup.py`, we changed `setuptools` to `setuptools<82`.
The client and its selected library still use `pkg_resources`.
The version limit keeps that dependency available.
The project record confirms that the client window opened after the installation repair.
It does not confirm a radio link or flight control.

### C06. The local release-version file changed

`RELEASE-VERSION` changed from `2024.7.1` to `2019.09.post780.dev0+76d5093`.
This is the version string present in the local installation.
It is not evidence of a new published client release.
The 2 November snapshot already contains this change.

No local difference appears in the client user-interface source.
The battery display, log functions, plots, and control tabs came from the existing client.

## 5. ESP-Drone configuration and source changes

The current firmware repository has eight changed tracked files and ten added files.
The following items explain their functional changes.
The saved patches contain every retained changed line.

### C07. We added a configuration for the classic ESP32

`sdkconfig.defaults.esp32` selects the portable-safe profile and native Wi-Fi.
It selects a dual-core ESP32 at 240 MHz and does not require PSRAM.
It disables motor startup tests, the buzzer, and optional command modes.

The file selects DIO flash access at 40 MHz and a 2 MB image layout.
It uses the USB serial console at 115200 baud.
These settings provide a reproducible starting point for the available board.
The portable-safe profile itself already existed in the clone.

### C08. We added an optional attitude bench mode

`main/Kconfig.projbuild` now defines `KUBIT_IMU_BENCH`.
This option is available only for classic ESP32 with the portable-safe profile.
It is off unless a configuration enables it.

`system.c` calls `imuBenchInit()` when this option is on.
The diagnostic uses the existing sensor driver and Mahony attitude estimator.
It does not start the full flight-control loop.

### C09. We added the attitude bench source and interface

`imu_bench.c` contains the diagnostic task.
`imu_bench.h` declares its initialization function.
The component `CMakeLists.txt` now includes the new source file in the build.

The task reports roll, pitch, yaw, angular rate, acceleration, and read counters.
This makes the effects of calibration and motion visible through USB serial.

### C10. We added a bench-only sample queue

The sensor interface now defines `mpu6050BenchSample_t`.
It contains processed sensor data and the raw acceleration from the same acquisition.
The sensor task writes the latest sample to a separate queue.

The bench task can wait for this queue with a timeout.
A separate counter interface returns successful, failed, and invalid reads.
These additions are conditional on bench mode.

### C11. We stopped publication after a failed I2C read

Previously, the sensor task ignored the result of the register read at this location.
The task could then process the buffer after a failed read.
The changed code checks the read result and skips that acquisition on failure.

The shared sensor task uses this check in all configurations.
Bench mode also increases its failed-read counter.
This prevents that path from publishing old buffer contents as a new successful read.
It does not complete all required flight-fault handling.

### C12. We retained the interrupt time for the matching acquisition

The sensor task now copies the interrupt timestamp before the register read.
It publishes that timestamp after successful sensor processing.
This keeps the recorded time associated with the acquisition used for that sample.

### C13. We excluded the observed zero-payload fault before processing

Bench mode checks whether all six motion channels contain zero.
Temperature bytes do not affect this check.
A payload with one nonzero motion channel remains valid for this specific test.

The code excludes the zero payload before bias estimation, correction, filters, and publication.
It also increases the invalid counter.
This prevents correction offsets from making an invalid zero payload appear plausible.
The check detects the observed fault pattern; it does not detect every possible sensor fault.

### C14. We retained native sensor axes in bench mode

The bench path uses the native MPU6050 axis order and signs.
Other board profiles retain their existing axis mappings.
This permits comparison with the standalone sensor logs.

The final airframe axis mapping remains a separate configuration task.
A correct bench axis response does not establish a correct motor-control response.

### C15. We disabled unused extension sensors in bench mode

The bench build excludes the VL53L1X distance sensor and PMW3901 optical-flow sensor.
A related parameter declaration is also conditional on the optical-flow option.
The test setup does not contain those extension sensors.
This removes unrelated initialization from the IMU test.

Magnetometer and barometer functions remain unused in the present setup.
The code did not add compass-based yaw correction.

### C16. We added a slow comparison mode

`KUBIT_IMU_BENCH_SLOW` selects 100 kHz for the sensor I2C bus.
It selects a 100 Hz sensor rate and matching 20 Hz filters.
It also gives calibration and filter settling more time.

The sensor-mode setter cannot replace these matched settings while this option is active.
The normal fast comparison remains 400 kHz with a configured 1000 Hz sensor rate.
Changing this option changes rate and filters together.

### C17. We bounded startup self-test retries

Bench mode permits three MPU6050 self-test attempts.
The other configuration retains its existing limit of 300 attempts.
This prevents a failed bench startup from remaining in a long retry sequence.

### C18. We removed LED and sound actions from bench calibration

The bench path skips the calibration sound and LED sequence.
The portable diagnostic does not initialize those board outputs.
This keeps the calibration path consistent with the selected profile.

### C19. We made bench mode report an unarmed state

`systemIsArmed()` returns false when bench mode is active.
The normal configuration retains its existing arm-state logic.
The portable-safe profile also omits motor and controller initialization.
These checks keep the diagnostic separate from flight operation.

### C20. We added limits to the attitude task

The task stops if fresh samples do not arrive within two seconds.
It also stops if calibration exceeds its limit or if an invalid payload is reported.
The task rejects a nonpositive sample interval.

It stops on a sample gap above the selected mode's limit.
The slow limit is 0.1 seconds; the fast limit is 0.02 seconds.
The task prints the stop reason and available counters.
These limits apply to this diagnostic task.

### C21. We added a separate HW-123 correction option

`KUBIT_HW123_CANDIDATE` enables the provisional correction for the original HW-123.
The option requires bench mode.
A source check rejects a candidate build outside that mode.

`sdkconfig.defaults.hw123-candidate` selects this option.
The candidate has a separate local configuration and build directory.
This permits comparison with the earlier bench and portable Wi-Fi builds.

### C22. We added per-axis correction in physical units

`hw123_bench_candidate.h` contains the correction helper and payload check.
The candidate subtracts each axis offset and divides by its scale factor.
It applies the correction to acceleration already expressed in g.

| Axis | Offset in g | Scale factor |
| --- | ---: | ---: |
| X | 0.03817 | 1.00415 |
| Y | 0.01150 | 0.99530 |
| Z | 0.05154 | 1.02034 |

These values came from the 5 November raw capture.
They belong to the measured HW-123.
The later checks did not replace them with a new fit.

### C23. We bypassed the second acceleration normalization

The candidate path does not accumulate or apply the existing startup `accScale` value.
Its per-axis correction already changes acceleration magnitude.
The other configurations retain the original scalar-normalization path.

The candidate retains startup gyro-bias estimation.
It does not insert the earlier fixed raw gyro offset into the attitude estimator.

### C24. We checked the selected sensor ranges

The candidate reads back the gyro and accelerometer configuration registers.
Initialization stops if the read fails or the range bits do not match.
The configured ranges are ±16 g and ±2000 degrees per second.

The correction values were obtained at ±2 g.
The larger-range checks show plausible static behavior in the observed position.
They do not establish calibration accuracy across the full larger range.

### C25. We added matched raw and processed telemetry

Each bench log line now includes raw acceleration and processed acceleration.
Both values come from the same acquisition.
The processed value includes correction, alignment, and filtering.

Successful-read counters include payloads later classified as invalid.
Thus, valid payloads equal successful reads minus invalid payloads.
The report preserves this distinction.

### C26. We changed the candidate interrupt pin from GPIO19 to GPIO23

You selected GPIO23 because it was easier to solder.
The candidate defaults and saved candidate configuration now select GPIO23.
The driver already uses the configured interrupt pin.

The bench source now accepts GPIO19 or GPIO23.
Startup and timeout messages report the actual selected pins.
The legacy bench defaults still select GPIO19.
A fresh configuration check confirmed that the candidate defaults select GPIO23.
The general Kconfig help still names INT19.
The candidate defaults, compiled configuration, and runtime messages establish the current INT23 selection.

GPIO23 is unused in the active portable-safe profile.
An inactive ESP-Lane V1 profile assigns it to a red LED.
Runtime samples later confirmed that the new INT23 connection worked.

### C27. We separated local build files from source files

The firmware `.gitignore` now excludes the bench and candidate build directories.
It also excludes their saved local configurations and backup configurations.
The defaults remain visible source files.
This prevents generated files from hiding the small source change set.

### C28. We added firmware guides and navigation

The firmware README now links to the Kubit setup guide.
`kubit-esp32.md` explains the selected controller and build configuration.
`kubit-imu-bench.md` explains the original attitude bench and its tests.
`kubit-hw123-integration.md` explains the candidate path, build commands, and limits.

The guides retain earlier results with their dates.
Some earlier sections describe a superseded hardware state.
The latest dated records and current source comparison determine the present state.

## 6. Standalone sensor and identification programs

### C29. We made a sensor-only MPU6050 project

`bench-tests/esp32-mpu6050/` is independent of the full ESP-Drone application.
Its CMake files build a small ESP-IDF program.
Its configuration selects classic ESP32 and the conservative flash settings.

The program polls SDA21 and SCL22 at 100 kHz.
It does not require an interrupt wire.
It does not initialize motors or Wi-Fi.
This permitted sensor checks before the attitude pipeline was available.

### C30. We added device identity and range checks

The standalone program probes addresses `0x68` and `0x69`.
It reads `WHO_AM_I` and requires the expected value `0x68` before configuration.
It then selects ±2 g acceleration and ±250 degrees per second gyro ranges.
It checks the range-register values before it starts the sample loop.

### C31. We added raw and corrected output

The program sets an internal sensor rate of 100 Hz and logs approximately five reads per second.
It prints raw acceleration, corrected acceleration, both magnitudes, and raw angular rates.
The output keeps the effect of the candidate correction visible.
Raw gyro values remain uncorrected in this standalone program.

### C32. We added explicit data decoding and invalid-data handling

`hw123_candidate.h` converts two sensor bytes into a signed 16-bit value.
It uses the same per-axis correction values as the later candidate path.
It rejects the all-six-channel-zero payload before correction.
It clears the output structure when that payload is invalid.

The main loop counts valid, invalid, and failed reads.
It stops after five consecutive transport failures.
This stop protects the test record from an endless failed-read stream.

### C33. We added an address-identification project

`bench-tests/esp32-i2c-identify/` contains a separate diagnostic.
It scans addresses `0x08` through `0x77` three times.
It reports acknowledgments, absent acknowledgments, and transport errors separately.

If `0x68` or `0x69` responds, it reads `WHO_AM_I`.
It does not write sensor-configuration values.
This program helped distinguish an absent sensor response from an incorrect motion-processing setup.

### C34. We added a clock diagnostic tool

`tools/esp32_clock_check.py` reads the UART divider and ROM calibration inputs.
It takes three samples through the installed esptool API.
It does not write flash or eFuses.

The tool records estimates rather than an independent frequency measurement.
Later results supported the existing nominal 40 MHz setting.
The cause of the earlier anomalous estimate remains unresolved.

### C35. We added a serial capture tool

`tools/capture_hw123_trial.py` saves received bytes to `serial.log`.
It saves operator markers with UTC time and device time to `markers.jsonl`.
It uses exclusive serial access and makes one reset when a capture starts.

The tool records startup as well as sample data.
It can stop on an operator command or a time limit.
It retains malformed data instead of silently repairing the original log.

### C36. We added a standalone analysis tool

`tools/analyze_hw123_trial.py` reads the standalone raw and corrected logs.
It reports malformed rows, zero payloads, clipping, fault messages, and repeated startup information.
It checks sample order and rejects overlapping requested analysis windows.

For each window, it calculates vector means, magnitude means, standard deviations, gyro statistics, and sample gaps.
It uses explicit window boundaries.
It does not declare calibration acceptance automatically.

### C37. We added an attitude-log analysis script

`docs/hardware/evidence/2026-11-07/int23-analysis/analyze.py` reads the ESP-Drone bench format.
It checks attitude rows, warnings, faults, startup messages, and read counters.
It calculates static statistics and the serviced-read rate between counter records.

Logged attitude intervals are different from individual acquisition intervals.
The script preserves that distinction in its output.
Its results do not establish complete delivery of all sensor interrupts.

## 7. Software checks

### C38. We added standalone correction tests

`bench-tests/esp32-mpu6050/tests/test_candidate.c` checks decoding and correction.
It includes zero-payload and signed-value cases.
The saved verification record reports a successful C11 check with warnings treated as errors.
It also records sanitizer checks and their host-environment limit.

The LeakSanitizer check was unavailable in the host trace environment.
The retained test uses no heap allocation.
The recorded result does not claim a physical sensor test.

### C39. We added tests for the actual processing function

`esp-drone/tests/test_hw123_pipeline.py` extracts the actual C processing function.
It compiles that function with instrumented substitutes for external functions.
It checks candidate, legacy-bench, and legacy-board paths.

The checks cover six signed faces, quantization, signed extremes, axis mapping, and gyro-bias subtraction.
They also check correction order and the scalar bypass.
A source-order check places zero-payload rejection before processing and publication.

The substitutes do not reproduce physical filters, task scheduling, or sensor behavior.
The test therefore cannot prove hardware timing or gyro-calibration convergence.

### C40. We kept separate build and link checks

The saved records include candidate, legacy bench, and portable Wi-Fi builds.
The link checks confirm the bench and sensor functions in the candidate image.
They also check that motor, controller, stabilizer, PWM initialization, and candidate scalar state are absent.

The later INT23 checks cover both slow and fast images.
A successful build is recorded separately from a successful flash and a successful hardware capture.

## 8. SG90 servo test changes

### C41. We made a temporary Mega 2560 test program

`bench-tests/sg90-mega-travel/` tests one unloaded SG90 through pin D9.
It uses USB serial at 115200 baud.
The Mega is test equipment, not the selected final fixture controller.
The program does not start servo pulses at power-up.

### C42. We added deliberate manual pulse control

The `c` command starts pulses at the 1500 µs reference.
The normal software window starts at 1000–2000 µs.
Commands permit small adjustments and bounded integer pulse requests.
The program reports requested pulse widths, not measured shaft angles.

The ramp changes pulse width in 5 µs steps at 20 ms intervals.
The program rejects a new motion command while a ramp is active.
A `wide` command permits the full manual 500–2500 µs window.
It does not start motion by itself.

### C43. We added stop and input checks

The `!` command stops pulses when received, without a newline.
The stop action detaches the servo and sets the signal pin low.
It also discards commands already queued after the stop command.

The program rejects malformed input and pulse requests outside its software window.
It stops pulses after 60 seconds without a command.
Stopping pulses does not remove servo power.
The program has no shaft, stall-current, or temperature sensor.

### C44. We canceled the extended-travel experiment

The retained records describe an earlier custom Timer3 driver and extended-range modes.
At your request, we removed that experiment from the current sketch.
The standard Arduino Servo library and manual 500–2500 µs bounds were restored.
Commands for automatic sweeps, free mode, and endpoint probes are rejected.

The earlier source is not retained as a separate version in this workspace.
Its exact removed lines cannot be recovered from Git.
The cancellation record establishes the change, but not a complete intermediate source history.

### C45. We added a protractor and test checks

`make_protractor.py` produces a full-circle scale in SVG and PNG formats.
The pointer and scale permit an independent visual angle check.
The test instructions separate pulse width from measured shaft angle.

The host test uses a substitute Servo interface.
It checks startup, reattachment, ramps, input limits, stop behavior, and idle timeout.
The saved Mega build used 9036 bytes of flash and 417 bytes of RAM.
The retained record does not establish an upload of the restored sketch.

You reported about 0°, 90°, and 180° at 500, 1500, and 2500 µs.
Additional pulse extension produced little extra motion.
We accepted 180° as the design basis for those SG90 units.

## 9. IMU support-fixture changes

### C46. We made the first geometric fixture model

`tools/imu_fixture_review.py` calculates a two-axis concept and draws review sheets.
The concept uses a horizontal pitch axis, a roll axis, and a tray for the complete IMU board.
The board has a 45° in-plane mounting angle.

The model checks six gravity directions and selected motion paths.
It uses simplified rigid envelopes for clearance calculations.
It does not represent final manufactured parts or flexible wires.

### C47. We calculated the required actuator travel

For the first concept, pitch needs 90° of travel and roll needs 270°.
The original two direct-drive 180° SG90 arrangement cannot perform that specific pose table.
A wider-travel roll actuator was therefore retained as the preferred reference.
The design includes endpoint reserve.

### C48. We clarified the payload

The test article is the complete breakout board with its components.
It is not a bare MPU6050 package.
This clarification changed the board, connector, mass, tray, and clearance assumptions.
The dimensions remain provisional until actual hardware measurements are available.

### C49. We added the first review outputs

Review A contains two concept sheets, rendered previews, a pose table, parameters, and numerical results.
It also contains a two-page PDF in `output/pdf/`.
The model checked 903 sampled states on defined paths.
The sampled minimum rigid clearance was 6.0 mm in that model.

These numbers exclude unmeasured wires, straps, actual hardware details, and assembly errors.
They do not prove physical clearance or fabrication readiness.

### C50. We added alternatives after the SG90 travel result

`sg90-180-decision.md` records the actuator decision.
Its JSON file records the calculated six-face results for a three-SG90 alternative.
Two serial roll stages share the required roll travel.

The record also considers a 2:1 transmission and a wider-travel positional servo.
The existing drawings do not validate the three-servo structure or a transmission.
No ordinary vertical yaw stage was accepted as a solution to the missing gravity directions.

### C51. We made Review B with a larger envelope

`tools/imu_fixture_review_b.py` produces the revised review.
The base width changed from 70 to 80 mm.
The pitch height changed from 70 to 75 mm.
The tray changed from 30 × 30 to 36 × 36 mm.

The provisional board envelope changed from 20 × 16 to 24 × 20 mm.
The component-height allowance changed from 2 to 10 mm.
The roll-axis offset and horn position also increased.
These changes allow more space for the complete board, connectors, and access.
The following table includes every changed numeric parameter in the two saved parameter files.

| Parameter | Review A | Review B |
| --- | ---: | ---: |
| `base_width` | 70 | 80 |
| `pitch_height_above_base` | 70 | 75 |
| `roll_axis_y` | 15 | 20 |
| `roll_horn_x` | 32 | 36 |
| `tray_start_x` | 35 | 39 |
| `tray_length` | 30 | 36 |
| `tray_width` | 30 | 36 |
| `board_length` | 20 | 24 |
| `board_width` | 16 | 20 |
| `board_component_height` | 2 | 10 |


### C52. We checked a two-SG90 alternative with oblique axes

Review B adds an exact arrangement with axes 45° apart.
Its different board mounting can reach all six faces with two 180° servos.
This corrects any broader implication that three servos are always necessary.
The earlier travel limitation remains correct for the original arrangement.

The oblique arrangement uses the full 180° spans and has no endpoint reserve.
Its exact orientation calculation does not establish physical clearance or loaded precision.
It remains an alternative concept.

### C53. We retained the exploratory calculation with its limit

`exploratory-search.py` and its result file retain a bounded numerical search.
Failure of that search to find another exact solution is not an impossibility proof.
The analytic oblique-axis arrangement is the positive reachability result.
The report preserves this distinction.

### C54. We added assembly and acceptance details

Review B includes five review sheets, previews, a parameter file, and alternative pose tables.
It adds access, cable-loop, support, torque, and accuracy considerations.
It defines targets of 2° absolute alignment and 1° repeatability.
Those values are targets, not measured performance.

Detailed cardboard patterns, final CAD, STEP files, and STL files remain deferred.
The retained records require concept review and physical cardboard checks first.
No physical fixture test is recorded.

## 10. Workspace, documents, and drawings

### C55. We separated active documents from historical files

On 2 November, we moved 22 existing files into topic directories.
The organization manifest contains every original path and destination.
The file index repeats the destinations.
The saved workspace patch shows the later link and status changes in the preserved original documents.
Original file names were retained.

Planning documents moved to `docs/planning/`.
Hardware documents moved to `docs/hardware/`.
Application, procurement, and public-page documents received separate directories.
Old drafts, exports, and environment records moved to `archive/`.
The pinout image moved to `references/hardware/`.

The source repositories, installed Python environment, and S3 snapshot stayed in place.
The organization checks confirmed their contents did not change during the move.
Copies of the original documents and renderer were retained before edits.

### C56. We added a workspace guide

The root `README.md` describes the directories and current work.
It links the active documents, archived files, tests, and build guides.
Later edits updated its current-test summary.
The audit adds a link to this change history.

### C57. We changed the PDF renderer for the new layout

`tools/render_project.py` now uses an explicit document map.
It accepts document names and an output directory.
The default selection contains the eight active documents.
Historical drafts and the block diagram require an explicit selection.

The renderer adjusts local links for the output location.
Its footer identifies the source document or historical draft.
It supports the retained table formats and a general equal-width fallback.
It can run from a directory outside the workspace.

### C58. We protected archived exports

The renderer rejects output paths inside the historical archives.
It also checks output paths that resolve through symbolic links.
It checks source names before it writes output.
These changes reduce the risk of replacing preserved historical files.

The mobile BOM is generated from the main BOM when selected.
The diagram function writes its PDF and PNG to the selected output directory.
The saved organization verification includes rendering and link checks.

### C59. We retained the October exports as historical files

`archive/exports/2026-10-31/` contains nine PDFs and one PNG.
They include plans, BOMs, the handoff, the application, the procurement request, and the block diagram.
The added archive README identifies their historical status.
Their age does not establish that they describe the current hardware.

### C60. We prepared project and application documents

`BUILD_PLAN_FORM.md` records the selected build scope, team work, milestones, and costs.
`FORGE_BOM_REQUEST.md` contains the request for supplier prices and stock information.
`COWRYWISE_APPLICATION.md` contains draft application answers.
`PUBLIC_PAGE.md` describes the kit and the proposed learning path.

The public wording broadened the audience to makers, enthusiasts, and student clubs.
The plans selected existing ESP-Drone applications and a guided microdrone kit.
The retained files do not prove that every draft was submitted or published.

### C61. We changed the selected hardware plan

The current plan uses a classic ESP32, an MPU6050 module, and four brushed 8520 motors.
It uses four AO3400 driver channels and matching 45 mm propellers.
The available HW-123 remained the bench sensor; GY-521 modules remain separately identified in the procurement plan.

The selected battery is a BT2.0 1S 550 mAh pack operated with a 4.20 V charge limit.
The plan includes a protection board, a boost module for the controller supply, and a compatible charger arrangement.
Those choices remain subject to actual component and power checks.
Selection does not establish purchase, delivery, or acceptance.

### C62. We removed separate carrier-board purchases from the plan

The revised BOM removed separate carrier/protoboard and SOT-23 adapter-board purchases.
It retained assembled controller, sensor, boost, and protection modules.
The physical AO3400 assembly method remains a task that needs inspection and thermal checks.
The documents do not establish a completed motor board.

### C63. We specified supporting components

The plan retains gate resistors, gate pull-downs, and flyback diodes for the four driver channels.
It adds proposed brush-noise capacitors and motor-supply bulk capacitance.
Extra sensor pull-ups, bypass parts, and external LEDs are conditional.

The retained component values are listed below.
They are design selections, not measurements of the assembled circuit.

| Component | Recorded selection |
| --- | --- |
| Gate resistor | 150 Ω for each motor channel. |
| Gate pull-down | 10 kΩ for each motor channel. |
| Flyback diode | SS34 is a candidate; the delivered part still needs confirmation. |
| Brush-noise capacitor | 100 nF ceramic, at least 25 V, as the recorded starting value. |
| Bulk capacitor | 330 µF, at least 10 V, as the recorded starting value. |
| Optional I2C pull-up | 4.7 kΩ to 3.3 V if measurements show a need. |
| Battery divider | Two 100 kΩ, 1% resistors and a 100 nF capacitor. |
| Controller boost supply | MT3608, subject to actual input and load tests. |
| Charger | AOKoda CX405, with the correct adapter and selected 4.20 V mode. |
| Battery protection | The selected 6MOS board; its advertised current ratings remain unverified. |

The battery-monitor plan uses a resistor divider and a capacitor at an ADC1 input.
Its voltage scale and thresholds require measurements.
These document changes do not activate battery telemetry in the current bench image.

### C64. We recorded cost and sourcing limits

The BOM and its mobile version contain known prices and incomplete totals.
The procurement request asks for exact parts, stock, and delivery dates.
The component review separates supplier claims from measured values.

The recorded partial prototype budget is ₦51,626.31.
The recorded partial per-kit total is ₦25,973.92.
Both totals exclude unresolved costs; they are not complete quotes.
The records flag inconsistent motor descriptions and unknown peak-current conditions.
They retain unknown prices instead of assigning invented values.
A purchase quantity in the plan is not a receipt record.

### C65. We made the tracker and evidence index

`PROJECT_TRACKER.md` assigns stable IDs to completed and remaining work.
It records owners, dependencies, evidence, next actions, and limits.
It separates a build, a reported hardware action, and an accepted test.

`PROJECT_EVIDENCE.md` links the raw captures and result records.
It also identifies the source chats for earlier project decisions.
`PROJECT_HANDOFF.md` records the state required to resume work.
Later updates retained failed tests and changed support assumptions.

## 11. Sensor records and changes in test conclusions

Each row below identifies a change to the retained test record.
The [evidence index](PROJECT_EVIDENCE.md) contains the original links and limits.

| Evidence | Addition or change to the record |
| --- | --- |
| E01 | Added controller identification, clock investigation, standalone startup, sensor identity, and axis-response results. |
| E02 | Added the attitude-bench procedure, startup checks, hardware calibration, and early fast-mode faults. |
| E03 | Preserved the slow static capture: 31585 successful reads and zero reported failed reads. |
| E04 | Preserved motion and return captures that showed orientation-dependent magnitude differences. |
| E05 | Preserved 167 logged zero-payload rows. The user identified the resets in that earlier capture as deliberate. |
| E06 | Preserved 1236 readable connection-test rows without reported read failures. Exact fault cause remained unknown. |
| E07 | Preserved the replacement six-face raw capture. It contained 788 readable rows and two excluded corrupt rows. |
| E08 | Added the standalone correction source, host-check result, build result, and independent-test procedure. |
| E09 | Added the workspace-move manifest, original files, and organization checks. |
| E10 | Added classic ESP32 build records and the preserved ESP32-S3 build reference. |
| E11 | Added the hardware review, BOM basis, and build-plan evidence. |
| E12 | Recorded two correction trials. The first stopped after five consecutive read failures. The second had 3165 readable rows. |
| E13 | Added the optional ESP-Drone candidate, three build results, host checks, and link checks. |
| E14 | Recorded the GY-87 startup failure. Neither MPU address responded. |
| E15 | Recorded three GY-87 address scans with no responding device. Added the separate scanner build and flash records. |
| E16 | Recorded the return to the original HW-123. Three scans confirmed address and identity `0x68`. |
| E17 | Saved the new flat up/down captures and repeated down captures after soldering. |
| E18 | Saved the reported header-up pose, measured as −X. Later changed its support status to hand support. |
| E19 | Saved the header-down restart window, measured as +X. Retained the earlier transition data. |
| E20 | Saved the first remaining side, measured as +Y, with hand support. |
| E21 | Saved the opposite side, measured as −Y. Its correction did not improve mean error in that window. |
| E22 | Saved a continuous flat baseline and return. It contained 1001 readable samples without reported sensor faults. |
| E23 | Saved INT23 slow/fast build checks, source hashes, configuration checks, and the soldering confirmation. |
| E24 | Saved the six-minute slow attitude run. The last periodic counter reported 35092 successful reads and zero failed/invalid reads. |
| E25 | Saved the six-minute fast run. The last periodic counter reported 347643 successful reads and zero failed/invalid reads. |
| E26 | Saved the restored slow-image startup check and the report for the static attitude tests. |
| E27 | Saved the later tilt-test startup failure. I2C timed out before calibration or attitude samples. |
| E28 | Saved the retry after inspection. Serial bytes were unreadable; startup and sensor state could not be confirmed. |

### C66. We replaced the first calibration estimate with a later candidate

The 2 November analysis used inferred faces in an unlabeled capture.
It produced preliminary acceleration offsets and raw gyro-bias estimates.
Those first acceleration values were not applied as the later candidate.

The 5 November analysis used the replacement six-face capture.
Its offsets and scale factors became the values in C22.
The report retained movement, alignment, and rounding limits.
A fit to the source capture was not treated as an independent check.

### C67. We changed the acceptance state after support clarification

At first, several poses appeared to support a stationary check.
You later explained that you held or steadied some poses.
The records changed those windows to hand support and left stationary acceptance incomplete.
The numeric results and raw logs stayed available.

For the 7 November repeat, you confirmed that the flat poses were hands-free.
You confirmed that the later edge poses used hand support.
E18's labels and metadata were corrected, and its manifest was regenerated.
The raw serial and marker files were checked for unchanged bytes.

### C68. We investigated the GY-87, then returned to the HW-123

You corrected the temporary module name from GY-97 to GY-87.
The GY-87 had no responding I2C device in three scans.
You reported 3.22 V at its supply and idle bus lines.

End-to-end connection measurements matched the probe baseline.
SDA-to-SCL resistance was about 4.52 kΩ on the selected meter range.
The other requested cross-pin measurements were overrange.
These measurements did not identify a specific failed component or joint.

You removed that module and restored the original HW-123.
You soldered it to the ESP32 and fixed it with tape.
The next identification scans passed.
The records do not prove the cause of the GY-87 failure or motor-vibration tolerance.

### C69. We retained negative and incomplete results

The 7 November −Y window had substantial movement variation.
Its corrected mean was farther from 1 g than its raw mean.
The report retains that result and does not claim improvement for every pose.

One earlier recorder ended without a closing marker.
Its cause remains unknown.
The next recording used a separate directory and an explicit reset.
Those separate captures were not called a continuous return test.

Malformed and truncated serial rows remain in the raw files.
The analysis excludes them explicitly and reports the resulting gaps.
An excluded serial row is not automatically classified as an I2C fault.

### C70. We completed an independent flat return record

E22 used one continuous capture with an initial flat baseline.
You tilted the assembly and returned it to the same position without a reset.
Both measurement windows were hands-free.

The corrected means were 1.002385 g and 1.002205 g.
Their difference was about 0.000180 g.
The mean-vector direction differed by about 0.073542°.
This supports close return agreement in that run.

### C71. We tested the GPIO23 candidate at both rates

Both images confirmed INT23, range-register values, and gyro calibration.
Both completed six-minute static captures without reported failed or invalid reads.
The selected slow window processed about 100.012 reads per second.
The selected fast window processed about 989.581 reads per second.

The fast result is below the configured 1000 Hz rate.
The records do not claim that every sensor sample or interrupt was serviced.
The two modes also use different filters.
Their different standard deviations do not isolate a sampling-rate effect.

After the comparison, the tested slow image was restored.
A short capture confirmed calibration and attitude samples again.
The original polling program remains preserved as source and a local image.

### C72. We stopped the later motion test on startup failure

The next requested tilt test failed during the initial I2C connection check.
The firmware did not start calibration or the attitude task.
Stabilization remained disabled.
No firmware change or flash preceded that attempt.

We saved E27 and requested an unpowered contact check and a USB power cycle.
The earlier successful captures remain valid observations of their own runs.
They do not remove the later startup fault.
The cause of that fault remains a separate investigation.

## 12. Existing functions that this work did not add

### C73. Battery-voltage measurement and telemetry already existed

The clone contains `pm_esplane.c`, its ADC path, and the `pm.vbat` log variable.
The desktop client already requests battery voltage and displays it.
Its log tools can save measurements to CSV.
We inspected those functions; we did not add them during this session.

The current portable-safe bench skips battery-monitor initialization.
It also selects no radio transport.
The classic ESP32 ADC implementation presently reads ADC1 channel 7, GPIO35.
A calibrated divider and enabled measurement path are still required for the actual battery.

### C74. Flight-control and platform functions came from the base repository

The firmware base already contained the estimator, controller, mixer, communication protocol, and platform support.
This work reused selected functions for diagnostics.
The source comparison does not show a new motor controller, phone application, or flight algorithm.

Upstream commit dates and upstream hardware tests do not establish Kubit hardware results.
The report uses the local logs for those results.

### C75. We retained local development environments and build settings

The workspace has a Python virtual environment for the desktop client and document tools.
The 2 November organization checks preserved that environment in place.
The repository audit does not copy or compare every installed package file.

The records identify ESP-IDF 5.5 for firmware builds.
The servo record identifies Arduino CLI 1.5.1, AVR core 1.8.7, and Servo library 1.3.0.
The source repositories do not contain complete before-and-after snapshots of those host installations.
Their exact system-file changes are outside this source audit.

Local `sdkconfig` files and their backups retain build selections.
Generated firmware images retain the principal compiled results when available.
The file index identifies these files separately from source defaults.
Temporary fast-build files outside the workspace have archived configuration and image-hash records.

### C76. We made one startup retry after your contact check

During this audit, you confirmed inspection and USB reconnection.
The single retry used the same image, with one initial reset and no flash.
It received 145524 bytes in two minutes.
The bytes contained no newline and no readable startup or sample record.

We saved the bytes and the capture markers as E28.
The recorder closed at its time limit.
No startup result, fault counter, calibration result, or attitude result could be established.
The task did not continue with motion instructions.

## 13. Evidence-file changes

The file index identifies every evidence file in this audit.
The following descriptions explain their repeated functions.

| File type | Reason for the addition |
| --- | --- |
| `serial.log` and preserved capture text | Retain the received sensor or startup data. |
| `markers.jsonl` | Record the reset, operator confirmations, pose boundaries, and capture closure. |
| `windows.json` | State the selected analysis windows and their basis. |
| `analysis.json`, comparison JSON, and progress JSON | Store calculated results and explicit exclusions. |
| `baseline-snapshot.json` | Store an intermediate analysis of the live-log prefix. Its source hash can differ from the final log. |
| `NOTES.md` | State the setup, result, support condition, interruptions, and limits. |
| `manifest.json` | Record file sizes and SHA-256 checksums for the stated evidence set. |
| `verification.json` | Record software checks, configurations, image hashes, and the scope of a build or model check. |
| `build.log` and named build logs | Preserve compiler output and build status. |
| `flash.log` and named flash logs | Preserve the flash command result and image-hash checks. |
| Saved `sdkconfig` files | Preserve the actual settings used for a stated result. |
| CSV pose tables | Preserve the calculated fixture angles and expected directions. |
| SVG, PNG, and PDF review files | Preserve model drawings and review pages. They do not establish a built fixture. |

The 5 November import manifest records the origins of copied chat captures.
The organization manifest records the earlier file moves and repository states.
A checksum proves equality of bytes with its stated reference.
It does not prove that a physical measurement or design assumption is correct.

## 14. Current state and remaining work

The last flashed image is the slow INT23 candidate.
The unreadable retry did not confirm its present runtime state.
Motors, controller outputs, and radio remain disabled in that image.
The most recent completed static checks were successful.
The later motion-test startup failed before attitude samples.

The single retry after your confirmed contact check is complete as E28.
It produced unreadable serial bytes, and the current startup state remains unknown.
All recorder sessions are closed.
No new angle-accuracy or motor-vibration result follows from that retry.

The following work remains open:

1. Resolve the current startup and connection fault.
2. Complete controlled attitude tilts and a return in one continuous run.
3. Repeat stationary edge checks with a suitable support.
4. Check larger-range calibration and reliability under handling.
5. Build and measure the motor-driver and power circuits.
6. Enable and calibrate battery-voltage measurement for the actual assembly.
7. Check app communication, motor order, control directions, and fault response.
8. Complete vibration, loaded propulsion, and controlled-flight checks.
9. Validate the support fixture before final CAD or fabrication files.
10. Complete the remaining sourcing, lessons, and user-validation work in the tracker.

This audit does not change firmware source or operate hardware beyond the separately authorized startup retry.
It adds this report, its file index, source-difference records, and audit checks.
