# Kubit evidence index

Reviewed 5 November 2026 (Africa/Lagos); E32–E34 and C11–C12 added 13 November; E35–E36 added 13 November and E37–E43 added 14–16 November and E44 added 21 November; table format and this header corrected 18 November. E37–E43 hold user-reported or user-pasted text only; no capture file is saved for them. This index records the basis for the
[master tracker](PROJECT_TRACKER.md). Chat titles below are retrieval identifiers;
chat reports are not claims that every attachment or external action was verified.

## Engineering records

| Evidence | Record | What it establishes |
| --- | --- | --- |
| E01 | [Bring-up history](../hardware/ESP32_MPU6050_BRINGUP.md) | 2 November chip/flash identification, clock checks, initial boot and raw sensor response |
| E02 | [Attitude bench](../../esp-drone/docs/kubit-imu-bench.md) | Isolated firmware implementation, historical builds/host checks, hardware calibration/fusion and fast-mode NACK findings |
| E03 | [Slow static capture](../hardware/evidence/2026-11-05/2026-11-04-slow-static.txt) | 4 November: 31,585 successful reads, zero reported failures; 306.5 seconds after calibration; one garbled line |
| E04 | [Tilt/return capture](../hardware/evidence/2026-11-05/2026-11-04-tilt-return.txt) and [roll poses](../hardware/evidence/2026-11-05/2026-11-04-roll-poses.txt) | 4 November: motion response, zero reported transaction failures, orientation-dependent magnitude discrepancy |
| E05 | [Earlier zero-fault capture](../hardware/evidence/2026-11-05/2026-11-04-zero-fault.txt) | 4 November: 167 all-six-channel-zero logged rows; user explained resets as deliberate; movement associated with failure |
| E06 | [Connection capture](../hardware/evidence/2026-11-05/2026-11-05-connection.txt) | 5 November: 1,236 parseable rows over 247.01 seconds; no all-zero rows, reported read failures or subsequent boots; user identified late motion as jumper tugging |
| E07 | [Six-position capture](../hardware/evidence/2026-11-05/2026-11-05-six-poses.txt) and [analysis](../hardware/HW123_CALIBRATION_2026-11-05.md) | 5 November: 788 parseable rows, all six faces; two corrupted lines excluded; provisional candidate, no independent validation |
| E08 | [Trial instructions and build verification](../hardware/HW123_CORRECTION_TRIAL.md) | 5 November: standalone correction implementation, host regression checks and ESP-IDF build; no new flash/hardware test |
| E09 | [Workspace migration](../../archive/organization-2026-11-02/README.md) | Organization, preserved originals and verification records |
| E10 | [Classic ESP32 setup](../../esp-drone/docs/kubit-esp32.md) and [S3 archive](../../firmware-archives/esp32s3-diagnostic-2026-10-31/README.md) | 31 October build configuration and preserved earlier target |
| E11 | [BOM](../hardware/BOM_WORKSHEET.md), [component review](../hardware/COMPONENT_REVIEW.md), [build plan](BUILD_PLAN_FORM.md) | Selected design and recorded prices; not paid orders or hardware acceptance |
| E12 | [Independent correction-trial report](../hardware/HW123_VALIDATION_2026-11-05.md) and [manifest](../hardware/evidence/2026-11-05/correction-trial-manifest.json) | Candidate flashed; attempt 01 stopped after five read failures; attempt 02 has 3165 parseable rows, four malformed rows and zero reported sensor failures; six-face means improved, but T08 inconclusive because +Z/−X were hand steadied |
| E13 | [Provisional ESP-Drone integration](../../esp-drone/docs/kubit-hw123-integration.md) and [software verification](../hardware/evidence/2026-11-05/t09-software/verification.json) | User authorized software progression with existing readings; candidate/legacy-bench/portable builds and focused host checks passed; no hardware flash, +/-16 g acceptance or flight-rate result |
| E14 | [GY-87 assembly startup](../hardware/evidence/2026-11-07/gy87-assembly-01/NOTES.md) and [manifest](../hardware/evidence/2026-11-07/gy87-assembly-01/manifest.json) | 7 Nov: USB detection restored after reconnection; existing diagnostic boots, no ACK at 0x68/0x69; no identity or motion samples, no flash |
| E15 | [GY-87 address scan](../hardware/evidence/2026-11-07/gy87-identify-01/NOTES.md), [manifest](../hardware/evidence/2026-11-07/gy87-identify-01/manifest.json) and [build record](../hardware/evidence/2026-11-07/i2c-identify-build/verification.json) | 7 Nov: separate scanner built/flashed; three passes each 0 ACK / 112 no-ACK / 0 transport errors; no sensor identity or motion data; 3.22 V idle measurements user-reported; continuity checks next |
| E16 | [Soldered original HW-123 identification](../hardware/evidence/2026-11-07/hw123-soldered-identify-01/NOTES.md) and [manifest](../hardware/evidence/2026-11-07/hw123-soldered-identify-01/manifest.json) | 7 Nov: GY-87 removed; original HW-123 reinstalled soldered/glued. All three scans ACK 0x68 and WHO_AM_I=0x68; zero transport errors; motion verification pending |
| E17 | [Soldered HW-123 up/down trial](../hardware/evidence/2026-11-07/hw123-soldered-motion-01/NOTES.md) and [additional face-down repeat](../hardware/evidence/2026-11-07/hw123-soldered-motion-02/NOTES.md) | 7 Nov: supported up/down windows saved; latest down mean 1.002384 g, SD 0.001956 g, no reported sensor faults. Original recorder ended without end marker; separate repeat reset and closed normally. Four edges/continuous return pending |
| E18 | [Soldered HW-123 reported header-up capture](../hardware/evidence/2026-11-07/hw123-soldered-header-up-01/NOTES.md) | 7 Nov: measured −X; 149 selected samples, corrected mean 1.003217 g, SD 0.001937 g; no reported sensor faults. User confirmed hand support: orientation/connection evidence only, not stationary validation. Earlier flat up/down captures confirmed hands-free. Separate reset; recorder closed normally |
| E19 | [HW-123 header-down restarted window](../hardware/evidence/2026-11-07/hw123-soldered-header-down-01/NOTES.md) | 7 Nov: hand-supported +X, 149 selected readings, corrected mean 0.998745 g, SD 0.001685 g; no reported sensor faults, one malformed sample excluded. Initial -X/transition window superseded at user request. No stationary acceptance |
| E20 | [HW-123 first remaining side (+Y)](../hardware/evidence/2026-11-07/hw123-soldered-side-01/NOTES.md) | 7 Nov: hand-supported +Y, 149 selected readings, corrected mean 1.004012 g, SD 0.001535 g; no reported sensor faults. Two malformed rows outside window excluded. Recorder stopped; opposite side next |
| E21 | [HW-123 opposite side (−Y)](../hardware/evidence/2026-11-07/hw123-soldered-side-02/NOTES.md) and [six-direction partial report](../hardware/HW123_VALIDATION_2026-11-07.md) | 7 Nov: hand-supported −Y, 149 readings, corrected mean 1.007071 g, SD 0.019000 g; no reported sensor faults. Correction did not improve mean error in this window. All six directions observed; stationary edge validation and continuous flat return pending |
| E22 | [HW-123 continuous hands-free flat return](../hardware/evidence/2026-11-07/hw123-soldered-return-01/NOTES.md) and [comparison](../hardware/evidence/2026-11-07/hw123-soldered-return-01/return-comparison.json) | 7 Nov: 1001 parseable samples, no reported sensor faults or malformed samples, no application restart between baseline/return. Corrected means 1.002385→1.002205 g; direction difference 0.073542°. Close flat return agreement; stationary edge/flight acceptance still open |
| E23 | [INT23 candidate build](../hardware/evidence/2026-11-07/int23-candidate-build/verification.json) and [fast build](../hardware/evidence/2026-11-07/int23-fast-build/verification.json) | GPIO23 selected; slow/fast builds passed, fresh-defaults check selects 23, motor/controller/PWM symbols absent; user confirmed soldering |
| E24 | [INT23 slow static capture](../hardware/evidence/2026-11-07/int23-attitude-slow-01/NOTES.md) | Six minutes; INT23/range/calibration confirmed, final counters 35092/0/0; selected five-minute processed norm 1.002696 g; two malformed serial rows excluded; no dynamic/flight acceptance |
| E25 | [INT23 fast static capture](../hardware/evidence/2026-11-07/int23-attitude-fast-01/NOTES.md) | Six minutes; final counters 347643/0/0; selected five-minute norm 1.002950 g, about 989.6 serviced reads/s; no lossless 1 kHz claim; final partial row excluded |
| E26 | [Restored slow image check](../hardware/evidence/2026-11-07/int23-slow-restored-01/NOTES.md) and [session report](../hardware/HW123_INT23_ATTITUDE_2026-11-07.md) | Slow INT23 image restored and startup/calibration/stream confirmed; final periodic 5032/0/0; all recorders closed, motors/radio disabled; user-assisted tilt/return next |
| E27 | [INT23 tilt/return attempt 01](../hardware/evidence/2026-11-07/int23-attitude-tilt-return-01/NOTES.md) | Later 7 Nov startup: I2C hardware timeout, MPU6050 connection failed; attitude task stayed disabled, no calibration/motion stream. No flash; raw failure preserved. Inspection/power-cycle confirmation requested before retry |
| E28 | [Startup retry after inspection](../hardware/evidence/2026-11-07/int23-attitude-tilt-return-02/NOTES.md) | User confirmed inspecting/reconnecting. Two-minute retry received 145524 bytes with no newlines or readable startup/sample messages. No flash; startup/sensor state unknown, counters unavailable; recorder closed |

| E29 | [Startup recovery and ROM clock check](../hardware/evidence/2026-11-07/int23-startup-recovery-01/NOTES.md) and [passive read](../hardware/evidence/2026-11-07/int23-startup-recovery-passive-01/NOTES.md) | Normal-reset capture remained unreadable. One read-only ROM diagnostic supported nominal 40 MHz; subsequent deasserted-signal read recovered startup and attitude output. No flash. Fresh boot observed despite no explicit reset; prior failure cause unresolved |
| E30 | [Controlled tilt/return report](../hardware/HW123_ATTITUDE_TILT_RETURN_2026-11-07.md) and [raw evidence](../hardware/evidence/2026-11-07/int23-attitude-tilt-return-03/NOTES.md) | Completed both pitch/roll directions and three hands-free flat windows in one capture. 3751 parsed rows, four damaged/partial rows excluded; final counters 79681/0/0. Initial/final mean gravity direction differs 0.461°. Recorder closed, no flash. Startup root cause, stationary edges and motor vibration unresolved |

| E31 | [Startup repeatability report](../hardware/HW123_STARTUP_REPEATABILITY_2026-11-07.md), [protocol](../hardware/evidence/2026-11-07/int23-startup-repeatability/PROTOCOL.md) and [status](../hardware/evidence/2026-11-07/int23-startup-repeatability/STATUS.md) | All three planned USB power cycles met observed-start criteria; calibration at 18.320 s each, over 41 s attitude each, final periodic counter sum 15096/0/0. 595 parsed rows, two partial closing rows excluded. All recorders closed, unchanged firmware. Port-open transients unmeasured; previous failure cause unresolved |

| E32 | [One-motor test instructions](../../bench-tests/esp32-one-motor/README.md), [firmware](../../bench-tests/esp32-one-motor/main/main.c) and [wiring diagram](../hardware/ONE_MOTOR_TEST_WIRING.html) | 10–11 Nov: GPIO25 AO3400 channel, propeller off. First AO3400 read 30.9 Ω gate–source and let the motor spin during reset; replaced. Replacement held motor off during reset; user reports 200 ms and 2 s runs worked. No current, current-limit or temperature record |
| E33 | [Milestone 1 demo](../../bench-tests/esp32-milestone-demo/README.md), [firmware](../../bench-tests/esp32-milestone-demo/main/main.c) and [submission draft](../../bench-tests/esp32-milestone-demo/SUBMISSION_DRAFT.md) | 11 Nov: sensor stream + capped PWM build passed. User reports PWM demo worked and Milestone 1 was submitted in the late window (13 Nov answer). User (23 Nov): the one-motor demo ran with a propeller on and with no fuse or gate resistor; X post link and screenshot in E47. Post/video links not recorded; draft still has placeholders |
| E34 | **Superseded 13 Nov by E35.** [Frame CAD README](../../cad/codex-prototype-superseded/README.md) and [verification report](../../cad/codex-prototype-superseded/reports/verification.md) (folder renamed from `cad/micro-quadcopter/`) | 12 Nov: parametric OpenSCAD frame, five STLs, mesh/clearance/mass-tool checks passed. Model-derived dimensions; unprinted, no physical fit, strength or propulsion validation |
| E35 | [Kubit frame README](../../cad/kubit-frame/README.md) and [check report](../../cad/kubit-frame/reports/checks.md) | 13 Nov: clean-start parametric OpenSCAD frame, coupon and foot; all digital mesh/clearance/battery/driver/USB/wall checks pass; model mass and provisional AUW/CG. Provisional component dimensions; unprinted, no physical fit, mass, balance or thrust result |
| E36 | [Motor bench profile notes](../../esp-drone/docs/kubit-motor-bench.md), [profile defaults](../../esp-drone/sdkconfig.defaults.kubit-motor-bench) and [build log](../../output/kubit-motor-bench-build.log) | 13 Nov: ESP-Drone ESPLANE_V1 build with M1–M4 GPIO19/4/13/32 and `KUBIT_MOTOR_BENCH` limits passed; 17 % app partition free. Regression builds of `build/` and `build-hw123-candidate/` and `tests/test_hw123_pipeline.py` passed. Software only: not flashed; no link, stop-path or motor test |
| E37 | [First flash and boot of the motor bench image](../hardware/evidence/2026-11-14-motor-bench-first-boot/NOTES.md) | 14 Nov 2026. User-pasted terminal transcript (not a saved capture); USB-forward pins 13/32/19/4; motors not run |
| E38 | [Four-motor bench: burnt M3 driver, reversed diode](../hardware/evidence/2026-11-14-four-motor-bench-failure/NOTES.md) | 14 Nov 2026. User-reported incident, no capture; bare cell, no fuse |
| E39 | [Four-motor bench: all channels responding after repairs](../hardware/evidence/2026-11-15-four-motor-bench-recovery/NOTES.md) | 15 Nov 2026. User-reported only; no capture; directions, fuse and ESP-Drone path not reported |
| E40 | [ESP-Drone motor bench: first motor runs](../hardware/evidence/2026-11-16-esp-drone-motors-first-run/NOTES.md) | 16 Nov 2026. User-pasted log and chat report; props off; stops and link timeout not yet tested on this image |
| E41 | [ESP-Drone setpoint watchdog (link-timeout) test](../hardware/evidence/2026-11-16-link-timeout-test/NOTES.md) | 16 Nov 2026. User-pasted output; outputs reached 0 at about 2.06 s; props off; cause of earlier log gaps unproven; unexplained reset-like monitor lines |
| E42 | [ESP-Drone 5 s run-cap test](../hardware/evidence/2026-11-16-run-cap-test/NOTES.md) | 16 Nov 2026. User-pasted monitor and script output plus stopwatch; M1 only, props off |
| E43 | [ESP-Drone spin directions](../hardware/evidence/2026-11-16-esp-drone-spin-directions/NOTES.md) | 16 Nov 2026. User report only; four motors, props off, 8000 for 2 s each |
| E44 | [Phone-app link test on motor bench image](../hardware/evidence/2026-11-21-phone-app-link/NOTES.md) | 21 Nov 2026. User report only; motor supply and props off; Android S22+ per later user message; app version not recorded |
| E45 | [Phone control of four motors, phone-bench image](../hardware/evidence/2026-11-22-phone-motor-control/NOTES.md) | 22 Nov 2026. User report only ("controlled from the phone"); propeller state not stated; no capture; firmware uncommitted |
| E46 | [Gate status: user statements and decisions](../hardware/evidence/2026-11-23-gate-status-user-decisions/NOTES.md) | 23 Nov 2026. User report/decision only; diode orientation and reset off-state reported done (inferred from operation, not inspected); fuse and gate-resistor checks discarded by the user |
| E47 | [Milestone 2 submission](../hardware/evidence/2026-11-23-milestone-2-submission/NOTES.md) | 23 Nov 2026. User reports submitted 22 Nov; M2 and M1 X post links and screenshots added; no forge receipt recorded; M2 thread timestamps about 00:03 on 23 Nov; user states both M1 and M2 submissions were late |

## Related records not assigned an E-number

- [IMU fixture concept reviews](../hardware/imu-fixture-review/) (6 Nov): concept sheets for a two-axis IMU calibration fixture; design review only, nothing built. [SG90 travel tester](../../bench-tests/sg90-mega-travel/README.md) (Arduino Mega, [validation](../../bench-tests/sg90-mega-travel/VALIDATION.md)): a servo-travel check for that fixture, not drone hardware.
- [18 Nov repository audit](REPOSITORY_AUDIT_2026-11-18.md) and the [Git history recovery record](../../GIT_HISTORY_RECOVERY.md) (17 Nov): documentation and version-control records, not hardware results.

The six text captures above were copied byte-for-byte from local chat attachments.
[Provenance manifest](../hardware/evidence/2026-11-05/manifest.json) records their
original paths and SHA-256 hashes. Counts describe logged samples, not every
internal sensor sample. Keep raw evidence unchanged; add new dated captures.

[Software verification](../hardware/evidence/2026-11-05/software-verification.json)
records the correction trial's source/image hashes, build and documentation checks.

## Project chat history

| Evidence | Exact chat title / ID | Relevant dates and conclusions |
| --- | --- | --- |
| C01 | Set up kubit-microdrone — `01a146c8-812d-75e4-a605-db46dcbfc05e` | 16–20 October: product, team, Glory's agreement, user-settled eligibility, battery choices, original documents; no committed sale |
| C02 | Understand Build Nigeria rules — `01a14b7a-31bf-7442-9a93-1b5e667d7a02` | 17 October: registration and competition requirements; historical rules may change |
| C03 | Update Kubit project handoff — `01a15984-4b7f-7f01-b09b-075e626cb104` | 20–22 October: document bundle imported, prices and battery/driver investigation |
| C04 | Write Forge public page — `01a16940-e105-7b13-93ef-10eadb45cdc9` | 23 October: audience broadened and public copy prepared |
| C05 | Draft Build Nigeria social posts — `01a175fc-5a97-7fe2-ace9-f33648bb6080` | 25–31 October: user-supplied Approved Builder email/page, public URL and survey, launch/Week 1/feature-response drafts |
| C06 | Research ESP32 drone firmware — `01a18f48-fcd6-7472-85bc-4e9ee00d329a` | 31 October: firmware comparison, classic ESP32 and existing apps selected, AO3400 and purchase prices recorded |
| C07 | Review current components — `01a18f35-e28d-7db3-8902-ec5fc5c15b30` | 1 November: motor bundle, removal of separate PCBs and supporting-component review; no switch to cylindrical Li-ion adopted |
| C08 | Fix ESP-Drone client setup — `01a19244-817a-7b91-9284-e3d8d38a4770` | 31 October–5 November: client launch confirmed; IDF/toolchain, firmware builds and complete sensor-test progression through E07 |
| C09 | Refine competition project context — `01a15885-ba84-7be1-9e91-6a579b10f92b` | 20 October: Cowrywise context; local answers exist but submission not confirmed |
| C10 | Team Competition Prize Agreement — `01a14667-c455-77a1-aa54-9b54d5b7063e` | 16 October: agreement discussed; completion not recorded |
| C11 | Find A03400 datasheet and motor test — `01a1c6f1-03ca-7c23-8e3b-91e31910e5d4` | 10–11 November (Codex): AO3400 datasheet, one-motor wiring, reset-spin diagnosis and MOSFET replacement, one-motor and Milestone 1 demo firmware |
| C12 | Design micro quadcopter frame — `01a1cd37-fefa-7f02-8762-b1e9758f1135` | 12 November (Codex): frame plan from supplied ESP32/IMU STEP models; user-reported IMU placement, 1 mm spacer, headers on test build only |

Related motor-driving research and battery discussions were consulted. Some older
ChatGPT records expose only partial messages or attachment notices. Their missing
content is not evidence of completed work. Upstream ESP-Drone's historical S2/P4/S31
validation is third-party work, not a Kubit hardware test.

## External records and unresolved evidence

- [Forge public page](https://forge.microscale.net/build-nigeria/teams/kubit-micro-drone-kubit): existence evidenced by C05; current page/response count was not verified in this review.
- [Survey](https://tally.so/r/xVXRDr): link supplied in C05; responses have not been imported.
- [Official rules](https://forge.microscale.net/build-nigeria/rules): read 5 November; milestones 8/22 November and final submission 6 December. Progress required in at least four build weeks plus both milestone posts. Purchase-evidence deadline was 1 November.
- Do not reopen participation eligibility: user settled it with the organiser in C01. Separate battery ruling and qualifying purchase evidence remain unconfirmed.
- No final flight, motor acceptance, completed lessons, buyer purchase, final submission, or individual social-post publication is established by the records reviewed.
