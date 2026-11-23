# Kubit master tracker

**Current status — 23 November 2026 (consolidated; the dated blocks below are earlier, kept for history):**
- **Submissions:** Milestone 1 and Milestone 2 were both submitted late (user-reported, E47). X post links and screenshots are in E47; forge receipts and Microscale's response are unrecorded. Final pack due 6 Dec (T55/T56).
- **Phone control:** the `kubit-phone-bench` image (serial console a/d/m/all/c/?, phone thrust to all four motors once armed, runtime duty cap up to a 50 % build ceiling) was built, flashed and run by the user; the user reports phone, serial and motor control all work (E45; user-reported, no capture; props state not stated). The earlier phone-to-motor failure was the disarmed boot state. Firmware is on `kubit/main` (`f339979`).
- **Gates (E46, user statements):** flyback-diode orientation and reset off-state are reported done (diode inferred from all four motors working, not inspected per channel; reset off-state not captured). The fuse and 150 Ω gate-resistor checks were **discarded by the user, not passed**; neither was ever confirmed fitted. The Milestone 1 one-motor demo ran with a propeller on and no fuse or resistor (user, 23 Nov); the four-motor ESP-Drone work is props-off.
- **Still open:** motor current and temperature (T22), the fault stops seen only once or not at all (T31), loaded propulsion (T23), combined load (T25), flight configuration (T30), beginner/buyer sessions (T42/T43, no buyer evidence recorded), printed CAD frame (a perfboard X-frame appears in the M2 post; it is not the CAD frame). `bench-tests/esp32-thrust-ramp/` is an unflashed T23 draft whose README (GPIO25, `a` arm) and `main.c` (GPIO4, no arm step) disagree; do not flash until reconciled.

**Earlier (23 Nov, superseded by the block above) — late submissions:** the user states both the Milestone 1 and Milestone 2 submissions were late (E47); the earlier "submitted 22 Nov" for Milestone 2 is superseded. Microscale's response, and whether late submissions are accepted, are unrecorded.

**Earlier (23 Nov) — post links:** the user supplied the Milestone 2 and Milestone 1 X post links and screenshots (E47). The M2 thread appears timestamped about 00:03 on 23 Nov, after the 23:59 deadline; the forge submission time and on-time status are unrecorded.

**Earlier (23 Nov) — submission reported:** the user reports Milestone 2 was submitted on 22 Nov (E47; user-reported; receipt, links and submitted contents not recorded, including whether buyer evidence was included). T54 is Reported done. Next milestone: final pack 6 Dec (T55/T56).

**Earlier (23 Nov) — gate status:** the user reports flyback-diode orientation done (inferred from all four motors working; no per-channel inspection) and reset off-state done (all motors stay off during reset; not captured), and has discarded the fuse and 150 Ω gate-resistor checks (E46). Discarded is not passed: neither was ever confirmed fitted. Current/temperature (T22), the other fault stops (T31) and loaded propulsion (T23) remain open.

**Earlier update — 22 November 2026:** a new `kubit-phone-bench` image (serial console plus phone thrust to all four motors, armed by serial `a`) was built and flashed; the user reports the drone is now controlled from the phone (E45; user-reported, props state not stated, no capture). The earlier phone-to-motor failure was the disarmed boot state. Fuse, resistors, diodes, current and flight remain unconfirmed.

**Earlier update — 21 November 2026:** The motor-bench image was reflashed and the user reports the
phone app connected over the ESP-DRONE SoftAP, with attitude readout, control values and
link-loss zeroing all working, motor supply and props off (E44; user-reported, Android S22+;
app version not recorded). Propeller, fuse, resistor, diode, current and flight-configuration (T30) items
below are unchanged.

**Earlier status — 18 November 2026 (repository audit; ESP-Drone motor bench; fuse, resistor, diode, reset and phone items below are superseded by 23 Nov):**
Four Kubit motor channels (AO3400, GPIO13/32/19/4, USB forward) have run on the
ESP-Drone motor-bench image with **propellers off**. Serial `s`, the setpoint
watchdog (about 2.06 s) and the 5 s run cap were each observed once; spin
directions were reported as expected (E40–E43). All of this is user-reported or
user-pasted, with no saved capture. **Not yet confirmed:** a fuse in the battery lead
(only the `--fuse-fitted` flag asserts it), 150 Ω gate resistors after the 14 Nov
repair (0 Ω gate-to-GPIO was read on all channels, E38), flyback-diode orientation on
M1/M2/M4, reset off-state on the four pins, motor current and temperature, the phone
apps, the battery divider and any propeller load. The frame ([cad/kubit-frame](../../cad/kubit-frame/README.md))
is preliminary and unprinted. Milestone 2 (22 Nov) needs a working prototype and
buyer check; the tester sessions (T42/T43) are still Pending. The
[18 Nov audit](REPOSITORY_AUDIT_2026-11-18.md) lists the evidence behind this
summary. The workspace is now under Git (root `main`; `esp-drone/` is a submodule on
`kubit/main`; see [GIT_HISTORY_RECOVERY.md](../../GIT_HISTORY_RECOVERY.md)).
**Next:** confirm fuse, gate resistors and diode orientation on all four channels, then reset
off-state (T21), current/temperature (T22), phone-app link with outputs inhibited (T32/T33).

**Earlier status — 14 November 2026 (motor firmware):** The ESP-Drone four-motor
bench image was flashed (user-run, motor supply off, props off) and booted
([notes](../hardware/evidence/2026-11-14-motor-bench-first-boot/NOTES.md), E37).
Board mounted USB forward: M1 GPIO13, M2 GPIO32, M3 GPIO19, M4 GPIO4. User reported
MPU-6050 OK, SoftAP up, limits active and serial `s` latching motors off, and (after a self-test fix) cfclient connecting and
showing values. Not yet tested: phone app, motors, run cap, link timeout, reset off-state.

**Earlier status — 13 November 2026 (motor firmware, built only):** The first ESP-Drone
image with Kubit motor pins is built, not flashed
([motor bench profile](../../esp-drone/docs/kubit-motor-bench.md), E36): M1–M4
on GPIO19/4/13/32, with a 30 % duty cap, 5 s run cap and serial `s` stop. Next:
confirm flyback diode and current-limited supply, then flash it (ask first) to
test the phone-app link (T32/T33) with motor power off, then GPIO25 alone.

**Earlier status — 13 November 2026 (frame CAD):** A new clean-start parametric
frame ([cad/kubit-frame](../../cad/kubit-frame/README.md), E35) supersedes the E34
Codex prototype, which was renamed to `cad/codex-prototype-superseded/`. Default
build: unibody X, 77.8 mm wheelbase for 45 mm props, AO3400 adapter seats under the
board, battery strapped underneath, separate feet; all digital checks pass. It is
**preliminary**: board, MPU stack, battery, prop-hub and adapter dimensions are
provisional, nothing is printed, and no fit, mass, balance or thrust is measured.
User reports SOT-23-to-DIP adapter PCBs ordered for the AO3400s (not verified).
Next for the frame: print the motor-fit coupon, take the README measurement list.

**Earlier status — 13 November 2026 (record sync):** One-motor channel on GPIO25 works on the
propeller-free bench. The first AO3400 was faulty (30.9 Ω gate–source, motor spun
while reset was held) and was replaced; the replacement keeps the motor off during
reset. User reports the 200 ms and 2 s runs and the Milestone 1 PWM demo all worked
(E32/E33). Motor current and driver temperature were not measured. Milestone 1 was
reported submitted in the late window; post/video links are not yet recorded here.
A parametric frame CAD prototype exists (E34) but nothing is printed, and nothing
from the 7 November shopping list has been ordered. Next: measure one-channel
current/temperature (T22), resolve mounting/insulation (T14), order diodes and
protected test power, print the motor-fit coupon, then four channels for the
22 November Milestone 2.

**Earlier status — 7 November:** E31 startup repeatability is complete: all three
planned user-confirmed USB power cycles met the observed-start criteria. Each
calibrated at 18.320 seconds, then supplied over 41 seconds of attitude readings.
Final periodic counters total 15096 successful, zero failed and zero invalid;
595 parsed rows, two partial closing lines excluded. All recorders closed;
no reflash or ROM intervention during this series. Earlier failure cause remains
unresolved. [Startup report](../hardware/HW123_STARTUP_REPEATABILITY_2026-11-07.md).
E30 manual roll/pitch tilt and flat return are also complete. T08 stationary edges
and T09 cross-range/dynamic acceptance remain open; no vibration/flight acceptance.
Next: confirm actual motor-driver parts and wiring (T12–T15), then prepare one
propeller-free driver channel (T20). Sensor-only firmware remains installed.
The [repository change history](REPOSITORY_CHANGE_HISTORY_STE_2026-11-07.md)
remains a frozen snapshot; later capture-helper changes are recorded in E29/E30.




**Updated: 18 November 2026 (Africa/Lagos); the status blocks, ledger, task register and change log reflect 16 November results; "Where we are" below the first paragraph is the 7 November text, kept as history.** Canonical current status for the
microDrone workspace. [Evidence index](PROJECT_EVIDENCE.md) ·
[Design/build plan](BUILD_PLAN_FORM.md) · [BOM](../hardware/BOM_WORKSHEET.md).

## Where we are and what comes next

Current status is the 18 November block at the top of this file. Everything in this section after this paragraph is the **earlier 7 November sensor-stage text (historical; GY-87/T08 narrative superseded by later work)**.

**Earlier 7 November pose-stage update (historical):** Original HW-123 reinstalled in place of GY-87,
soldered/glued to ESP32. E16 identification passed all three scans at 0x68 with
WHO_AM_I=0x68 and no transport errors. Original correction-trial firmware restored;
[fresh hands-free baseline and pose trial](../hardware/evidence/2026-11-07/hw123-soldered-motion-01/NOTES.md)
has saved up/down windows. Latest separate face-down repeat: 1.002384 g
corrected mean, SD 0.001956 g, no reported sensor faults. Recorder stopped;
header-up/observed −X saved as E18 (1.003217 g corrected), now confirmed
hand-supported. Earlier flat up/down captures confirmed hands-free. Header-down/+X now saved
as E19: 0.998745 g corrected mean, no reported sensor faults; hand-supported.
First side/+Y is now saved as E20: corrected mean 1.004012 g, no reported
sensor faults. Opposite side/−Y is next as an orientation/connection check;
stationary edge validation is deferred until support is available. Continuous
hands-free flat baseline/return remains pending.
GY-87 diagnosis below is preserved history, not the current assembly.


ESP32 and HW-123 bench sensing and attitude estimation work. The slow-mode
five-minute capture passed the transaction-error check (31,585 reads, zero
reported failures). On 5 November, the connection remained stable through the
reported jumper movement (1,236 rows over 247 seconds); a new six-position capture
provided 788 readable rows and a provisional per-axis correction. Two corrupted
lines were excluded and +Z was noisy/tilted. These are bounded test results,
not universal connection reliability or flight acceptance.

**T07 is now software-complete:** the standalone diagnostic prints raw and
candidate-corrected acceleration and detects the observed all-six-zero payload.
Host checks and an ESP-IDF v5.5 build passed. The candidate is now flashed.
**T08 is in progress, with an inconclusive physical result:** fresh means improved
on all six faces, but Joseph confirmed hand steadying during +Z/−X and return.
Attempt 01 stopped after five I2C failures; attempt 02 had zero reported sensor
failures after a connection check, with four garbled serial rows excluded.
**Earlier work (7 Nov): T08 recheck of the newly soldered/taped assembly**, requested by
Joseph on 7 November before advancing to the ESP-Drone bench. See the
[assembly recheck plan](../hardware/HW123_ASSEMBLY_RECHECK_2026-11-07.md).
The mounting change is user-reported; Joseph corrected the module name to GY-87
with MPU6050, with magnetometer/BMP functions to remain unused. Wiring is reported
unchanged except INT19 is unsoldered (not needed for the standalone test).
Chip readback and same-vs-replacement provenance remain unresolved. Reconnecting
USB restored CP2102 detection; E14 startup found no sensor ACK at 0x68/0x69.
E15's three address scans then found no responding devices anywhere in 0x08..0x77.
Reported module 3V3/SDA/SCL voltages are 3.22 V each. All four unpowered end-to-end
connections reportedly read zero, matching the probe baseline. SDA–SCL reads
about 4.52 kΩ; SDA/SCL to 3V3 show overrange on the requested 20 kΩ range.
Actual board/joint photographs are next, before stationary, six-face
and return checks. The [T09 software integration](../../esp-drone/docs/kubit-hw123-integration.md)
is built and verified, not flashed. Existing readings remain provisional; neither
the mounting change nor software builds establish accuracy/flight acceptance.

Motor assembly, combined power, app compatibility, flight, lessons and customer
validation remain open. In parallel, prioritize actual stock/delivery checks,
battery-arrangement evidence, beginner-tester recruitment and build-post records.

## How to maintain this record

- **Done:** evidence supports the stated scope. **Reported done:** user confirmation
  exists, supporting details still pending. **In progress:** part complete.
  **Next:** ready to execute. **Pending:** not complete. **Blocked:** a named unmet
  dependency prevents progress. **Superseded:** replaced decision kept as history.
- Each row retains its ID, owner, dependency, evidence, next action and target.
  For pending work, the completion column states the evidence needed to close it.
- Add dates and evidence when status changes; do not overwrite raw logs or dated
  history. Link detailed procedures rather than duplicating them in every summary.
- No overall completion percentage: component selection and flight acceptance
  represent very different amounts of work.
- Selected/quoted is not purchased/received; a draft is not published/submitted;
  a build is not a hardware test. Unknown is not failure or completion.
- Joseph owns engineering/sourcing, Precious frame/lessons, Victory outreach/research.
  Assistant supports coding, analysis and documentation; Team means all three.
- Targets are planning dates, not authorization to skip prerequisites. “Unscheduled”
  means no exact date established. Preserve upstream credit and distinguish Kubit
  tests from upstream S2/P4/S31 history.

## Completed work ledger

Evidence IDs resolve in the [index](PROJECT_EVIDENCE.md). Dates are when recorded,
not inferred payment/delivery dates. “Done” in this ledger applies only to the
activity named, not downstream validation.

| ID | Work completed | Status | Date | Evidence / limit |
| --- | --- | --- | --- | --- |
| D01 | Defined microdrone kit, guided learning, audience and provisional price | Done | 16–23 Oct | C01, C04; makers/enthusiasts/clubs; price not finalized |
| D02 | Assigned team roles | Done | 18 Oct | C01; Joseph, Precious, Victory |
| D03 | Registered and received Approved Builder confirmation | Done | 17–25 Oct | C02, C05 user-supplied registration/email |
| D04 | Settled participation eligibility with organiser | Reported done | 18 Oct | C01; do not reopen as an eligibility blocker |
| D05 | Secured Glory's agreement to test | Reported done | 17–18 Oct | C01; no committed purchase |
| D06 | Prepared build plans, BOM, procurement and application drafts | Done | 18 Oct–1 Nov | C01, C03, E11; submission varies |
| D07 | Established Forge page and supplied survey link | Done | 25–31 Oct | C05; current responses not verified |
| D08 | Prepared launch, Week 1 and feature-response posts | Done | 25–31 Oct | C05; collect actual published URLs separately |
| D09 | Compared motor-driving and reusable firmware approaches | Done | Oct / 31 Oct | Related research, C06; designs still need tests |
| D10 | Selected classic ESP32, ESP-Drone and existing phone apps | Done | 31 Oct | C06; design choice, not app acceptance |
| D11 | Selected AO3400, 8520/45 mm and provisional battery/power parts | Done | 31 Oct–1 Nov | E11; no inferred purchase |
| D12 | Reviewed passive components; removed separate PCB/adapter purchases | Done | 1 Nov | C07, E11; mounting unresolved |
| D13 | Recorded partial purchase and per-kit costs | Done | 1 Nov | E11; ₦51,626.31 / ₦25,973.92, both incomplete |
| D14 | Installed/verified ESP-IDF v5.5 and shortcut | Done | 31 Oct | C08; dependencies and sample build |
| D15 | Repaired cfclient compatibility and confirmed launch | Done | 31 Oct | C08 user confirmation; no drone link test |
| D16 | Built/archived earlier S3 diagnostic | Done | 31 Oct | E10 |
| D17 | Built classic ESP32 portable diagnostic | Done | 31 Oct | E10; outputs disabled |
| D18 | Organized workspace and preserved originals | Done | 2 Nov | E09 |
| D19 | Identified ESP32 rev v3.1, 4 MB flash, CP2102 | Done | 2 Nov | E01; exact vendor board revision/input still relevant |
| D20 | Investigated clock warning; subsequent checks supported 40 MHz | Done | 2 Nov | E01; original anomalous estimate unexplained |
| D21 | Built/flashed standalone diagnostic; ESP32-only startup checked | Done | 2 Nov | E01 |
| D22 | Detected HW-123 at 0x68 / WHO_AM_I 0x68 | Done | 2 Nov | E01 |
| D23 | Checked response on all accelerometer and gyro axes | Done | 2 Nov | E01; not accuracy acceptance |
| D24 | Estimated initial offsets/scales and identified gyro bias | Done | 2 Nov | Calibration notes; provisional analysis |
| D25 | Implemented isolated attitude bench and checked builds/host scenarios | Done | 2 Nov | E02 |
| D26 | Verified interrupt sampling, gyro calibration and Mahony on hardware | Done | 2 Nov | E02 |
| D27 | Identified intermittent 400 kHz / 1 kHz transaction errors | Done | 2–3 Nov | E02; finding, not resolved flight-rate reliability |
| D28 | Checked idle levels, meter battery and ~2.2 kΩ resistors | Done | 3–4 Nov | C08; extra pull-ups not added |
| D29 | Added coordinated 100 kHz / 100 Hz mode and read counters | Done | 4 Nov | E02; separate no-radio bench |
| D30 | Passed five-minute slow static read-error check | Done | 4 Nov | E03; 31,585/0, one garbled text line |
| D31 | Demonstrated tilt/return; observed orientation-dependent magnitude | Done | 4 Nov | E04 |
| D32 | Identified movement-associated all-zero output episodes | Done | 4 Nov | E05; deliberate resets, cause not isolated |
| D33 | Passed connection/jumper-movement regression capture | Done | 5 Nov | E06; 1,236 rows, exact repair still unrecorded |
| D34 | Collected usable replacement six-position capture | Done | 5 Nov | E07; 788 readable rows, two excluded lines |
| D35 | Calculated and documented per-axis candidate | Done | 5 Nov | E07; noisy +Z, fitting check only |
| D36 | Implemented and built bench correction/invalid-payload detection | Done | 5 Nov | E08; host checks passed, no flash or independent validation |
| D37 | Flashed correction diagnostic and analysed fresh trial captures | Done | 5 Nov | E12; six-face means improved; T08 inconclusive because +Z/−X were hand steadied |
| D38 | Prepared opt-in ESP-Drone HW-123 correction experiment | Done | 5 Nov | E13; candidate and regression builds/host checks passed; no flash or physical range/rate acceptance |
| D39 | Built bounded one-motor GPIO25 bench firmware (200 ms `t`, 2 s `l`, `s` stop) and wiring diagram | Done | 10–11 Nov | E32, C11; build passed; separate image, no sensor/flight code |
| D40 | Found faulty first AO3400 and replaced it; replacement held motor off during reset | Reported done | 11 Nov | E32, C11; first device 30.9 Ω gate–source and spun during reset; replacement G–S resistance not recorded |
| D41 | Ran 200 ms and 2 s motor runs on the replacement AO3400 | Reported done | 11 Nov | E32; user report; no supply current, current limit or temperature recorded |
| D42 | Built Milestone 1 demo firmware (sensor stream + capped PWM) and ran PWM demo | Reported done | 11 Nov | E33; build passed; user reports demo worked; accelerometer correction still a candidate |
| D43 | Submitted Milestone 1 (late window) | Reported done | By 11 Nov | E33; user report; X post link and screenshot recorded 23 Nov in E47 (video link not recorded) |
| D44 | Created parametric frame CAD prototype (OpenSCAD, five STLs, checks, mass tool) | Superseded | 12 Nov | E34, C12; digital checks only; unprinted, unverified. Superseded 13 Nov by D45; folder renamed `cad/codex-prototype-superseded/` |
| D45 | Created clean-start parametric frame `cad/kubit-frame/` (frame, motor-fit coupon, foot STLs; check and build tools) | Done | 13 Nov | E35; digital checks only; preliminary on provisional dimensions; unprinted |
| D46 | Added ESP-Drone four-motor bench profile (`sdkconfig.defaults.kubit-motor-bench`: ESPLANE_V1 path, M1–M4 GPIO19/4/13/32, HW-123 21/22/23, LEDs GPIO2, 4 MB flash) and `KUBIT_MOTOR_BENCH` safety layer (30 % duty cap, 5 s run cap, serial `s` latch-off, motor beeps disabled) | Done | 13 Nov | E36; build and regression builds/host test passed; not flashed; only GPIO25 has run hardware; no link, stop or motor result Pin list superseded 14 Nov by M1 13 / M2 32 / M3 19 / M4 4 (USB forward), see D47. |
| D47 | Re-pinned ESP-Drone motor bench for USB-forward mounting (M1 GPIO13, M2 32, M3 19, M4 4); fixed the sound self-test that blocked `systemStart()` when no buzzer is fitted (`system.c`) | Done | 14 Nov | E37; build and flash by user; cfclient connection and serial `s` user-reported; no motor run in this step |
| D48 | Built, and flashed with user approval, a standalone four-motor GPIO bench image (`bench-tests/esp32-four-motor`) | Done | 14 Nov | E38; M3 AO3400 smoked during the first pulse (user: reversed flyback diode; bare cell, no fuse); gate-to-GPIO read 0 Ω on all four channels |
| D49 | Repaired the four-motor bench (replaced M3 AO3400, corrected M3 diode, cleared solder bridges); all four motors respond | Reported done | 15–16 Nov | E39; user report only, no capture; gate resistors, fuse, other diodes not reported |
| D50 | Ran all four motors on the ESP-Drone motor-bench image via `tools/kubit_motor_test.py` (16000, 2 s, props off) | Reported done | 16 Nov | E40; user-pasted log; no current or temperature |
| D51 | Observed the setpoint-loss watchdog stop outputs about 2.06 s after the last setpoint (`tools/kubit_link_timeout_test.py`, third script version) | Reported done | 16 Nov | E41; one run; log-derived from user-pasted output; earlier runs were log-stream gaps; unexplained reset-like monitor lines; `--fuse-fitted` is a self-assertion |
| D52 | Observed the 5 s run cap latch off a 7 s request on M1 | Reported done | 16 Nov | E42; one motor, hand-timed 5.5–6.5 s |
| D53 | User reports all four spin directions as expected on the ESP-Drone image (M1/M3 CCW, M2/M4 CW, 8000 for 2 s) | Reported done | 16 Nov | E43; not itemised per motor; props off; no load |

## Task register

All targets are in 2026. T09 software preparation may proceed provisionally while
T08 is deferred, as authorized by Joseph on 5 November. Calibration acceptance,
range/rate hardware tests and validated hardware/power still precede integrated
flight. T10 is per delivered module. Sourcing, documentation, lessons and outreach
can proceed independently where their listed dependencies allow it.

| ID | Task | Status | Owner | Dependency | Completion evidence / current result | Next action | Target |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | Master tracker and evidence index | Done | Assistant | History review | This tracker, index and six preserved captures | Maintain on each result | 5 Nov |
| T02 | Synchronize stale active summaries | Done | Assistant | T01 | README, handoff and bench updates | Keep current status linked here | 5 Nov |
| T03 | Record stable wiring and exact repair | In progress | Joseph | E06, E12 | Earlier connection capture passed; new attempt had five NACK/read failures, retry clean after reported check/reseat; exact cause unknown | Record specific repair if isolated; retain failure history | Next session |
| T04 | Replacement six-position raw capture | Done | Joseph | Stable connection | E07: 788 readable rows, all faces | Preserve capture unchanged | 5 Nov |
| T05 | Calculate calibration candidate | Done | Assistant | T04 | E07 report; offsets/scales provisional | Validate on fresh data | 5 Nov |
| T06 | Invalid-reading detection and flight-path fault handling | In progress | Joseph + Assistant | E05 | Standalone exact-zero detection tested (E08); flight path unvalidated | Verify faults in flight integration with T31 | Before flight |
| T07 | Bench raw/corrected acceleration implementation | Done | Assistant | T05 | E08 host tests + IDF build; E12 flashed and running | Retain installed candidate for T08 | 5 Nov |
| T08 | Independent six-pose and return-to-start validation | In progress | Joseph + Assistant | T07, responding sensor | E12 inconclusive; E14/E15 GY-87 no ACK; original HW-123 restored, E16 identification passed; E17–E22 all directions observed, hands-free flat return agrees; edges hand-supported, stationary acceptance deferred | Retain original-unit candidate provisionally; repeat supported edge validation when fixture is available | Current session |
| T09 | ESP-Drone range/normalization and flight-rate validation | In progress | Joseph + Assistant | Existing candidate for provisional software; T08 and range/rate hardware checks for acceptance | E13 software passed; INT23 slow/fast static ±16 g bench now captured, zero failed/invalid reads; fast ~989.6 serviced reads/s; full cross-range/dynamic acceptance pending | E30 manual roll/pitch tilt/return and E31 three-start check complete; verify supported cross-range faces and dynamic accuracy; retain deferred checks | Before motors integrated with control |
| T10 | Test/calibrate delivered GY-521 modules | Pending | Joseph | Modules received | Required: identity, power, axes, reliability, own calibration | Repeat bring-up per module | On arrival |
| T11 | Reconcile actual inventory/orders/receipts | Pending | Joseph | Current stock/order records | Required: owned/ordered/received quantities and delivery dates | Check all BOM groups; do not assume planned second board arrived | Before 8 Nov review |
| T12 | Confirm exact delivered parts | Pending | Joseph | T11 | Required: motor type, AO3400 variant, diode/boost/connector details | Inspect markings, pinouts and supplier specs | Before assembly |
| T13 | Complete quotes and landed budget | Pending | Joseph + Victory | T11–T12 | Required: parts, shipping, tax, labour, printing; separate cash/unit costs | Fill BOM blanks with dated quotes | Before final pricing |
| T14 | Resolve supported/insulated AO3400 mounting | Pending | Joseph | T12 | Required: assembly method, insulation, strain relief, thermal test plan | Develop one-channel mounting | Before T20 |
| T15 | Final schematic, GPIOs, grounds and disconnect | In progress | Joseph | T12–T14 | Pin map recorded in `esp-drone/docs/kubit-motor-bench.md`; per-channel net list added 18 Nov as intended-not-inspected; no schematic exists; fuse, 150 Ω gates and diode orientation unconfirmed (E38, E39) | Inspect and record each channel, then draw the four-channel schematic | Before motor power |
| T16 | Verify DevKit input and boost under load | Pending | Joseph | Power hardware | Required: input/output, Wi-Fi load stability, temperature/reset record | Confirm board supply path then test | Before integration |
| T17 | Record organiser battery-arrangement ruling | Pending | Joseph | Exact proposed arrangement | Required: written ruling or approved alternative | Resolve separately from settled participation eligibility | Before affected demo |
| T18 | Charger, adapter and protection compatibility | Pending | Joseph | T12, T17 | Required: mode/polarity, charge endpoint and cutoff behaviour | Verify selected 4.20 V arrangement | Before battery use in demo |
| T19 | Battery monitoring and low-voltage behaviour | Pending | Joseph + Assistant | T15–T18 | Required: calibrated ADC and measured response | Integrate divider and thresholds from verified hardware | Before flight |
| T20 | Assemble and inspect one driver channel | In progress | Joseph | T12, T14, T15 | Bench channel assembled and running (E32); faulty first AO3400 replaced. Four channels now respond (E39) and run on ESP-Drone (E40), props off, user-reported. Formal joint/continuity/insulation inspection not recorded; M3 AO3400 burnt 14 Nov (reversed diode, per user) and replaced (E38); user reports diode orientation done and fuse/resistor checks discarded (E46) | Settle mounting with T14 | Aim 8 Nov (slipped) |
| T21 | Boot/reset/disarm/fault off-state | In progress | Joseph | T20 | Replacement AO3400 on GPIO25 kept the motor off during reset (reported, E32). User reports all motors stay off during reset on the four pins (E46; not captured, no count). Serial `s` (E37, E39, E40), 5 s run cap (E42) and setpoint watchdog (E41) each observed once as software stops, props off; boot, disarm, sensor-fault and driver-fault off-states not recorded | Optional: capture a reset/boot off-state check; record disarm and fault off-states | Aim 8 Nov (slipped) |
| T22 | One-channel PWM/current/temperature | In progress | Joseph | T21 | 200 ms, 2 s and PWM runs reported working on GPIO25 (E32/E33); four motors ran at 16000 and 8000 for 2 s on ESP-Drone, props off (E40/E43). No current, supply droop or temperature measured on any channel | Measure startup/running current and driver/motor heating on one channel, then all four, with a current-limited supply | Next session |
| T23 | Loaded propulsion current/thrust | Pending | Joseph | T22, secured fixture | Required: actual matched props, measured load and limits | Set part-based limits before loaded testing | Before T29 |
| T24 | Four-channel assembly/order/direction | In progress | Joseph | One-channel acceptance | All four channels respond (E39) and run on ESP-Drone (E40); directions reported as expected (E39, E43; not itemised per motor). M3 AO3400 replaced and diode corrected 15 Nov; diode orientation reported done by user (E46; inferred from operation, not inspected per channel); fuse and gate-resistor checks discarded by user (E46), not passed; no per-channel inspection record | Itemised direction check | Aim 22 Nov |
| T25 | Combined power/load/interference | Pending | Joseph | T16–T24 | Required: droop, heating, trips, resets and IMU noise record | Test all channels together | Aim 22 Nov |
| T26 | Frame dimensions and mass budget | In progress | Precious + Joseph | Actual part measurements | Required: fit, prop clearance and mass budget | Model-estimated budget in E35 (AUW ≈ 53 g, provisional masses; ≈ 26 g thrust per motor needed for 2:1). Take the measurement list in the kubit-frame README; weigh all parts | Before print |
| T27 | CAD, print and mechanical inspection | In progress | Precious | T26 | Preliminary clean-start CAD and STLs exist (E35; E34 superseded); nothing printed | Print `kubit-frame` motor-fit coupon first, set `motor_fit_clearance`, then frame; record fit/stiffness | Aim 22 Nov |
| T28 | Mount, weigh and balance assembly | Pending | Precious + Joseph | T25, T27 | Required: strain relief, sensor orientation, mass/CG record | Assemble validated components | Aim 22 Nov |
| T29 | Thrust versus assembled mass check | Pending | Joseph | T23, T28 | Required: measured margin supporting flight attempt | Compare real thrust and weight | Before flight |
| T30 | Actual flight configuration | Pending | Joseph + Assistant | T09/T10, validated hardware | Required: sensor axes, motor map/PWM, battery and unused peripheral settings | Configure for actual airframe | Before T31 |
| T31 | Arming and fault-stop validation | In progress | Joseph + Assistant | T30 | Serial stop, 5 s run cap and the about 2 s setpoint watchdog each observed once, props off, user-reported (E40–E42). Sensor-fault and driver-fault stops not tested; phone-app link-loss stop reported working with the phone-bench image (E44/E45, user-reported); the test script's `--fuse-fitted` flag is only a self-assertion | Repeat each stop several times; test fault and reset stops; keep props off | Before flight |
| T32 | Android installation and control | In progress | Joseph | Communication firmware, phone | Required: install route/version, connection, commands, telemetry. 21 Nov: user reports a phone joined the SoftAP, connected, saw attitude change, changed control values and saw link-loss zeroing, motor supply and props off (E44); phone is an Android S22+ (user, 21 Nov); app name/version and OS version not recorded. 22 Nov: user reports phone control of all four motors works on the phone-bench image (E45) | Record app/version. Phone control with motor supply on reported working 22 Nov (E45, user-reported, no capture) | Route by 8 Nov; integrated by 22 Nov |
| T33 | iOS installation and control | Pending | Joseph | Communication firmware, iOS device | Required: independent iOS install and command results | Record route and test actual phone | Route by 8 Nov; integrated by 22 Nov |
| T34 | cfclient telemetry and tuning access | In progress | Joseph | Communication firmware | cfclient launch done (D15); user reports cfclient connects and shows values after the 14 Nov self-test fix (E37), not captured; telemetry, log and parameter access verified only through the 16 Nov motor test scripts (E40–E42, user-pasted) | Capture a connection log; test telemetry/log/parameter access deliberately | Before tuning |
| T35 | Assembled motor-on sensing/link regression | Pending | Joseph | T25–T34 | Required: no unacceptable resets, sample faults or link problems under load | Repeat sensor/link checks | Before stabilization |
| T36 | Correction direction and restrained stabilization | Pending | Joseph | T29, T31, T35 | Required: correct motor response and controlled restrained tests | Verify directions then tune incrementally | Aim 22 Nov |
| T37 | Controlled manual flight | Pending | Joseph | T36 accepted | Required: flight video/log, configuration, battery and faults | Attempt only after gates pass | By 6 Dec if achievable |
| T38 | Repeatability and accepted configuration | Pending | Joseph | T37 | Required: repeat flights, resolved faults, versioned settings | Fix and repeat affected tests | By 6 Dec |
| T39 | Lessons from validated engineering | Pending | Precious + Joseph | Validated steps | Required: setup, sensors, calibration, motors, integration, flight lessons | Draft sensor lesson now | First lesson 8 Nov; final 6 Dec |
| T40 | Learner assembly and troubleshooting | Pending | Precious | Validated assembly | Required: diagrams, steps, quick-start and fault guide | Turn test records into learner instructions | Initial 22 Nov |
| T41 | Stable lesson/software access and QR | Pending | Precious + Joseph | T39–T40 | Required: reachable versioned content and working links | Select delivery location and verify links | By 6 Dec |
| T42 | Beginner recruitment and Glory scheduling | Pending | Victory | Tester availability | Glory agreed; beginner/session dates unconfirmed | Arrange both sessions | Before 22 Nov |
| T43 | Observe expert/beginner tests | Pending | Team | T42, usable prototype/lessons | Required: observed friction, assistance, feedback and buying response | Run and document sessions | Aim 22 Nov |
| T44 | Revise and retest kit/lessons | Pending | Team | T43 | Required: changes tied to feedback and retest evidence | Prioritize actual issues | By 6 Dec |
| T45 | Survey/page demand analysis | Pending | Victory | Actual responses | Links exist; response analysis absent | Collect dated evidence without public personal data | Ongoing |
| T46 | Sold-kit contents, charger and margin | Pending | Joseph + Victory | T13, feedback | Required: final contents, complete costs, price/margin | Resolve charger inclusion and affordability | By 6 Dec |
| T47 | Packaging, support and per-unit acceptance | Pending | Team | Accepted design | Required: packaging, repair info and repeatable acceptance checklist | Define customer delivery procedure | By 6 Dec |
| T48 | Fifty-unit production estimate | Pending | Team | T13, T47, measured labour | Required: supply alternatives, assembly time/yield/test costing | Estimate scale-up; not a purchase order | By 6 Dec |
| T49 | Pin versions and reproducible setup | Pending | Joseph + Assistant | Accepted release | Current defaults exist; complete release/source handoff pending | Preserve configs, commits and build/install steps | Before distribution |
| T50 | Distribution requirements and notices/source | Pending | Joseph | Chosen firmware/app revisions | Required: applicable licenses/notices/source/install material | Review exact versions and package obligations | Before distribution |
| T51 | Verify qualifying purchase evidence | Pending | Joseph | Receipts/registration email | Over ₦25k prior purchases reported; qualifying amount unverified | Reconcile receipts against elapsed deadline | Deadline was 1 Nov; verify now |
| T52 | Weekly and milestone post register | Pending | Victory | Actual published links | Drafts done; publication register absent | Collect URLs/date/evidence for each build week | Ongoing |
| T53 | Milestone 1 report | Reported done | Team | Actual bench evidence | User reports late-window submission by 11 Nov (E33); X post link and screenshot added 23 Nov (E47); video link not recorded | Add video link if one exists | 8 Nov (submitted late) |
| T54 | Milestone 2 prototype/buyer report | Reported done (late) | Team | Engineering and T43 | Required: prototype demonstration and buyer response. 22 Nov: phone control of four motors user-reported (E45); [submission draft](MILESTONE_2_SUBMISSION_DRAFT.md) prepared, not posted or submitted; no buyer evidence recorded | Team posts, records video, gets buyer reply, submits | 22 Nov |
| T55 | Final documentation and demo pack | Pending | Team | Design/tests/costs/feedback | Required: schematic, BOM, source, lessons, logs, buyer evidence, video | Assemble reproducible pack | Before 6 Dec |
| T56 | Submit and preserve receipt | Pending | Joseph | T55 | Required: submission confirmation | Check pack then submit through authorised route | 6 Dec |
| T57 | Live finalist verification | Pending | Team | Selection for final | Required if selected: repeatable live demonstration | Prepare accepted configuration and evidence | Conditional; final 19 Dec |
| T58 | Cowrywise submission status | Pending | Joseph | Application record | Draft exists, no confirmed submission | Confirm outcome; do not assume late submission route | Unscheduled |
| T59 | Team/prize agreement status | Pending | Team | Team confirmation | Discussed, no completion evidence | Confirm whether agreement exists | Unscheduled |

## Milestone and acceptance rules

8 November: report achieved sensing/power work and whether the planned single
motor channel/app route/first lesson are complete. Do not call the entire planned
milestone passed merely because sensor power-on works. 22 November: integrated
prototype and buyer check. 6 December: final pack and honest remaining limitations.
The [official rules](https://forge.microscale.net/build-nigeria/rules) also require
progress in at least four build weeks plus both milestone posts. No posts,
submissions, orders or messages are sent automatically by this tracker.

T08 acceptance uses fresh supported poses and per-face raw/corrected statistics,
not the source fitting data. Connection faults return it to diagnosis. Ambiguous
noise returns it to a better-supported capture. Bench improvement does not certify
flight accuracy. Refer to the [full procedure](../hardware/HW123_CORRECTION_TRIAL.md).

## Risks to Milestone 2 (22 November)

- Props-on gates (23 Nov, E46): diode orientation and reset off-state reported done by the user (inferred/not captured); fuse and gate-resistor checks discarded by the user, not passed, so no overcurrent protection is confirmed; current/temperature and the other fault stops remain open (T20–T25, T31).
- The frame is unprinted and its dimensions are provisional (T26/T27); it still assumes USB at the rear.
- Phone-app link reported working on 21 Nov with outputs inhibited (E44); Android S22+, app version unrecorded; motor-powered phone control reported working on 22 Nov with the phone-bench image (E45, user-reported, no capture).
- Beginner and Glory tester sessions are unscheduled (T42/T43); the buyer check is part of the milestone.
- Evidence for the 14–16 Nov motor results is user-reported or user-pasted text, with no saved capture; add dated captures where possible.
- Orders and deliveries since 7 Nov (adapter PCBs, diodes, protected power, GY-521 modules) are unverified (T11/T12).

## Decisions and boundaries

| Decision | Status | Date / rationale |
| --- | --- | --- |
| Classic ESP32; HW-123 now, GY-521 planned; existing Android/iOS apps | Active | 31 Oct–2 Nov; GY-521 acceptance is separate |
| ESP-IDF v5.5; use existing ESP-Drone calibration/fusion | Active | Bench validated; final range/rate/airframe integration remains |
| S3 as selected flight controller | Superseded | 31 Oct; owned inventory and diagnostic archive retained |
| IRLB8721 as selected driver | Superseded | 31 Oct; AO3400 chosen, still requires mounting/thermal validation |
| Custom browser controller | Superseded for v1 | 31 Oct; existing phone apps selected |
| Separate carrier/protoboard/SOT-23 adapter purchases | Superseded | 1 Nov; assembled functional modules retained |
| Automatic altitude/position hold | Outside v1 | Current MPU6050-only plan targets stabilized manual flight |
| Propeller guards / extra discretionary spares | Excluded from current baseline | Earlier user choice; required seller lot sizes remain budgeted |
| BETAFPV 550 mAh LiHV operated at 4.20 V; provisional protection/boost | Selected, unvalidated | Battery ruling, actual power/charging tests still pending |
| November 2/4 calibration estimates | Historical candidates | November 5 candidate now used only in standalone trial; not flight defaults |
| Motor pins M1 GPIO13, M2 32, M3 19, M4 4 with board USB forward | Active | 14 Nov; supersedes the 13 Nov 19/4/13/32 layout and the GPIO25 bench channel. `cad/kubit-frame` still has USB at the rear and needs flipping |
| SOT-23-to-DIP adapter PCBs for the AO3400s | Reported ordered, unverified | 13 Nov user report; reverses the 1 Nov "adapter purchases removed" decision (kept above as history). Delivery and fit not recorded |
| Fuse (about 1–1.5 A) and switch in the battery lead, 150 Ω gate resistors checked before any powered run | Discarded by user 23 Nov (E46); not passed, never confirmed fitted | Earlier: required after the M3 failure (E38). User says the M3 failure was the reversed diode only. See `bench-tests/esp32-four-motor/README.md` |

## Change log

Order: entries through 13 Nov are oldest-first; from the 16 Nov entries down to the 13 Nov motor-profile entries they are newest-first. New entries go at the top of that newest-first group.

- **23 Nov — records reconciled:** consolidated status block; T20/T21/T24/T31/T32 rows, risks list and constraints table updated for E45–E47; README, handoff, motor-bench doc and four-motor README synced; E33 note on the prop-on M1 demo; thrust-ramp draft noted. No new hardware result, so no E-number. Old status blocks kept as "Earlier".
- **23 Nov — both milestone submissions late (E47, user-reported):** Milestone 1 and 2 recorded as submitted late; M2 "submitted 22 Nov" superseded (posts timestamped about 00:03 on 23 Nov). Microscale's decision not recorded. Aim to submit the 6 Dec final pack well before its deadline.
- **23 Nov — Milestone 2 submitted per user (E47):** T54 set to Reported done. No receipt, post/video links or submitted text recorded; add them to E47 when available.
- **23 Nov — gate status per user (E46):** diode orientation and reset off-state recorded as user-reported done (no inspection or capture); fuse and gate-resistor checks recorded as discarded by the user, not passed. `CLAUDE.md` hardware rules not changed. Current/temperature, remaining fault stops and loaded propulsion still open.
- **22 Nov — phone control of four motors (E45, user-reported):** diagnosed why the phone could not drive motors (image boots disarmed; apps never arm), added `CONFIG_KUBIT_PHONE_BENCH`, flashed `build-kubit-phone-bench` to /dev/ttyUSB0 with user approval. User then reported phone control works. Firmware not yet committed in `esp-drone`; regression build/host test not completed; props state, current and thrust unrecorded.
- **22 Nov — Milestone 2 submission draft prepared:** [draft](MILESTONE_2_SUBMISSION_DRAFT.md) holds three lines, missing-items statement, post text, video shot list and buyer-message template. No new hardware result, so no E-number. Nothing posted or submitted; buyer evidence still absent (T42/T43 Pending).
- **21 Nov — phone-app link works with outputs inhibited (E44, user-reported):** reflashed
  `build-kubit-motor-bench` (esp-drone 2e7edf4) to `/dev/ttyUSB0` at the user's approval;
  the 460800 baud attempt failed before writing, 115200 baud succeeded and hashes verified.
  The user then reported ESP-DRONE appeared, a phone connected, and all steps worked: attitude
  readout, control values, and thrust zeroing on link loss. Motor supply and props off. Phone
  is an Android S22+ (user, later message); app version and measured timings not recorded; T33 (iOS) untested. Still not a flight configuration; propeller,
  current, fuse and other gates unchanged.
- **18 Nov — repository audit and documentation sync** ([audit report](REPOSITORY_AUDIT_2026-11-18.md)): no new hardware result, so no new E-number. Added the 18 Nov status block, ledger rows D47–D53, task-register updates (T15, T20–T22, T24, T31, T34), decisions, a Milestone 2 risk list, and a four-channel net list marked as intended-not-inspected in `esp-drone/docs/kubit-motor-bench.md`. Superseded-notice banners were added to older hardware and procurement notes. The workspace had been put under Git on 17 Nov ([record](../../GIT_HISTORY_RECOVERY.md)); `esp-drone/` is a submodule on `kubit/main`.

- **5 Nov — reconciliation:** reviewed project chats and local evidence; corrected
  stale “no runtime test” and “five-minute test pending” summaries. Captures E03–E07
  preserved with provenance. T04/T05 complete; connection test complete, cause unknown.
- **5 Nov — implementation:** T01/T02/T07 complete; standalone part of T06 complete.
  T08 is next. Host regression and IDF build passed; no flash/hardware acceptance.
- **5 Nov — physical correction trial:** candidate flashed, two captures preserved
  as E12. First stopped after five I2C failures; second recorded all six directions
  without reported sensor failures. Means improved, but Joseph confirmed hand
  steadying of +Z/−X, including the repeat. T08 remains in progress/inconclusive;
  hands-free checks deferred at Joseph's request. Helpers, statistics and next
  steps saved; ESP-Drone integration remains pending.
- **5 Nov — provisional progression:** Joseph authorized moving forward using
  existing readings while hands-free support is unavailable. T09 software work
  proceeds in an opt-in bench configuration; T08 stays inconclusive/deferred and
  range/rate hardware acceptance remains open.
- **5 Nov — T09 software verification:** E13 records candidate, original bench and
  portable Wi-Fi build success; focused host checks passed. Candidate ELF excludes
  motor/PWM/controller/stabilizer initialization and scalar-normalization state.
  No new flash or hardware acceptance; dedicated candidate image is ready for a
  later bench session.
- **7 Nov — assembly recheck requested:** Joseph reports direct soldering and
  double-sided-tape mounting of the sensor to ESP32. He requested renewed
  connection and calibration verification before the next phase. T08 recheck
  is current; module/wiring confirmation and fresh capture are pending. T09's
  completed software work is retained.
- **7 Nov — module clarification:** Joseph identifies the assembly's module as
  GY-97 and requests leaving magnetometer/BMP functions unused. Same-vs-replacement
  provenance and chip identity remain unconfirmed. USB-only connection is reported,
  but host USB/serial enumeration detects no ESP32. No new flash or sensor test.
- **7 Nov — corrected module name/wiring:** Joseph clarifies GY-87 with MPU6050,
  superseding “GY-97”; existing wiring retained except INT19 is unsoldered. The
  standalone polling test can proceed without INT once USB detection is restored.
  The later ESP-Drone attitude bench needs INT19. Raw measurements will be used
  until module provenance and calibration applicability are resolved.
- **7 Nov — startup result (E14):** USB reconnection restored the serial port.
  Existing standalone firmware booted but neither 0x68 nor 0x69 acknowledged;
  no identity or motion samples obtained. Recording stopped, no flash performed.
  Power-pin/joint/main-bus checks are next; missing INT19 is not the cause in
  this polling diagnostic.
- **7 Nov — wiring clarification:** Joseph confirms ESP32 3V3 connects to the
  GY-87's 3V3 pin, and main SDA/SCL are correctly soldered. Module-side supply
  and idle SDA/SCL DC-voltage measurements are requested; results pending.
- **7 Nov — measured idle voltages:** Joseph reports 3.22 V from each of module
  3V3/SDA/SCL to module ground. Header power/high idle levels are supported;
  continuity and dynamic communication are not yet established. Preparing a
  separate address/identity scan without configuring the extra sensors.
- **7 Nov — address scan (E15):** identification-only firmware built/flashed;
  three scans each returned 0 ACK, 112 no-ACK, 0 transport errors. No identity
  or motion data. Board now runs the finite scanner; motion firmware remains
  preserved for restoration after diagnosis. Unpowered end-to-end connection
  resistances requested; results pending.
- **7 Nov — reported continuity:** probes touching and all four end-to-end
  connections read zero. This supports continuity but does not exclude bridges
  between nets. Requested unpowered SDA–SCL, SDA–3V3 and SCL–3V3 resistance
  readings on the 20 kΩ range; results pending.

- **7 Nov — cross-pin resistance:** Joseph reports SDA–SCL `4.52` on the
  requested 20 kΩ range, and unchanged `1` for both SDA–3V3 and SCL–3V3.
  Interpreted as about 4.52 kΩ and overrange respectively; no direct short is
  indicated across these pairs. Requested photographs of the actual board and
  joints before identifying further measurement points. Sensor remains unresponsive.

- **7 Nov — original HW-123 restored:** Joseph replaced GY-87 with the original
  HW-123, soldered/glued to ESP32. E16 passed three address/identity scans.
  Original correction-trial firmware flashed with hashes verified; hands-free
  component-up baseline underway with USB only. GY-87 cause unresolved.

- **7 Nov — additional face-down repeat:** user confirmed hands-free. E17
  separate capture after intentional reset: 149 selected readings, corrected
  magnitude 1.002384 g, SD 0.001956 g, no reported sensor faults. Earlier recorder
  had ended without an end marker; cause unknown. New capture closed normally.
  Four edge poses and continuous return validation remain pending.

- **7 Nov — reported header up (E18):** 149 selected readings, measured −X,
  corrected mean 1.003217 g, magnitude SD 0.001937 g; no reported sensor faults.
  Gyro/axis variability remains above flat baseline. Capture closed normally;
  header down next, then remaining sides and continuous return check.

- **7 Nov — support clarification:** Joseph confirmed only E18 header-edge
  recording was hand-supported; earlier flat up/down captures were hands-free.
  E18 metadata corrected without changing raw logs or numerical results. No
  stationary edge acceptance; remaining edges can be hand-supported functional
  checks, with stationary calibration validation deferred.

- **7 Nov — header-down restart (E19):** initial window contained -X and
  repositioning; user requested restart. New 52000–82000 ms window captured +X,
  149 readings, corrected mean 0.998745 g, SD 0.001685 g. No reported sensor
  faults; one malformed sample excluded. Hand-supported functional result only.
  Recorder stopped; two side edges and continuous flat return remain pending.

- **7 Nov — first remaining side (E20):** hand-supported +Y, 149 selected
  readings, corrected mean 1.004012 g, SD 0.001535 g. No reported sensor faults;
  two malformed rows outside window excluded. Recorder stopped; opposite −Y
  and continuous flat return remain pending.

- **7 Nov — continuous flat return (E22):** 1001 parseable readings, no reported
  sensor faults/malformed samples or application restart between windows.
  Corrected mean 1.002385→1.002205 g; mean-vector angle 0.073542°. Recorder
  stopped; available-support recheck complete. Stationary edges deferred; next
  provisional T09 hardware bench requires INT19 confirmation/connection.

- **7 Nov — interrupt pin choice:** Joseph selected GPIO23 instead of GPIO19
  for soldering convenience. Candidate defaults/saved config updated, bench
  guard accepts 19/23 and diagnostics print actual pin. GPIO23 is unused in
  the active portable-safe profile (red LED23 belongs to inactive ESP-Lane V1).
  Build passed; Joseph subsequently confirmed soldering INT23. Candidate flashed
  with verified hashes; runtime INT23 sampling and gyro calibration confirmed.
  Stationary slow-mode capture ongoing; no motor/radio outputs.

- **7 Nov — INT23 hardware verification:** GPIO23 physically confirmed by
  interrupt-driven stream. Slow/fast range readback and gyro calibration passed;
  six-minute runs ended at periodic counters 35092/347643 successful reads,
  zero failed/invalid. Fast serviced ~989.6/s. Slow image restored; user-assisted
  attitude motion/return remains next. No motor or flight acceptance.

- **7 Nov — tilt/return attempt 01 (E27):** later startup hit I2C hardware
  timeout and connection failure; no calibration or attitude stream. Recorder
  stopped; no flash. Requested unpowered contact/joint inspection and USB
  power-cycle confirmation before one retry. Prior static results preserved;
  current startup/handling reliability remains unresolved.

- **7 Nov — startup recovery and controlled motion (E29/E30):** normal reset
  still gave unreadable output. Read-only ROM diagnostic communicated, and a
  passive read recovered startup. New optional --no-reset helper preserves default
  behavior; one actual fresh boot was observed despite no explicit reset request.
  Controlled header/side tilts and hands-free returns completed in one 13.4-minute
  capture. Final 79681/0/0 counters; four damaged/partial rows excluded. Initial/final
  mean gravity direction differs 0.461°. No reflash; recorder closed. Failure cause
  unresolved; bounded startup repeatability is next before motor integration.

- **7 Nov — startup repeatability (E31):** all three planned USB power cycles
  met the observed-start criteria. Each calibrated at 18320 ms, with over 41 s
  of attitude readings; final periodic counters total 15096/0/0. Two partial
  closing rows excluded from 595 parsed rows. Recorders closed, firmware unchanged.
  Prior failure cause remains unresolved. Next independent hardware work is
  actual motor-driver parts/wiring confirmation before one-channel assembly.

- **7 Nov — one-channel preparation started:** user authorized moving to motor
  parts/wiring confirmation. [Preparation record](../hardware/MOTOR_CHANNEL_BRINGUP_2026-11-07.md)
  records the inventory questions and firmware pin audit. Actual parts and supply
  await user report; no GPIO assigned, powered test, firmware change or flash.

- **7 Nov — motor parts update:** Joseph has no flyback diode and proposes a
  3.7 V Li-ion battery. Cell count, measured voltage/protection and remaining
  motor-channel parts are unconfirmed. Powered motor test awaits the required
  diode and part/supply identification; unpowered preparation can continue.

- **7 Nov — actual channel parts:** two-wire motor, reported A09R switch marking,
  150 Ω and 10 kΩ resistors, and 330 µF/10 V capacitor available. Battery is a bare
  unprotected single Li-ion cell, measured 3.92 V by Joseph. Flyback diode absent;
  exact switch identity/pinout, motor rating and suitable first-test supply
  arrangement remain open. No motor power applied or firmware change.

- **7 Nov — MOSFET identification corrected:** Joseph confirms AO3400 / A09T,
  correcting the earlier A09R reading. One-channel unpowered net plan recorded.
  GPIO remains unassigned; missing flyback diode and test supply arrangement
  remain pending. No motor power applied, firmware change or flash.

- **7 Nov — consolidated procurement:** [shopping checklist](../hardware/PROJECT_SHOPPING_LIST_2026-11-07.md)
  separates missing small parts, confirmed stock, conditional power/propulsion
  purchases and tools to borrow. No order placed or budget increased. Diode,
  motor-current limits and protected/controlled test power remain unresolved.

- **10–11 Nov — one-motor bench (E32, C11):** separate GPIO25 firmware built
  with bounded 200 ms / 2 s runs. First pulse worked, but the motor spun while
  reset was held; the first AO3400 measured 30.9 Ω gate–source and was replaced.
  The replacement keeps the motor off during reset. User later reported the
  200 ms and 2 s runs worked. No current or temperature recorded.

- **11 Nov — Milestone 1 demo (E33):** combined firmware streams corrected
  accelerometer and startup-zeroed gyro readings with capped PWM commands. User
  reports the PWM demo worked and Milestone 1 was submitted in the late window.
  Post/video links not recorded. Accelerometer correction remains a candidate.

- **12 Nov — frame CAD prototype (E34, C12):** parametric OpenSCAD X frame
  (60 mm motor spacing, 45 mm props), test and pinless spacer sets, legs and
  motor-fit coupon. Mesh, clearance and mass-tool checks passed; estimated
  printed mass 8.16 g test / 7.81 g pinless (PETG). Test-build blade margin
  is only about 1.16 mm. Unprinted, unverified.

- **13 Nov — clean-start frame CAD (E35, D45):** E34 prototype renamed
  `cad/codex-prototype-superseded/` and marked Superseded; nothing reused. New
  `cad/kubit-frame/`: Phase 1/2 analysis, unibody X (55 mm motor spacing, 77.8 mm
  wheelbase, 10 mm tip gap chosen so the provisional MPU stack clears the blade
  tips), central AO3400 adapter bay, under-slung battery, separate feet, 7-step
  motor-fit coupon. Default build exits 0 with all digital checks passing; frame ≈ 6.7 g
  PETG, frame + feet ≈ 7.9 g (model). User
  confirmed 38-pin board and reports adapter PCBs ordered. Dimensions
  provisional; unprinted; no physical result.

- **13 Nov — frame CAD reference models (E35 follow-up):** third-party STEP
  models of a 38-pin ESP32 DevKit and an MPU-6050 (GY-521 layout), supplied by
  the user, converted to assembly ghosts in `cad/kubit-frame/reference/`.
  Model values recorded as MODEL in `params.scad`; the more conservative value
  was kept where they differ (header pitch, header length, PCB thickness);
  MPU height above its PCB raised 1.2 → 2.4 mm. Build still exits 0. These are
  downloaded models, not measurements of our boards; motor, prop, battery and
  adapter dimensions remain unmeasured.

- **16 Nov — spin directions on the ESP-Drone image (E43, user-reported):** user reports
  all four motors spin in the expected directions (M1/M3 CCW, M2/M4 CW, USB forward) at
  value 8000 for 2 s each, props off. Not itemised per motor; no load, current or
  props. Contributes to T24 (still open for combined power/interference).
- **16 Nov — 5 s run cap observed on the ESP-Drone image (E42, user-reported):**
  a 7 s `motorPowerSet` run of M1 was stopped by the firmware; the monitor printed
  `KUBIT MOTORS LATCHED OFF: maximum run time`. User stopwatch about 5.5-6.5 s
  (hand timing, about 1 s uncertainty; the firmware setting is 5 s). One motor,
  props off. All three bench stops (serial `s`, run cap, setpoint watchdog) have
  now each been observed once; T21 boot/reset/fault off-states, T22 current and
  temperature, T24 direction on this image, and T31 remain open.
- **16 Nov — link-loss stop CONFIRMED once (E41, user-pasted output):** with
  keep-alive reads in the watch phase, the logged motor outputs went to 0 about
  2.06 s after the last setpoint (expected about 2.0 s); thrust stayed 15000 until
  then. One run, props off, log-derived. The earlier "not confirmed" runs were
  log-stream gaps (see below). Still open: 5 s run cap on this image, spin
  direction on this image, measured current, and an unexplained burst of
  reset-like lines at the start of a pasted monitor log.
- **16 Nov — link-timeout test, first two runs: stop NOT confirmed (user-reported
  output):** all four motors moved (seen and heard) during the setpoint phase, but
  both runs of `tools/kubit_link_timeout_test.py` reported the logged motor outputs
  did not reach 0 within 3 s of the last setpoint (peaks m1-m4 11929/23121/37436/13482
  and 11684/19370/24970/13475). Expected about 2 s per `commander.h`. Cause not
  established: firmware watchdog, controller, or the test's log handling are all
  possible. Source reading shows the controller zeroes all outputs at thrust 0, so
  this is unexplained. A third run with a timeline (user-pasted) showed the log
  stream **stopped about 1.0 s after the last setpoint**, with cmd_thrust still
  15000 at the last sample; nothing was logged after that, so the "did not reach 0"
  verdict was a data gap, not evidence. Cause of the gap unknown (board reset or
  brown-out, Wi-Fi power-save or drop). Script now reports INCONCLUSIVE in that
  case and sends keep-alive parameter reads. The link-loss stop is **unproven**;
  keep the props off.
- **16 Nov — link-timeout test script written (see the run result above):** `tools/kubit_link_timeout_test.py`
  drives all four motors via thrust setpoints, stops sending, and logs `motor.m1-4`
  to time the commander watchdog (expected zero thrust about 2 s after the last
  setpoint, per `commander.h`). Syntax-checked only. Refuses to run without
  `--fuse-fitted`. No hardware result.
- **16 Nov — ESP-Drone motor bench image runs all four motors (E40, user-reported):**
  after flashing `build-kubit-motor-bench`, `tools/kubit_motor_test.py` (value
  16000, 2 s) ran M1-M4 with no latch or reboot in the monitor. Props off. Serial
  `s` then reported working (latch line in the log). Not yet tested on this image:
  the 5 s cap, link loss, direction, fuse.
  Note `motorPowerSet` bypasses the setpoint timeout; the 2 s link timeout needs a
  thrust-setpoint test.
- **15 Nov — four motors responding on the GPIO bench (E39, user-reported):**
  four-motor GPIO test image: after replacing the burnt M3 AO3400, fixing the
  reversed flyback diode on M3 and removing solder bridges on the other channels,
  the user reports every motor responding every time "for now". On 16 Nov the user
  also reported all four spin directions as expected (props off). Not reported at that time: fuse or resistor, ESP-Drone path (serial `s` working was added to E39 on 16 Nov). Props still off; propulsion and
  fault-stop gates not passed.
- **14 Nov — four-motor GPIO bench test: burnt M3 driver (E38):** a standalone
  image (`bench-tests/esp32-four-motor`, GPIO13/32/19/4) was flashed. During a
  pulse the AO3400 on M3 (GPIO19) smoked; user reports a reversed flyback diode on
  that channel. The cell was a bare 1S Li-ion with no fuse, resistor or switch.
  Gate-to-GPIO reads 0 ohm on all four channels (expected about 150 ohm). No motor
  is confirmed to have spun. Before any retry: replace the AO3400, check diode
  orientation and motor resistance on all four channels, fit the 150 ohm gate
  resistors, and add a fuse.
- **14 Nov — cfclient link works after a self-test fix (E37):** the first cfclient
  connect caused a reboot loop (port-4 queue full assert) because `BUZZER_ON=n`
  failed the sound self-test, so `systemStart()` never ran. `system.c` now skips
  that test when no buzzer is configured. Rebuilt, flashed by the user. User
  reported cfclient connects and shows values (T34 link: reported working; not
  captured). Motors still not wired, powered or run.
- **14 Nov — first flash of motor bench image, USB-forward pins (E37):** user
  chose USB forward, so pins became M1 GPIO13, M2 GPIO32, M3 GPIO19, M4 GPIO4
  (spin by pin: 13/19 CCW, 32/4 CW). Rebuilt (17 % free), flashed to
  `/dev/ttyUSB0` by the user after a first failed attempt (BOOT held to connect),
  motor supply off. User-pasted log: MPU-6050 OK, SoftAP, limits active, serial
  `s` latches off. No motor, app link, run-cap or reset off-state result yet.
  Motors not yet wired at flash time.
- **13 Nov — motor pins revised (E36 follow-up; superseded by 14 Nov USB-forward):** at the user's request, two
  motor pins per header, one toward each end, for short leads: M1 GPIO19 and
  M2 GPIO4 (right), M3 GPIO13 and M4 GPIO32 (left), assuming board face up,
  antenna forward (kubit-frame). GPIO25 is no longer a motor pin in this
  profile; the bench channel moves. VL53L1X/PMW3901 probes disabled under
  `KUBIT_MOTOR_BENCH` (no such decks), freeing pins 12–17. Rebuilt (17 % free);
  other profiles rebuilt. Header positions from the common DevKitC pinout,
  to be checked against the board silkscreen. Not flashed.

- **13 Nov — ESP-Drone motor bench profile (E36, D46):** first ESP-Drone
  image with Kubit motor pins (M1–M4 GPIO19/4/13/32) on the classic-ESP32
  ESPLANE_V1 path; LEDs moved off INT23 to GPIO2; flash size 4 MB. Bench layer
  in `motors.c` caps duty at 30 %, latches off after 5 s continuous run or on
  serial `s`, and disables motor beeps. Build passed (17 % app free); existing
  `build/` and `build-hw123-candidate/` rebuilt and host test passed. Not
  flashed; no app link, stop-path or motor result. Diode/current-limited
  supply use in the 10–11 Nov runs is unconfirmed and should be confirmed
  before the next powered run.

- **13 Nov — record sync:** tracker, evidence index, README and handoff updated
  from the 10–12 Nov Codex sessions and user answers. User confirms nothing
  printed or ordered since 7 Nov.
