# Kubit — Build Nigeria 2026 form answers

> **Note, 18 Nov 2026 (added; the text below is unchanged):** The status block below is dated 5 Nov. Later results (four motors run props-off, E37–E43; Milestone 1 reported submitted late, E33; adapter PCBs reportedly ordered) are in [master tracker](../../docs/planning/PROJECT_TRACKER.md), which is authoritative. The promised circuit schematic does not exist yet (T15), and the printed frame is not yet built (T27).

**Status reconciliation — 5 November 2026:** This document retains the selected
build scope and historical form wording. The [master tracker](PROJECT_TRACKER.md)
is authoritative for execution status. Approved Builder confirmation is recorded;
there is no need to reapply on the basis of the old October deadline below. The
available ESP32 is chip rev v3.1 with 4 MB flash. HW-123 sensing, attitude testing,
a clean slow-mode run, connection regression and a provisional six-face calibration
are recorded. The correction trial is built; independent validation is next.
No motor/flight acceptance or final kit-cost result is established. Planned
purchase quantities are not proof of receipt of both boards or the GY-521 modules.

**Supporting-component review — 1 November 2026:** Separate carrier/protoboard and SOT-23 adapter PCBs are removed. The selected assembled modules remain. Keep four gate pull-downs, four gate resistors and four flyback diodes; use the proposed motor-noise/bulk capacitors and battery divider in [COMPONENT_REVIEW.md](../hardware/COMPONENT_REVIEW.md). Extra GY-521 pull-ups, module bypass parts and external LEDs are conditional/optional. Board-free AO3400 mounting remains to be resolved and thermally checked. Earlier PDF exports and diagrams are historical snapshots.

**Motor and sensor identification — 1 November 2026:** [Microscale motor pair](https://www.microscale.net/products/a-set-of-propellers-and-brushless-motor?variant=47680998670611): seller specifies 3.7 V DC, 0.8 A (load conditions unspecified), 55,000 rpm and 45 mm CW/CCW props. Price is ₦5,000 per pair before VAT/shipping; two pairs remain ₦10,000. Verify the expected two-wire brushed type because the description also says “brushless”; startup/stall current remains unknown. The sensor is the [GY-521 MPU-6050 module](https://www.aliexpress.com/item/1005007169577953.html), advertised 3–5 V VCC; onboard regulator, capacitors and I2C pull-ups are expected but must be checked on the delivered clone. Prior recorded sensor price remains ₦1,766.16; no revised price or completed purchase was stated.

Current working plan and form answers, revised after the originally recorded 18 October submission deadline. Confirm any further submission route with the organiser. Complete the remaining quotes before entering a final budget; **₦51,626.31 is the known partial planned purchase total**. The [archived block diagram PDF](../../archive/exports/2026-10-31/BLOCK_DIAGRAM.pdf) is a 31 October snapshot; it predates the latest component decisions and needs revision before submission.

**Current build baseline - 31 October 2026:** One classic ESP32, one MPU-6050, four AO3400 SOT-23 motor-driver channels, and four matched 8520 brushed motors. Adapt ESP-Drone firmware and use its existing iOS and Android apps for local Wi-Fi control. The selected design is awaiting assembly and validation; board revision/flash capacity, mounting, app compatibility and remaining prices are open. `BUILD_PLAN_FORM.md` is the current plan and `../hardware/BOM_WORKSHEET.md` holds cost allocations.

## 1. What you are building

**Track:** Embedded / IoT

**The problem you are solving**

Students can learn embedded-systems theory yet have few affordable, structured chances to assemble, program, test, and debug a complete robotics product. During five years studying Computer Engineering at Redeemer's University, I saw this gap in my own learning and in the experience of classmates and students who followed. Kubit is a microdrone learning kit with guided exercises and Wi-Fi phone control using the existing ESP-Drone iOS and Android apps, designed to teach sensor reading, motor control, system integration, and safe testing through one working build.

**Who has this problem**

Our proposed first learners are Computer Engineering and Electrical/Electronics Engineering students in or around Redeemer's University Electronics Club, at different levels. The club has not yet agreed to test or buy. We will recruit a beginner learner to check whether the lessons actually work; Glory Akanbi will separately test the engineering and usability as a drone expert.

## 2. Evidence of demand

**One named prospective buyer**

Glory Akanbi, drone engineer and robotics enthusiast. She has agreed to test the first kit and has said she may buy one; a purchase is not yet committed.

**How and when you will show it to them**

By 22 November, we will put the integrated kit and initial lessons in Glory's hands, observe her test, and ask whether she would buy it at the proposed ₦50,000–₦65,000 price, what she would change, and who she thinks would use it. We will record her feedback and purchase response. We will also seek one beginner learner from the proposed Redeemer's University group to work through the exercises without the team doing the steps for them.

## 3. How it works

**Block diagram — form attachment pending revision:** The [historical block diagram](../../archive/exports/2026-10-31/BLOCK_DIAGRAM.pdf) must be updated before uploading. Its 31 October snapshot shows the proposed battery and protected power path, a proposed 5 V boost for the selected classic ESP32 development board (input requirements to confirm), ESP-Drone firmware, MPU-6050, motor drivers, four 8520 motors, and the ESP-Drone iOS/Android apps and guided lessons. The selected parts are the 550 mAh variant of a BETAFPV BT2.0 1S battery, a 6MOS 1S protection board, MT3608 boost module, and four AO3400 MOSFETs. The battery will be charged only to 4.20 V; the organiser's ruling on the assembled battery arrangement is pending.

**Bill of materials — type it here**

**Motor/propeller price update - 1 November 2026:** Joseph quotes **₦5,000 per pair**, containing one clockwise and one counterclockwise 8520 motor with their corresponding propellers. One drone needs **two pairs: ₦10,000 total**, including all four propellers. For the separate BOM rows, allocate ₦2,500 to each motor with its propeller; the propeller rows carry no additional cost. The supplied Microscale listing confirms 45 mm props and gives 3.7 V / 0.8 A motor specifications; load conditions, startup/stall current, motor type, shaft fit, final shipping/tax and purchase status remain unconfirmed.

One kit: 1 ESP32-D0WD-V3, 38-pin WROOM-32 DevKit (vendor SKU and flash capacity to confirm) (₦5,866 each from AliExpress, 2 planned for purchase); 1 MPU-6050 module per kit (₦1,766.16 each from AliExpress, 2 new modules planned; an existing module is owned); 4 **new matched** 8520 brushed motors (2 clockwise, 2 counterclockwise) and 4 bundled propellers (two pairs at ₦5,000 = ₦10,000; 45 mm per Microscale listing; loaded/startup current to confirm; to buy); **4 AO3400 SOT-23 MOSFETs (₦107.76 allocated from a ₦2,694/100-piece AliExpress pack), 4 × 150 Ω gate resistors, 4 × 10 kΩ gate pull-downs**, motor-transient protection and power capacitors; 1 **BETAFPV BT2.0 1S battery, 550 mAh variant, ₦7,500 per battery**, paired with a **6MOS 1S protection board** (₦734 allocated per board from a ₦3,670 five-pack, subject to organiser approval); 1 mating BT2.0 connector, wiring, power disconnect, and **MT3608 1S-to-5 V boost module**; 1 printed frame, mounts and fasteners (to make/buy); double-sided tape (1 m × 20 mm × 1 mm roll, ₦1,776.16, 1 roll planned; kit allocation by length used); optional LEDs/resistors (omitted from minimum build; LEDs owned); recommended battery divider and specified noise capacitors; ESP-Drone firmware adaptation, existing ESP-Drone iOS/Android apps, and guided lessons (to develop); and assembly, packaging, and delivery. Although the battery is rated for 4.35 V full charge, this version will charge only to **4.20 V** using the AOKoda CX405 in LiPo mode. The charger is listed at ₦7,756 plus shipping and needs a correctly wired BT2.0 adapter. A line-item worksheet with quantities, sourcing, and price blanks is in [BOM_WORKSHEET.md](../hardware/BOM_WORKSHEET.md). We will price replacement costs even for owned components. Suppliers under consideration: Microscale, Hub360, and AliExpress. Target selling price is ₦50,000–₦65,000, subject to actual unit cost.

**Total budget (₦):** [ENTER QUOTED PROTOTYPE BUDGET — no reliable total yet. Include required purchases, local delivery/import costs, and the first frame print. This is a build budget, not the ₦50,000–₦65,000 target selling price.] Known partial planned purchase subtotal is **₦51,626.31**: two motor/propeller pairs (₦10,000), two ESP32 boards (₦11,732), two MPU-6050 modules (₦3,532.32), one tape roll (₦1,776.16), one 100-piece AO3400 pack (₦2,694), one battery (₦7,500), the five-board BMS lot (₦3,670), one CX405 charger (₦7,756), and its previously listed shipping (₦2,965.83). New prices are treated as per-item prices. Other parts, additional shipping and tax remain unpriced; payment is not confirmed. One kit uses one ESP32 and one MPU-6050, plus its measured tape allocation.

**Who is paying for it**

Bolujo Joseph and the team will fund the prototype and necessary parts. We have not set a fixed spending cap. Joseph has made over ₦25,000 in component purchases before the competition; we will verify which Microscale orders qualify for the separate competition purchasing requirement.

**Selected motor stage:** Four AO3400 / A09T N-channel MOSFETs in SOT-23, one per motor. The AliExpress pack costs **₦2,694 for 100**, or **₦26.94 each / ₦107.76 per drone**. Allocate four to the first kit and keep 96 as inventory. Retain four 150 Ω gate resistors, four 10 kΩ gate pull-downs and four specified motor-transient protection parts. Exclude separate carrier/protoboard and adapter PCBs. Price soldering, insulation, support and inspection; follow [COMPONENT_REVIEW.md](../hardware/COMPONENT_REVIEW.md) for the supporting components. The [BOM integration note](../hardware/BOM_WORKSHEET.md) records rating conditions; seller headline values are not measured motor-stage performance.

## Firmware and app integration decision - 31 October 2026

- **Controller:** ESP32-D0WD-V3, 38-pin WROOM-32 DevKit; exact vendor board revision, flash size, GPIO availability, mass and input supply remain to be verified. Joseph plans to buy two boards from AliExpress at ₦5,866 each. The owned Freenove ESP32-S3 remains inventory and is excluded from the selected kit BOM.
- **Firmware:** adapt [Espressif ESP-Drone](https://github.com/espressif/esp-drone), using its classic ESP32/ESPlane-FC-V1 configuration as a starting reference. Record the chosen commit and compatible ESP-IDF version; map the actual board pins, MPU-6050 I2C and interrupt, four brushed motor outputs, and available battery monitoring. Validate the 8520 motor setup and tune the actual airframe. Reference-board support does not establish compatibility with this assembly.
- **Phone control:** use the existing [ESP-Drone iOS app](https://github.com/EspressifApps/ESP-Drone-iOS) and [ESP-Drone Android app](https://github.com/EspressifApps/ESP-Drone-Android). The phone joins the drone's local Wi-Fi; commands use ESP-Drone's CRTP-over-UDP protocol. No separate radio transmitter/receiver or custom browser dashboard is planned for version one. Confirm the appropriate upstream app revision, installation/build route and operation on actual iOS and Android phones; store availability and compatibility are not yet verified.
- **Initial flight scope:** stabilized manual flight using the MPU-6050. Automatic altitude/position hold is not promised with the current BOM; those modes require additional sensors. Reuse the flight-control core and app protocol; focus development on integration, calibration, tuning, link-loss/motor-stop checks and lessons.
- **Commercial delivery:** ESP-Drone firmware is GPL-3.0. Retain upstream notices and prepare corresponding source, covered modifications, build instructions and any required installation information with a compliant distribution method. Record upstream work separately from Kubit's contribution. Check each app's own terms before modifying or redistributing it; the firmware license does not establish the apps' licenses.

## Assembly and validation plan

**Motor circuit:** Develop four low-side switching channels: protected 1S positive to motor positive, motor negative to AO3400 drain, source to the protected supply return shared with the ESP32. Drive each gate through 150 Ω and connect its 10 kΩ pull-down to source. Specify a flyback diode across each motor, cathode to motor positive and anode to drain; SS34 remains a candidate pending the motor-current check. Verify the received device pinout, insulated mounting and thermal path before assembly. Keep motor power on the protected 1S branch; the provisional 5 V boost supplies only the selected development-board input.

**Assembly method:** No separate carrier PCB, protoboard or SOT-23 adapter board is included. Resolve a mechanically supported, insulated arrangement for the four AO3400 channels with short current/gate paths and strain relief. Do not infer the MOSFET datasheet current rating for a wire-mounted device. Joseph assembles and tests the motor wiring; learner assembly steps depend on the validated mounting method. Record mass and frame fit. Price solder, insulation, support and testing without duplicating wire or tape. The selected ESP32, GY-521, boost and protection modules remain in the build.

**Bench evidence:** Inspect solder joints and check for shorts before power-up. With propellers removed, confirm motors stay off during boot, reset and disarmed operation; test each PWM output and motor order/direction. Record supply voltage, startup and running current, gate waveform, switching transients, MOSFET temperature and any ESP32 resets at the chosen PWM settings. Set acceptable current/temperature limits from the actual components and layout before a loaded test. Use a restrained setup to measure the intended motor/propeller load; an unloaded spin alone does not establish flight suitability.

**Integration evidence:** Repeat checks with four channels, verify the power path under combined load, calibrate the MPU-6050 and record airframe mass and thrust suitability. Test installation, connection, arming/disarming, available telemetry and motor-stop behaviour separately on iOS and Android, including Wi-Fi loss, app exit and controller reset. Record the command-timeout setting and measured stop time. Progress to restrained stabilisation and then a controlled-flight attempt only after the power, control and motor tests pass. No results are yet recorded.

## 4. Timeline and team

**Milestone 1 — by Sunday 8 November**

First powered bench prototype: identify the exact classic ESP32 and received AO3400 variant, assemble one SOT-23 channel with its resistors and protection, read the MPU-6050 through adapted ESP-Drone, and record propeller-free motor, reset/off-state and power checks. Confirm an installation/build route for each app and bench-test Wi-Fi commands. Produce the first sensor/motor lesson and build log. Use the existing motor set for initial checks; repeat validation with the new matched final-kit set. Confirm AliExpress arrival dates immediately. If critical parts miss this date, report the completed firmware/fixture work and revise the hardware test date without claiming the milestone passed.

**Milestone 2 — by Sunday 22 November**

Assemble and inspect all four AO3400 channels using the validated mounting method, mount the electronics and battery in the printed frame, and complete combined-load current/temperature, mass, motor-order and off-state checks. Validate both ESP-Drone apps and document connection-loss motor stopping. Demonstrate restrained stabilisation, attempting free flight only if the checks pass. Have Glory test the kit or lessons and record feedback and her purchase response; recruit a beginner learner to try the assembly and sensor/motor exercises.

**Final — by Sunday 6 December**

A revised kit with a documented controlled-flight demonstration if achievable, tested lessons and recorded tester feedback. Deliver the priced BOM, proposed retail price, circuit schematic and wiring/mounting records, motor mapping, pinned firmware build instructions, app installation notes and per-assembly inspection/test procedure. Include surface-mount assembly time, test yield, sourcing and source-code delivery in the plan for producing 50 units. Keep this future production estimate separate from the authorised prototype purchases. Document remaining flight or customer-test limitations.

**Who does what**

Bolujo Joseph (team lead): electronics, AO3400 circuit assembly and inspection, firmware, sourcing, integration, and recorded motor/power testing. Hosea-Ramon Precious: 3D frame, electronics mounting, mass/fit checks and lesson design. Ajibola Victory: market and sales research, tester outreach, and product marketing. Glory Akanbi is an external expert tester, not a team member.

## 5. Safety and prior work

**Does your build involve any of these?**

- Mains voltage (220 V): **No**.
- Lithium cells or battery packs you assemble: **Yes — proposed separate 1S LiPo cell and protection board; subject to organiser approval.**
- High current, motors, or anything that moves under power: **Yes**.

**If you ticked any, how you will handle it safely**

We will ask the organiser to rule in writing on our proposed BETAFPV 1S 550 mAh battery combined with a separately purchased 6MOS 1S protection board. The published rule calls for LiFePO4 with BMS or a commercial lithium pack with integrated BMS; if our combination is not approved, we will use an approved alternative. We will use the CX405 charger in **4.20 V LiPo mode**, below the battery's 4.35 V rated full-charge voltage, and verify that the BMS does not cut off prematurely near the 4.20 V endpoint. We will also verify connector polarity, current ratings, and a working power disconnect before power-up. Battery charging and integration will be supervised in a controlled workspace. We will keep hands and observers clear of the propeller area, bench-test without propellers first, then use restrained tests in a clear area before any open flight. The control software will stop motors on lost communication or invalid sensor data, and the operator will have a physical way to disconnect power. We will not demonstrate free flight until these checks pass.

**Anything that already exists**

We own a Freenove ESP32-S3 WROOM N16R8 board, MPU-6050, an earlier 8520 motor/propeller set for bench work, LEDs, a TP4056 Type-C charger module, buck and boost converters, a 1S LiPo cell, and 22 AWG power wire. The owned ESP32-S3 is retained as inventory but is not the selected flight controller. Two replacement classic ESP32 boards and two new MPU-6050 modules are planned purchases; receipt is not yet confirmed. No completed Kubit drone, flight-validated firmware, CAD, or lessons are recorded. Diagnostic firmware setup is documented below; upstream ESP-Drone firmware and apps are existing third-party work. The final kit will use newly purchased motors and propellers. The build uses that inventory plus the replacement board and newly sourced parts.

**One thing you are keeping out of your public posts (optional):** Leave blank unless the team has a specific item it wants withheld.

**Final confirmation:** Submit only after checking the answers, especially battery handling, costs, and any newly completed prior work, against the team's actual plan.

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
