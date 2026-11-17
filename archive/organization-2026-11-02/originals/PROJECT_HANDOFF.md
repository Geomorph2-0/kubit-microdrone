# Kubit — project handoff

**Supporting-component review — 1 November 2026:** Separate carrier/protoboard and SOT-23 adapter PCBs are removed. The selected assembled modules remain. Keep four gate pull-downs, four gate resistors and four flyback diodes; use the proposed motor-noise/bulk capacitors and battery divider in [COMPONENT_REVIEW.md](COMPONENT_REVIEW.md). Extra GY-521 pull-ups, module bypass parts and external LEDs are conditional/optional. Board-free AO3400 mounting remains to be resolved and thermally checked. Earlier PDF exports and diagrams are historical snapshots.

**Motor and sensor identification — 1 November 2026:** [Microscale motor pair](https://www.microscale.net/products/a-set-of-propellers-and-brushless-motor?variant=47680998670611): seller specifies 3.7 V DC, 0.8 A (load conditions unspecified), 55,000 rpm and 45 mm CW/CCW props. Price is ₦5,000 per pair before VAT/shipping; two pairs remain ₦10,000. Verify the expected two-wire brushed type because the description also says “brushless”; startup/stall current remains unknown. The sensor is the [GY-521 MPU-6050 module](https://www.aliexpress.com/item/1005007169577953.html), advertised 3–5 V VCC; onboard regulator, capacitors and I2C pull-ups are expected but must be checked on the delivered clone. Prior recorded sensor price remains ₦1,766.16; no revised price or completed purchase was stated.

This is a **summary of the conversation, not a full transcript**, for continuing work in a Codex project.

**Current build baseline - 31 October 2026:** One classic ESP32, one MPU-6050, four AO3400 SOT-23 motor-driver channels, and four matched 8520 brushed motors. Adapt ESP-Drone firmware and use its existing iOS and Android apps for local Wi-Fi control. The selected design is awaiting assembly and validation; board revision/flash capacity, mounting, app compatibility and remaining prices are open. `BUILD_PLAN_FORM.md` is the current plan and `BOM_WORKSHEET.md` holds cost allocations.

**Public-page update (23 October 2026; control approach revised 31 October):** The user's latest public positioning broadens Kubit's audience to drone enthusiasts, makers, hardware enthusiasts, robotics clubs, and curious builders in Nigeria. The proposed offering combines a microdrone hardware kit, a guided learning platform, and Wi-Fi phone control using the existing ESP-Drone iOS and Android apps. `PUBLIC_PAGE.md` holds the public copy, with the latest-update paragraph aligned to the current build baseline. The product name remains “Kubit (or Kubit MicroDrone)” pending a final choice. This updates the public messaging; it does not establish completed hardware tests or change the prototype's recorded status. The earlier learner-focused plan below remains background context.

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

**Primary files:** `BUILD_PLAN_FORM.md` is the latest field-by-field Build Nigeria plan. `BOM_WORKSHEET.md` is the one-kit BOM and prototype cash worksheet. `FORGE_BOM_REQUEST.md` is the copy-ready request for remaining prices. `BLOCK_DIAGRAM.pdf` and `BLOCK_DIAGRAM.png` are the latest diagram. `COWRYWISE_APPLICATION.md` contains the short Cowrywise form answers. `BUILD_PLAN_DRAFT.md` and `BUILD_PLAN_SUBMISSION.md` are earlier working drafts.

**Still open:** ESP32 board revision, flash capacity, supply and mass; ESP32 product link and delivered GY-521 clone circuit, tape supplier, delivery dates, shipping/tax and tape allocation; iOS/Android app installation and compatibility; board/motor adaptation and hardware validation of the recorded ESP-Drone/ESP-IDF versions; motor type and current under propeller/startup load; AO3400 delivered variant, SOT-23 mounting and motor-current/thermal validation; remaining supplier quotes and total budget; final charger inclusion per sold kit; BT2.0 adapter; beginner learner tester; organiser's battery ruling. The main plan and BOM should be updated when prices or design choices change.

## ESP32 software configuration — 31 October 2026

The selected development board is now identified as **ESP32-D0WD-V3, 38-pin
WROOM-32 DevKit**. The active firmware target has moved from the earlier ESP32-S3 diagnostic
build to classic `esp32`, using **ESP-IDF v5.5**. The classic ESP32 diagnostic
build completed successfully on 31 October 2026, with 27% of its application
partition free. Flash
capacity, exact board revision, supply and wiring still require verification.
The owned Freenove ESP32-S3 remains inventory.

The reproducible defaults and hardware follow-up steps are in
[the ESP32 setup notes](esp-drone/docs/kubit-esp32.md). The configuration keeps
motor and sensor initialization disabled in the portable diagnostic profile,
uses native Wi-Fi with ESP-NOW disabled, and disables position-hold. No board is
currently available; compiling firmware does not establish sensor operation,
app compatibility, motor performance or flight tuning. The earlier S3
configuration and flash artifacts are retained under
`firmware-archives/esp32s3-diagnostic-2026-10-31/`.
