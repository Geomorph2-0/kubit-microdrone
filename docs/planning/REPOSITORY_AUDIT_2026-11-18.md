# Kubit repository audit — 18 November 2026

Africa/Lagos. A documentation audit of the workspace, done by reading the repository,
its evidence notes and the firmware Git state. **No hardware was touched and nothing was
built, flashed or re-run for this audit.** Test results quoted from
[GIT_HISTORY_RECOVERY.md](../../GIT_HISTORY_RECOVERY.md) §8 were run on 17 Nov by that
earlier session. The [master tracker](PROJECT_TRACKER.md) stays the canonical status; this
report records what was checked and what it found. It is not a new E-number: no new
physical result exists.

## 1. Project understanding

Kubit is an educational ESP32 microdrone kit and guided-learning project for Build Nigeria 2026
(Microscale Forge). Planned hardware: classic ESP32-D0WD-V3 38-pin DevKit, MPU-6050 (HW-123
fitted, GY-521 planned), four AO3400 MOSFET drivers, four 8520 brushed motors with 45 mm props,
BETAFPV 1S 550 mAh battery. Firmware is the ESP-Drone project (GPL-3.0) on ESP-IDF v5.5, controlled
from its existing phone apps or cfclient over Wi-Fi. Team: Joseph (engineering), Precious (frame,
lessons), Victory (outreach). Milestone 2 is 22 Nov, the final pack 6 Dec, a live final 19 Dec if selected.

## 2. How the repository was examined

- Root `main` (Git since 17 Nov): 22 commits whose dates are the recovery date, not the work dates.
  The 17 Nov history is a reconstruction grouped by milestone; real chronology is in the tracker change log
  and the E-numbers ([recovery record](../../GIT_HISTORY_RECOVERY.md) §4, §9).
- `esp-drone/`: submodule, branch `kubit/main` at `2c4fed2` (four Kubit commits over upstream `9d5a4f8`).
  At audit time the working tree had uncommitted edits to three docs only (section 6);
  they were committed afterwards as `2e7edf4` (see the note in section 6).
- `crazyflie-clients-python/`: separate clone, ignored by the root; one local fix commit.
- No `AGENTS.md`, `ROADMAP.md` or `HARDWARE.md` exists. Equivalents: [CLAUDE.md](../../CLAUDE.md) (agent rules),
  the tracker (roadmap and task register T01–T59), and the BOM, component review and
  [kubit-motor-bench.md](../../esp-drone/docs/kubit-motor-bench.md) (hardware). None was created.

## 3. What has actually been done

Status words follow the tracker. "Reported" means a user statement or pasted text, with no saved capture.

### A. Completed (evidence supports the stated scope)
- Planning, BOM, component decisions, applications, public-page drafts (D01–D13; drafts only, none confirmed submitted except as noted).
- ESP-IDF v5.5 and cfclient set up; ESP32 rev v3.1 / 4 MB / CP2102 identified (D14, D15, D19; E01).
- HW-123 bring-up and attitude bench: INT23 interrupt sampling, gyro calibration, slow and fast static runs
  with zero failed reads (E24, E25: 35092 and 347643 counters), tilt/return (E30), three clean power cycles (E31).
  Raw capture files for E03–E07 are saved with a manifest.
- Standalone one-motor, four-motor and Milestone 1 bench images built (E32, E33, D39, D42, D48); host tests
  and the motor-bench build pass (recovery record §8).
- ESP-Drone `KUBIT_MOTOR_BENCH` safety layer in code: 30 % duty cap, 5 s run cap, serial `s` latch, motor beeps off
  (`motors.c`), and the sound self-test fix (`system.c`). The documented command builds from a fresh clone.
- Parametric frame CAD with passing digital checks (E35); all values provisional.

### B. In progress
- Four-channel motor bench (T20–T25): channels respond, directions reported; inspection, off-state, current and
  temperature not done.
- Fault-stop validation (T31): three software stops observed once each, props off.
- HW-123 acceptance (T08/T09): flat return and static runs good; stationary edges and dynamic accuracy open.
- Frame (T26/T27): CAD only.

### C. Planned, not implemented
Propulsion and thrust tests (T23, T29), battery monitoring and charger work (T18, T19), GY-521 acceptance (T10),
phone-app control (T32, T33), restrained stabilisation and flight (T36–T38), lessons (T39–T41), tester sessions
(T42, T43), packaging, production estimate and final pack (T46–T48, T55).

### D. Failed, replaced or abandoned (lessons kept)
| Item | What happened | Lesson / evidence |
| --- | --- | --- |
| ESP32-S3 controller | Replaced by classic ESP32, 31 Oct | Archived in `firmware-archives/` (E10) |
| IRLB8721 driver; custom browser controller | Replaced by AO3400 and ESP-Drone apps | Tracker decisions table |
| GY-87 module swap (7 Nov) | No ACK at 0x68/0x69, no device in a full scan | Original HW-123 restored; cause unresolved (E14–E16) |
| 400 kHz / 1 kHz I2C mode | Intermittent transaction errors | 100 kHz / 100 Hz coordinated mode used (E02, E03) |
| INT19 | Replaced by INT23 for soldering convenience | E23 |
| First AO3400 (11 Nov) | 30.9 Ω gate–source; motor spun during reset | Replaced; check gate–source before power (E32) |
| M3 AO3400 (14 Nov) | Smoked: reversed diode, bare cell, no fuse | Fuse and per-channel inspection required (E38) |
| E34 Codex frame | Superseded by `cad/kubit-frame` | Not reused |
| 13 Nov motor pins 19/4/13/32 and GPIO25 channel | Replaced by 13/32/19/4 (USB forward), 14 Nov | `cad/kubit-frame` still assumes USB at the rear |
| 1 Nov "adapter PCBs removed" | Reversed: adapters reportedly ordered 13 Nov | Unverified |
| First link-timeout runs (16 Nov) | "Not confirmed" was a log-stream gap, not a failed stop | Script now reports INCONCLUSIVE (E41) |

### E. Outstanding problems
1. Fuse, 150 Ω gate resistors and diode orientation on M1/M2/M4 are unconfirmed. The only fuse evidence is the
   `--fuse-fitted` flag the user passed to a test script (E41).
2. Reset and boot off-state is observed only on the old GPIO25 channel (E32).
3. No motor current, supply droop or temperature on any channel; no propeller load.
4. All 14–16 Nov motor results are user-reported or user-pasted; no saved capture. Hand-timed run cap, one run per stop.
5. Unexplained repeated reset-like lines in pasted monitor logs (E37, E41).
6. Phone apps untested; cfclient link reported, not captured.
7. Frame unprinted; every `params.scad` value is DESIGN, PROVISIONAL, MODEL or NOMINAL, none measured (checked 18 Nov).
   Model estimate: all-up mass about 52.9 g, about 26.5 g thrust per motor needed; component masses not weighed.
8. Battery arrangement ruling, charger and protection (T17, T18), battery divider on GPIO35 (none fitted).
9. Purchases, deliveries and quotes since 7 Nov unreconciled (T11–T13, T51).
10. HW-123 stationary edges and dynamic/vibration accuracy (T08/T09); startup-failure cause from 7 Nov unresolved.
11. No four-channel schematic (T15). The net list added to `kubit-motor-bench.md` is intended design, not inspected.
12. Milestone 1 post and video links not recorded (T53); survey responses not imported (T45).

## 4. Technical state by area

Legend: **Verified** = measured or captured. **Reported** = user statement or paste. **Unverified** = design or build only.

| Area | Implemented | Verified | Reported | Unverified / limits | Next step |
| --- | --- | --- | --- | --- | --- |
| Hardware selection | Chosen and documented (BOM, component review) | Chip, flash, HW-123 identity (E01, E16) | Parts owned; adapters ordered | GY-521, delivered AO3400 variant, motor type and current | Reconcile stock (T11/T12) |
| Power / battery | Bare 1S cell on bench; BETAFPV and protection selected | 3.92 V cell reading (user meter) | Fuse (flag only) | Boost, charger, protection, droop, DevKit input | Fuse, current-limited supply, T16 |
| Motor drivers | AO3400 x4, 150 Ω gate, 10 kΩ pull-down, flyback diode, intended | none by capture | All four respond; directions | Gate resistors (0 Ω read, E38), diode orientation, heat, thrust | Inspect and record; T22 |
| Sensors / comms | HW-123 on 21/22/23; 100 kHz slow mode; Mahony; ESP-Drone path | E03, E24–E31 counters, E22 return | cfclient link | Cross-range, dynamics, motor-on noise, GY-521 | T09, T35 |
| Firmware | ESP-Drone `kubit/main`: IMU bench, HW-123 candidate, motor bench | Host tests; fresh-clone build 17 Nov | Flash and stops once each | No tests for the safety layer; run cap checked only inside `motorsSetRatio` | Add host or bench tests; repeat stops |
| Flight control | Stock ESP-Drone stabiliser, unmodified | none | none | Untuned; position-hold off; no airframe config | T30, T36 |
| Mechanical | `cad/kubit-frame` unibody X, 77.8 mm wheelbase | Digital checks only | none | Unprinted; USB orientation mismatch | Print coupon (T27) |
| Testing | Scripts in `tools/`, bench READMEs, evidence notes | Host tests only | Motor bench runs | No capture files for 14–16 Nov | Save captures; add NOTES + manifest |
| Build environment | ESP-IDF v5.5, `.venv` client, Git + submodule | Fresh-clone build | cfclient launches | `.venv` absolute paths | Keep paths stable |

## 5. Recommended next steps (priority order)

1. Inspect and record each channel: fuse and switch in the battery lead, 150 Ω gate resistor, 10 kΩ pull-down,
   flyback-diode orientation, solder bridges. Power off. Add a dated evidence folder with photos or readings (T15, T20, T24).
2. Observe reset and boot off-state on GPIO13/32/19/4 (T21).
3. Current-limited supply; measure current and heating, one channel then four (T22, T25).
4. Phone-app link with outputs inhibited; capture a cfclient session (T32, T33, T34).
5. Repeat the three stops several times and add sensor-fault and reset stops (T31); keep props off.
6. Print the motor-fit coupon, flip the frame to USB forward, take the README measurement list (T26, T27).
7. Schedule the Glory and beginner sessions for the 22 Nov milestone (T42, T43).
8. Record Milestone 1 links; reconcile orders and receipts (T53, T11, T12).
9. Draw the four-channel schematic (T15).

## 6. Documentation changes made in this audit

Documentation only; no firmware, CAD, config or evidence file was changed.

| File | Change |
| --- | --- |
| `docs/planning/PROJECT_TRACKER.md` | New 18 Nov status block; older blocks relabelled Earlier; "Where we are" marked historical; ledger D47–D53 and D46 note; T15, T20, T21, T22, T24, T31, T34 updated; three decisions; Milestone 2 risk list; change-log order note and 18 Nov entry; 15 Nov entry corrected |
| `docs/planning/PROJECT_EVIDENCE.md` | E37–E43 rows fixed to 3 columns; header refreshed; related-records note (IMU fixture, SG90 tester, audit, Git record) |
| `README.md` | Intro corrected (HW-123 fitted, motor-bench image); 18 Nov block; older blocks Earlier; links to audit, motor-bench doc and Git record; software section lists all build profiles and bench images |
| `docs/planning/PROJECT_HANDOFF.md` | 18 Nov block; older "Latest/Current" blocks relabelled Earlier |
| `CLAUDE.md` | Layout and build lists completed (four-motor bench, motor-bench build dir and doc); reset rule covers all motor GPIOs; bench-power rule added |
| `esp-drone/docs/kubit-motor-bench.md` | Status updated; sound self-test fix recorded; fresh-clone build noted; four-channel net list (intended, not inspected); first-session progress note |
| `esp-drone/docs/kubit-esp32.md`, `kubit-hw123-integration.md` | Dated notes: motor-bench profile now installed, 4 MB, ESPLANE_V1 LED move |
| `bench-tests/esp32-four-motor/README.md` | Status line updated |
| `docs/hardware/MOTOR_CHANNEL_BRINGUP_2026-11-07.md`, `PROJECT_SHOPPING_LIST_2026-11-07.md`, `BOM_WORKSHEET.md`, `COMPONENT_REVIEW.md`, `ONE_MOTOR_TEST_WIRING.html`, `docs/procurement/FORGE_BOM_REQUEST.md`, `docs/planning/BUILD_PLAN_FORM.md` | One dated note each; original text unchanged |
| `docs/hardware/ESP32_MPU6050_BRINGUP.md` | "Current status" relabelled Earlier |
| `docs/planning/REPOSITORY_AUDIT_2026-11-18.md` | This report (new) |

**Edits in `esp-drone/` are uncommitted** in the submodule working tree (three docs). To keep them, commit on `kubit/main`, push (ask first),
then commit the new submodule pointer in the root. Nothing was committed or pushed in this audit.

*Update, 18 Nov, after review:* the three esp-drone docs were committed on `kubit/main` as `2e7edf4` and
pushed to the fork with the user's approval, and the root documentation edits and the new submodule
pointer were then committed and pushed. One line in `kubit-motor-bench.md` (a "common ground" statement
with no source) was reworded as intended, not inspected, during that review.

## 7. Findings outside documentation scope (not changed)

- `main/Kconfig.projbuild` (esp-drone) still says "Uses SDA21, SCL22, INT19" in a help string near line 33.
- `esp-drone/build/` and `build-hw123-candidate/` binaries date from 13 Nov, before the `system.c` change. Only `build-kubit-motor-bench/` includes it.
- No host test covers `motors.c` safety logic or the `system.c` change.
- `docs/public/PUBLIC_PAGE.md` (line 29) still says one motor channel is being tested. It and `COWRYWISE_APPLICATION.md` are drafts and were not edited. Nothing was posted or submitted.
- The 7 Nov `REPOSITORY_CHANGE_HISTORY_STE_2026-11-07.md` and `repository-audit-2026-11-07/` remain frozen snapshots.

## 8. Uncertainties

- Whether a fuse, 150 Ω gate resistors and correct diodes are fitted on the four channels today.
- Exact delivery and receipt of adapter PCBs, diodes, other parts, and the GY-521 modules; vendor DevKit revision.
- Milestone 1 submission details and links; survey responses; Cowrywise and Prize-agreement status (T58, T59).
- The cause of the reset-like log lines and of the 7 Nov HW-123 startup failures.
- Whether the phone apps work with this firmware.
- What was built or flashed on the board after 16 Nov (no later record exists).
