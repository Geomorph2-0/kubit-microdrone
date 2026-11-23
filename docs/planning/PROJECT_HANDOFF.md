# Kubit — project handoff

**Latest status — 23 November 2026:**
- Milestones 1 and 2 were both submitted late (user-reported; X post links and screenshots in E47; forge receipts and Microscale's response not recorded). Final pack due 6 Dec.
- Phone control works: the `kubit-phone-bench` image (serial console, phone thrust to all four motors once armed, runtime duty cap up to 50 %) was flashed and run by the user, who reports serial, Wi-Fi and motor control all work (E45; no capture; props state not stated). Firmware commit `f339979` on `kubit/main`.
- Gates (E46, user statements): diode orientation and reset off-state reported done; fuse and gate-resistor checks discarded by the user (not passed, never confirmed fitted).
- Open: motor current and temperature, remaining fault stops, loaded propulsion, flight configuration, tester/buyer sessions, printed CAD frame. Not a flight configuration.

**Earlier status — 21 November 2026:** motor-bench image reflashed; user reports the phone
app connected over SoftAP with attitude, control values and link-loss zeroing working, motor
supply and props off (E44; Android S22+, app version not recorded). Other gates unchanged.

**Earlier status — 18 November 2026 (audit):** See the [master tracker](PROJECT_TRACKER.md)
and the [18 Nov audit](REPOSITORY_AUDIT_2026-11-18.md). Kubit is an ESP32 + MPU-6050
microdrone kit using ESP-Drone. Four AO3400 motor channels have run props-off on the
ESP-Drone motor-bench image (user-reported, E40–E43); no propeller, current, temperature,
phone-app or flight result exists. (Superseded 23 Nov: see the latest status above.) A fuse, 150 Ω gate resistors and diode orientation were
unconfirmed on the four-channel bench. The frame is preliminary and unprinted. Milestone 2
is due 22 November. The workspace is under Git since 17 November
([record](../../GIT_HISTORY_RECOVERY.md)); `esp-drone/` is a submodule on `kubit/main`.

**Earlier status — 16 November 2026 (motor bench stops, user-reported):** On the ESP-Drone
image, all four motors ran from scripts (props off) and three bench stops were each
observed once: serial `s`, setpoint-loss watchdog (about 2.06 s, E41) and the 5 s run cap
(hand-timed 5.5-6.5 s, E42; [notes](../hardware/evidence/2026-11-16-run-cap-test/NOTES.md)).
Spin directions on this image reported correct (E43). Still open: reset off-state on these pins, current/temperature,
confirmed fuse in the battery lead, phone app.

**Earlier status — 14 November 2026 (motor firmware):** The ESP-Drone four-motor
bench image was flashed (user-run, motor supply off, props off) and booted
([notes](../hardware/evidence/2026-11-14-motor-bench-first-boot/NOTES.md), E37).
Board mounted USB forward: M1 GPIO13, M2 GPIO32, M3 GPIO19, M4 GPIO4. User reported
MPU-6050 OK, SoftAP up, limits active and serial `s` latching motors off, and (after a self-test fix) cfclient connecting and
showing values. Not yet tested: phone app, motors, run cap, link timeout, reset off-state.

**Earlier status — 13 November 2026 (motor firmware, built only):** ESP-Drone four-motor
bench profile built, not flashed ([notes](../../esp-drone/docs/kubit-motor-bench.md),
E36): M1–M4 GPIO19/4/13/32, 30 % duty cap, 5 s run cap, serial `s` stop. Next:
confirm diode and current-limited supply, then app-link test with motor power off.

**Earlier status — 13 November 2026 (frame CAD):** A new clean-start parametric
frame ([cad/kubit-frame](../../cad/kubit-frame/README.md), E35) supersedes the E34
Codex prototype, which was renamed to `cad/codex-prototype-superseded/`. Default
build: unibody X, 77.8 mm wheelbase for 45 mm props, AO3400 adapter seats under the
board, battery strapped underneath, separate feet; all digital checks pass. It is
**preliminary**: board, MPU stack, battery, prop-hub and adapter dimensions are
provisional, nothing is printed, and no fit, mass, balance or thrust is measured.
User reports SOT-23-to-DIP adapter PCBs ordered for the AO3400s (not verified).
Next for the frame: print the motor-fit coupon, take the README measurement list.

**Earlier status — 13 November 2026 (record sync):** See the [master tracker](PROJECT_TRACKER.md).
The one-motor GPIO25 channel works propeller-free after replacing a faulty first
AO3400 (E32). User reports the 200 ms / 2 s runs and the Milestone 1 PWM demo
worked, and Milestone 1 was submitted late (E33); current, temperature and post
links are not recorded. An unverified [frame CAD prototype](../../cad/codex-prototype-superseded/README.md)
existed (E34, now superseded); nothing printed or ordered since 7 November. Next: current and
temperature on one channel, mounting/insulation, diode and test-power order,
coupon print, then four channels for Milestone 2 on 22 November.

**Earlier capture status (7 November):** E31 startup repeatability is complete: all three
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




**Earlier 7 November pose-stage update (historical):** GY-87 removed; Joseph reinstalled the original HW-123,
now soldered/glued to ESP32. E16: all three scans ACK 0x68 and WHO_AM_I=0x68,
no transport errors. Original sensor-only correction firmware restored with
verified flash hashes. Fresh [motion capture](../hardware/evidence/2026-11-07/hw123-soldered-motion-01/NOTES.md)
has saved component-up and down results. A separate [face-down repeat](../hardware/evidence/2026-11-07/hw123-soldered-motion-02/NOTES.md)
averaged 1.002384 g corrected (SD 0.001956 g), no reported sensor faults.
Recorder stopped. E18 reported header-up/observed −X is now saved: corrected
mean 1.003217 g, SD 0.001937 g; user confirmed hand support for this edge alone.
Earlier flat up/down recordings confirmed hands-free. E19 header-down/+X
restart saved: corrected mean 0.998745 g, SD 0.001685 g, one malformed sample
excluded, no reported sensor faults. E20 first side/+Y saved: corrected mean 1.004012 g, no reported sensor faults.
Recorder stopped; opposite side/−Y is next as a hand-supported check. Stationary
edge validation deferred; continuous hands-free flat return check still pending. USB-only setup confirmed. GY-87 diagnosis
below is historical; its cause remains unresolved. No vibration acceptance.


**Earlier GY-87 investigation — 7 November 2026 (superseded assembly):** Joseph reports direct soldering and
double-sided-tape mounting of the sensor to the ESP32 and requests a fresh
[assembly recheck](../hardware/HW123_ASSEMBLY_RECHECK_2026-11-07.md) before the
ESP-Drone session. He clarifies the module is GY-87 with MPU6050, with unchanged
wiring except INT19 is unsoldered; magnetometer/BMP functions remain unused.
USB detection was restored, but startup and three address scans found no
responding sensor devices. Header 3V3/SDA/SCL are reported at 3.22 V each;
all four unpowered end-to-end connections reportedly read zero, matching the
probe baseline. SDA–SCL reads about 4.52 kΩ; SDA/SCL to 3V3 show overrange on
the requested 20 kΩ range. Actual board/joint photographs and sensor identity
remain pending. The finite
I2C identification diagnostic is now installed. T08 returns to active physical
verification; the completed T09 software experiment remains ready and unflashed.

**Earlier status — 5 November 2026:** Use the [master tracker](PROJECT_TRACKER.md)
and [evidence index](PROJECT_EVIDENCE.md) for current progress. ESP32-D0WD-V3 rev
v3.1 / 4 MB flash is identified; raw HW-123 sensing and the isolated ESP-Drone
attitude bench have run. Slow static capture: 31,585 reads, zero reported failures.
Connection/jumper test: 1,236 logged rows over 247 seconds without the earlier
zero-output fault. Replacement six-face capture: 788 readable rows and a
provisional per-axis candidate; +Z is noisy and two corrupted lines were excluded.
The standalone correction trial is now flashed. Fresh six-face means improved,
but +Z/−X were hand steadied; T08 is inconclusive. Attempt 01 stopped after five
I2C failures; after a reported connection check, attempt 02 had zero reported
sensor failures and four malformed serial rows. **Next: [hands-free +Z → −X → +Z
checks](../hardware/HW123_VALIDATION_2026-11-05.md)** and confirmation that the
remaining faces were hands-free. Joseph deferred these checks to a later session,
then authorized [provisional T09 software integration](../../esp-drone/docs/kubit-hw123-integration.md)
using the existing readings. T08 remains inconclusive; software preparation can
proceed while range/rate and stationary hardware validation remain open.
Fast-rate reliability, ESP-Drone range/normalization integration, GY-521 acceptance,
motors, power, phone compatibility and flight remain open.

Registration/Approved Builder confirmation and a public Forge page are evidenced
in the project chats. Participation eligibility was settled with the organiser;
qualifying purchase evidence and the separate battery ruling are still open.
Earlier dated sections below preserve the decisions at their original dates.

**Hardware available — 2 November 2026:** Joseph now has the ESP32 and an
**HW-123 MPU6050 module** for bench testing. GY-521 modules remain the planned
purchases for the main prototypes. At that point flash capacity and sensor operation still required
verification; both have since been demonstrated for the available bench hardware. Follow the [first bench-session guide](../hardware/ESP32_MPU6050_BRINGUP.md)
and standalone sensor check before integrating the hardware into ESP-Drone.
This updates the earlier board-availability statement; runtime results were not yet available at that point; see the 5 November status above.

**Supporting-component review — 1 November 2026:** Separate carrier/protoboard and SOT-23 adapter PCBs are removed. The selected assembled modules remain. Keep four gate pull-downs, four gate resistors and four flyback diodes; use the proposed motor-noise/bulk capacitors and battery divider in [COMPONENT_REVIEW.md](../hardware/COMPONENT_REVIEW.md). Extra GY-521 pull-ups, module bypass parts and external LEDs are conditional/optional. Board-free AO3400 mounting remains to be resolved and thermally checked. Earlier PDF exports and diagrams are historical snapshots.

**Motor and sensor identification — 1 November 2026:** [Microscale motor pair](https://www.microscale.net/products/a-set-of-propellers-and-brushless-motor?variant=47680998670611): seller specifies 3.7 V DC, 0.8 A (load conditions unspecified), 55,000 rpm and 45 mm CW/CCW props. Price is ₦5,000 per pair before VAT/shipping; two pairs remain ₦10,000. Verify the expected two-wire brushed type because the description also says “brushless”; startup/stall current remains unknown. The sensor is the [GY-521 MPU-6050 module](https://www.aliexpress.com/item/1005007169577953.html), advertised 3–5 V VCC; onboard regulator, capacitors and I2C pull-ups are expected but must be checked on the delivered clone. Prior recorded sensor price remains ₦1,766.16; no revised price or completed purchase was stated.

This is a **summary of the conversation, not a full transcript**, for continuing work in a Codex project.

**Current build baseline - 31 October 2026:** One classic ESP32, one MPU-6050, four AO3400 SOT-23 motor-driver channels, and four matched 8520 brushed motors. Adapt ESP-Drone firmware and use its existing iOS and Android apps for local Wi-Fi control. The selected design is awaiting assembly and validation; board revision/flash capacity, mounting, app compatibility and remaining prices are open. `BUILD_PLAN_FORM.md` is the current plan and `../hardware/BOM_WORKSHEET.md` holds cost allocations.

**Public-page update (23 October 2026; control approach revised 31 October):** The user's latest public positioning broadens Kubit's audience to drone enthusiasts, makers, hardware enthusiasts, robotics clubs, and curious builders in Nigeria. The proposed offering combines a microdrone hardware kit, a guided learning platform, and Wi-Fi phone control using the existing ESP-Drone iOS and Android apps. `../public/PUBLIC_PAGE.md` holds the public copy, with the latest-update paragraph aligned to the current build baseline. The product name remains “Kubit (or Kubit MicroDrone)” pending a final choice. This updates the public messaging; it does not establish completed hardware tests or change the prototype's recorded status. The earlier learner-focused plan below remains background context.

Kubit is a proposed educational microdrone kit for students learning embedded systems and robotics. The team targets a ₦50,000–₦65,000 selling price, pending a complete priced BOM. Glory Akanbi has agreed to test the first kit and has mentioned possible purchase; no sale is committed. A beginner learner tester is still to be recruited, with Redeemer's University Electronics Club as the proposed first group.

**Team:** Bolujo Joseph leads hardware, firmware, sourcing and internal tests. Hosea-Ramon Precious handles 3D design and lessons. Ajibola Victory handles market research, outreach and marketing.

**Current selected hardware:** ESP32-D0WD-V3, 38-pin WROOM-32 DevKit (vendor SKU, flash capacity, mass and supply input pending; two planned from AliExpress at ₦5,866 each), MPU-6050, four new matched 8520 motors and 45 mm propellers, four AO3400 MOSFETs, four 150 Ω gate resistors, four 10 kΩ pull-down resistors, MT3608 boost module, 3D-printed frame, optional LEDs, and adapted ESP-Drone firmware with its existing iOS/Android Wi-Fi apps. Propeller guards are excluded. The new purchase quantities include two ESP32 boards and two MPU-6050 modules, while one kit requires one of each.

**Firmware and inventory:** Reuse ESP-Drone flight control and CRTP-over-UDP app communication. The Freenove ESP32-S3 remains owned inventory, not the selected controller. Start with stabilized manual flight; the MPU-6050-only BOM does not provide automatic altitude/position hold. Validate both apps on actual phones and record installation/build routes. Adapt GPIOs, motor outputs and tuning to the final board/airframe. ESP-Drone firmware is GPL-3.0; plan corresponding-source distribution and review app licenses separately. See the integration decision in `BUILD_PLAN_FORM.md` for upstream links.

**Battery path:** BETAFPV BT2.0 1S 550 mAh LiHV battery, priced by Joseph at ₦7,500 each, charged only to 4.20 V. The selected 6MOS 1S protection board is listed at ₦3,670 for five (₦734 allocated per kit); seller claims 12 A continuous and 15 A overcurrent trip, with overcharge detection at 4.25 ± 0.05 V. The AOKoda CX405 charger is listed at ₦7,756 plus ₦2,965.83 shipping; use 4.20 V LiPo mode and obtain a correctly wired BT2.0 adapter. Test for premature protection cutoff at the charging endpoint. Written organiser approval for the separately assembled battery arrangement is pending.

**Purchase update - 31 October 2026:** Joseph plans to buy 2 classic ESP32 boards from AliExpress at ₦5,866 each (₦11,732 total), 2 MPU-6050 modules from AliExpress at ₦1,766.16 each (₦3,532.32 total), and 1 roll of double-sided tape, 1 m long × 20 mm wide × 1 mm thick, at ₦1,776.16 (supplier unconfirmed). These are recorded as unit prices; purchase/payment, delivery, product links and shipping/tax treatment are not yet confirmed. The new purchase subtotal is **₦17,040.48**. One kit still uses one ESP32 and one MPU-6050; the second units are planned inventory, not extra parts fitted to that kit. Allocate tape by measured length used per kit at ₦1.77616 per mm; do not charge the full roll to every kit or duplicate it in other assembly consumables.

**Motor-driver update - 31 October 2026:** Select four AO3400 N-channel MOSFETs per drone (AliExpress listing: AO3400 / A09T, SOT-23). One 100-piece pack costs **₦2,694**, equivalent to **₦26.94 each** and **₦107.76 for four per kit**. Charge the full pack to the planned purchase budget and only four devices to one kit; 96 devices remain after the first kit, enough for 24 further four-motor sets before losses. Exact supplier link, delivered variant and shipping/tax remain to be confirmed. Keep the 150 Ω gate resistors, 10 kΩ pull-downs and external motor-transient protection; separate carrier and adapter PCBs are now excluded; resolve mechanical support, insulation and heat removal for the AO3400 assembly.

**Motor/propeller price update - 1 November 2026:** Joseph quotes **₦5,000 per pair**, containing one clockwise and one counterclockwise 8520 motor with their corresponding propellers. One drone needs **two pairs: ₦10,000 total**, including all four propellers. For the separate BOM rows, allocate ₦2,500 to each motor with its propeller; the propeller rows carry no additional cost. The supplied Microscale listing confirms 45 mm props and gives 3.7 V / 0.8 A motor specifications; load conditions, startup/stall current, motor type, shaft fit, final shipping/tax and purchase status remain unconfirmed.

**Known partial prototype purchase subtotal:** **₦51,626.31**, comprising two motor/propeller pairs at ₦10,000 plus the ₦2,694 AO3400 pack plus the ₦17,040.48 board/sensor/tape purchase group plus the previous ₦21,891.83 battery/five-board protection lot/charger subtotal including its listed shipping. Other components, additional shipping and tax remain unpriced. Purchase/payment is not confirmed.

**Revised execution plan:** Assemble and validate one supported/insulated AO3400 channel before all four. Separate carrier/protoboard and adapter PCBs are excluded; final mounting and heat removal remain unresolved. Joseph handles assembly and tests; learner steps will follow the validated arrangement. Quote soldering, insulation, support, inspection and testing. Check boot/reset off-state, loaded current/temperature, combined power, mass and both apps. The 8 November target is one bench channel; 22 November is four-channel integration; 6 December includes schematic, wiring/mounting records, firmware and test results. The known priced allocation remains **₦25,973.92 per kit**; removed PCB items were unpriced.

**Primary files:** `BUILD_PLAN_FORM.md` is the latest field-by-field Build Nigeria plan. `../hardware/BOM_WORKSHEET.md` is the one-kit BOM and prototype cash worksheet. `../procurement/FORGE_BOM_REQUEST.md` is the copy-ready request for remaining prices. `../../archive/exports/2026-10-31/BLOCK_DIAGRAM.pdf` and `../../archive/exports/2026-10-31/BLOCK_DIAGRAM.png` are historical diagram snapshots from 31 October, pending revision to match the current component decisions. `../applications/COWRYWISE_APPLICATION.md` contains the short Cowrywise form answers. `../../archive/drafts/BUILD_PLAN_DRAFT.md` and `../../archive/drafts/BUILD_PLAN_SUBMISSION.md` are earlier working drafts.

**Still open:** exact vendor DevKit revision, supply and mass (chip revision and 4 MB flash confirmed for the available board); ESP32 product link and delivered GY-521 clone circuit, tape supplier, delivery dates, shipping/tax and tape allocation; iOS/Android app installation and compatibility; board/motor adaptation and hardware validation of the recorded ESP-Drone/ESP-IDF versions; motor type and current under propeller/startup load; AO3400 delivered variant, SOT-23 mounting and motor-current/thermal validation; remaining supplier quotes and total budget; final charger inclusion per sold kit; BT2.0 adapter; beginner learner tester; organiser's battery ruling. The main plan and BOM should be updated when prices or design choices change.

## ESP32 software configuration — 31 October 2026

The selected development board is now identified as **ESP32-D0WD-V3, 38-pin
WROOM-32 DevKit**. The active firmware target has moved from the earlier ESP32-S3 diagnostic
build to classic `esp32`, using **ESP-IDF v5.5**. The classic ESP32 diagnostic
build completed successfully on 31 October 2026, with 27% of its application
partition free. Flash
capacity, exact board revision, supply and wiring still require verification.
The owned Freenove ESP32-S3 remains inventory.

The reproducible defaults and hardware follow-up steps are in
[the ESP32 setup notes](../../esp-drone/docs/kubit-esp32.md). The configuration keeps
motor and sensor initialization disabled in the portable diagnostic profile,
uses native Wi-Fi with ESP-NOW disabled, and disables position-hold. At the time of this 31 October build, no board was
available; compiling firmware does not establish sensor operation,
app compatibility, motor performance or flight tuning. The earlier S3
configuration and flash artifacts are retained under
`../../firmware-archives/esp32s3-diagnostic-2026-10-31`.
