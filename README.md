# Kubit microDrone workspace

Kubit is a microdrone kit and guided learning project. The prototype plan uses a
classic ESP32-D0WD-V3 / 38-pin WROOM-32 DevKit, an MPU-6050 module (the HW-123 is
fitted on the bench; GY-521 modules are planned and untested), four AO3400
motor-driver channels and four 8520 brushed motors with 45 mm props. ESP-Drone
supplies the firmware and existing phone-control apps.

State on 18 November 2026: the ESP-Drone **motor-bench image** is the firmware used for
motor tests (30 % duty cap, 5 s run cap, serial `s` stop). Four motor channels have
run with propellers off, user-reported. The portable diagnostic profile, which keeps
motor and sensor initialization disabled, was the 31 October starting point. Fuse,
gate-resistor and diode checks, current and temperature, the phone apps, propeller
loading, the printed frame and flight are all unverified.

## Start here

Start with the [master tracker](docs/planning/PROJECT_TRACKER.md) for completed
work, all 59 tasks, owners, dependencies and next actions. The available ESP32
reports 4 MB flash. HW-123 raw sensing and ESP-Drone attitude estimation have
run successfully; the slow static test recorded 31,585 reads with zero reported
failures. The 5 November connection and six-position captures are complete.

**Latest status, 23 November:**
- Milestones 1 and 2 were both submitted late (user-reported; X post links and screenshots in E47; forge receipts and Microscale's response not recorded). Final pack due 6 Dec.
- Phone control works: the `kubit-phone-bench` image (serial console, phone thrust to all four motors once armed, runtime duty cap up to 50 %) was flashed and run by the user, who reports serial, Wi-Fi and motor control all work (E45; no capture; props state not stated). Firmware commit `f339979` on `kubit/main`.
- Gates (E46, user statements): diode orientation and reset off-state reported done; fuse and gate-resistor checks discarded by the user (not passed, never confirmed fitted).
- Open: motor current and temperature, remaining fault stops, loaded propulsion, flight configuration, tester/buyer sessions, printed CAD frame. Not a flight configuration.

**Earlier, 21 November:** motor-bench image reflashed; user reports the phone app
connected and controlled the link over the ESP-DRONE SoftAP with motor supply and props off
(E44, user-reported; Android S22+, app version unrecorded). Not a flight configuration.

**Earlier, 18 November:** documentation audit and sync, no new hardware result
([audit report](docs/planning/REPOSITORY_AUDIT_2026-11-18.md)). The workspace is under Git
(root `main`; `esp-drone/` is a submodule on `kubit/main`;
[recovery record](GIT_HISTORY_RECOVERY.md)). (Superseded 23 Nov: fuse and gate-resistor checks discarded, diode and reset reported done; see above.) Next then: current and temperature.

**Earlier, 16 November (motor bench stops, user-reported):** all four motors ran
on the ESP-Drone image (props off). Serial `s`, the setpoint-loss watchdog (about 2 s,
E41) and the 5 s run cap (hand-timed 5.5-6.5 s, E42) were each observed once. Spin
directions reported correct on this image (E43). Open then: reset off-state, current, fuse confirmation, phone app (23 Nov: reset reported done, fuse discarded, phone control reported working).

**Earlier, 14 November (motor firmware):** the motor bench image is flashed and
boots (user-reported, motors off; USB forward, M1–M4 on GPIO13/32/19/4; E37, see the
[boot notes](docs/hardware/evidence/2026-11-14-motor-bench-first-boot/NOTES.md)).
cfclient connects and shows values (user-reported, after a self-test fix). Next: motors one at a time.

**Earlier, 13 November (motor firmware, built only):** the first ESP-Drone image with
Kubit motor pins (GPIO19/4/13/32) and bench limits is built, not flashed — see
the [motor bench profile](esp-drone/docs/kubit-motor-bench.md) (E36).

**Earlier, 13 November (frame CAD):** a new clean-start
[parametric frame](cad/kubit-frame/README.md) (E35) replaces the superseded E34
prototype. It is preliminary: dimensions are provisional, nothing is printed, and all
checks are digital. Next: print its motor-fit coupon and take the listed measurements.

**Earlier work, 13 November:** one propeller-free motor channel on GPIO25 works
after a faulty first AO3400 was replaced
([one-motor test](bench-tests/esp32-one-motor/README.md)). The Milestone 1
[sensor + PWM demo](bench-tests/esp32-milestone-demo/README.md) ran and Milestone 1
was submitted late (user-reported). Next: measure motor current and driver
temperature, settle mounting, order missing parts, print the frame's motor-fit
coupon, then four channels for Milestone 2 (22 November).

**Earlier work, 7 November:** [Controlled INT23 tilt/return](docs/hardware/HW123_ATTITUDE_TILT_RETURN_2026-11-07.md)
and [three-start repeatability check](docs/hardware/HW123_STARTUP_REPEATABILITY_2026-11-07.md)
are complete. All three starts calibrated and streamed without reported failed
or invalid reads. All recorders closed; slow sensor-only image unchanged.
Earlier failure causes remain unresolved. Next: confirm actual motor-driver
parts and wiring before one-channel testing. Stationary edges, cross-range
accuracy and motor vibration remain open.
[Repository change history](docs/planning/REPOSITORY_CHANGE_HISTORY_STE_2026-11-07.md) records the retained software, hardware and document changes.

| Purpose | Document |
| --- | --- |
| Canonical progress and next task | [Master tracker](docs/planning/PROJECT_TRACKER.md) |
| Audit of what is built, flashed, reported and open (18 Nov) | [Repository audit](docs/planning/REPOSITORY_AUDIT_2026-11-18.md) |
| Motor pins, safety layer, build command and four-channel net list | [Motor bench profile](esp-drone/docs/kubit-motor-bench.md) |
| How the workspace was put under Git, remotes and submodule | [Git history recovery](GIT_HISTORY_RECOVERY.md) |
| Captures, provenance and chat sources | [Evidence index](docs/planning/PROJECT_EVIDENCE.md) |
| Project context and outstanding work | [Project handoff](docs/planning/PROJECT_HANDOFF.md) |
| Current build sequence and milestones | [Build plan](docs/planning/BUILD_PLAN_FORM.md) |
| Canonical parts, quantities and costs | [BOM worksheet](docs/hardware/BOM_WORKSHEET.md) |
| Parametric frame CAD, preliminary STLs and digital checks | [Kubit frame](cad/kubit-frame/README.md) — preliminary, provisional dimensions (E35). Superseded: [Codex prototype](cad/codex-prototype-superseded/README.md) (E34) |
| Supporting-component decisions | [Component review](docs/hardware/COMPONENT_REVIEW.md) |
| Mobile reading format, derived from the canonical BOM | [Mobile BOM](docs/hardware/BOM_WORKSHEET_MOBILE.md) |
| Request for remaining supplier prices | [Procurement draft](docs/procurement/FORGE_BOM_REQUEST.md) |
| Cowrywise application answers | [Application draft](docs/applications/COWRYWISE_APPLICATION.md) |
| Public product messaging | [Public-page draft](docs/public/PUBLIC_PAGE.md) |

Current progress lives in the master tracker. Engineering and cost decisions live in the build plan, canonical BOM
and component review. Application and public-copy drafts may retain older
wording; filing them here does not mean they have been refreshed or submitted.

## Software

- [ESP32 firmware setup](esp-drone/docs/kubit-esp32.md): the active firmware
  repository is `esp-drone/` (a Git submodule, branch `kubit/main`). Profiles build into
  separate directories: `build/`, `build-imu-bench/`, `build-hw123-candidate/` and
  `build-kubit-motor-bench/`. The motor-bench build command is in
  [kubit-motor-bench.md](esp-drone/docs/kubit-motor-bench.md).
- Standalone bench images are in `bench-tests/` (`esp32-one-motor`,
  `esp32-four-motor`, `esp32-milestone-demo`, `esp32-i2c-identify`, `esp32-mpu6050`);
  `sg90-mega-travel` is an Arduino servo-travel tester for an IMU fixture concept, not drone hardware.
- [Crazyflie PC client](crazyflie-clients-python/README.md): the client repository
  is `crazyflie-clients-python/`; its installed environment is `.venv/`.

From this workspace root, start the installed client with:

```bash
source .venv/bin/activate
cfclient
```

Use a separate fresh terminal for the firmware environment:

```bash
esp_idf55
cd ~/Documents/Projects/microDrone/esp-drone
idf.py build
```

`esp-drone/` keeps its upstream history plus Kubit commits on `kubit/main`;
`crazyflie-clients-python/` is a separate clone ignored by the root repository.
Keep their paths and `.venv/` stable: the client launcher and editable installation
contain absolute paths. ESP-IDF is installed outside this workspace.

## References and history

- [38-pin ESP32 pinout image](references/hardware/ESP32_DevKit_38pin_Pinout.jpg):
  a board reference, not a verified Kubit wiring diagram. Confirm it against
  the actual board before use.
- [31 October PDF and diagram snapshots](archive/exports/2026-10-31/README.md):
  older outputs, preserved unchanged. They predate the latest component decisions.
- [Earlier build-plan drafts](archive/drafts/): historical narrative drafts;
  the current plan is linked above.
- [ESP32-S3 diagnostic firmware snapshot](firmware-archives/esp32s3-diagnostic-2026-10-31/README.md):
  retained separately from the active classic ESP32 build.
- [Directory migration record](archive/organization-2026-11-02/README.md):
  original paths, checksums, document backups and verification results.

The root-level virtual-environment configuration was moved to
`archive/environment/pyvenv.cfg` as an earlier setup remnant. The active
configuration remains `.venv/pyvenv.cfg`.

## Generating future exports

[The renderer](tools/render_project.py) requires ReportLab, Pillow and Poppler
(`pdftoppm`). Use a Python environment that already provides these dependencies;
they were not added to the client environment during organization.

```bash
python3 tools/render_project.py BUILD_PLAN_FORM
python3 tools/render_project.py --output-dir /tmp/kubit-exports BUILD_PLAN_FORM
```

Without document names, it exports the eight current Markdown documents.
Output goes to `exports/` by default, created on demand. Selecting
`BOM_WORKSHEET_MOBILE` (including the default run) also refreshes its Markdown
source from the canonical BOM. `--output-dir` changes the output location, not
that source-refresh behavior; use a copied workspace for isolated tests.

The historical `BUILD_PLAN_DRAFT`, `BUILD_PLAN_SUBMISSION` and `BLOCK_DIAGRAM`
require explicit selection. The diagram generator still describes the dated
31 October design; regenerating it does not update that design. Archived
outputs are protected from writes. Local links in newly generated PDFs refer
back to files in this workspace; they are not standalone document bundles.
