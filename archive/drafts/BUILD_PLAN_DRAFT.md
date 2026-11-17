# Build Nigeria 2026 — Build Plan draft

> Historical working draft, archived on 2 November 2026. Use the [current build plan](../../docs/planning/BUILD_PLAN_FORM.md), [canonical BOM](../../docs/hardware/BOM_WORKSHEET.md) and [component review](../../docs/hardware/COMPONENT_REVIEW.md) for current decisions. References to current uploads or configurations below describe the earlier draft.

**Originally recorded submission deadline: Sunday 18 October 2026 (past).** Confirm the current submission route before using this draft. The team lead says the organiser has cleared the team's participation despite his recent-graduate status; retain that correspondence privately. The official institution name is **Redeemer's University**. This draft contains open fields in square brackets. Replace them with facts before submitting. Do not present estimates, conversations, or tests as completed evidence.

**Current build baseline - 31 October 2026:** One classic ESP32, one MPU-6050, four AO3400 SOT-23 motor-driver channels, and four matched 8520 brushed motors. Adapt ESP-Drone firmware and use its existing iOS and Android apps for local Wi-Fi control. The selected design is awaiting assembly and validation; exact board, mounting, app compatibility and remaining prices are open. `../../docs/planning/BUILD_PLAN_FORM.md` is the current plan and `../../docs/hardware/BOM_WORKSHEET.md` holds cost allocations.

This is an earlier working draft; use `../../docs/planning/BUILD_PLAN_FORM.md` and `../../docs/hardware/BOM_WORKSHEET.md` for current component decisions.

## 1. What we are building

**Track:** Embedded / IoT (proposed).

**Problem:** Redeemer's University Electronics Club is a proposed first learner group, focusing on Computer Engineering and Electrical/Electronics Engineering students across levels; participation is not yet confirmed. During five years studying Computer Engineering, Joseph gained a useful academic foundation but observed a gap between it and the practical robotics/embedded skills expected in industry. He saw classmates and newer students face the same need to learn beyond the department's provision. The kit aims to give them an affordable sequence of real assembly, testing, and debugging exercises. This is Joseph's observation, not a quantified survey or a confirmed purchase decision.

**Who has the problem:** Proposed first group: Computer Engineering and Electrical/Electronics Engineering learners associated with Redeemer's University Electronics Club. [Confirm the club's involvement and approximate number of learners.] Glory Akanbi will be the first independent expert user of the prototype; Joseph will test internally. Recruit at least one beginner learner from the club to test whether the teaching material works. A broad claim about all Nigerian engineering students is not the first market we will test.

**Product:** An affordable, reusable microdrone learning kit, targeted at a selling price of **₦50,000–₦65,000** if its real landed cost permits. A learner assembles the kit, reads sensor data, tests motor control, and works through a short sequence of increasingly difficult exercises. The existing ESP-Drone iOS and Android apps provide Wi-Fi control; sensor and telemetry exercises make the behaviour visible. The final prototype should demonstrate a safe controlled flight or a clearly explained, repeatable flight test, as well as a learner completing the exercises. The target price is a hypothesis, not a confirmed margin.

**Scope for six weeks:** A single working airframe, safe power and motor control, basic stabilisation, ESP-Drone firmware integration and existing iOS/Android app validation, and four proposed introductory lessons: hardware and safety, sensor readings, motor control, and controlled flight with telemetry. A broad “zero to hero” course is a longer-term product; for this competition we will test whether beginners can complete the first meaningful steps using the kit.

## 2. Evidence of demand

**Named prospective buyer and tester:** Glory Akanbi, a drone engineer and robotics enthusiast, has discussed possibly buying the kit and is willing to be its first expert tester. A purchase is **not** agreed. [Record what she currently uses for teaching/learning, what she finds missing, and whether she would pay within the target range.]

**How we will test demand:** Show Glory the assembled prototype and lesson sequence by **22 November**, observe her using or reviewing them, record what she would change and whether she would buy or recommend a pilot at a stated price. With her consent, retain a dated note, quote, or recording for the judges. Joseph will self-test the build. [Recruit and name at least one beginner learner from the proposed club; no learner has agreed yet.]

**Other conversations:** Emmanuel Akingbade has raised a concern about complexity; [record his exact concern and the result of the follow-up]. YFE Embedded has heard about the competition but has not yet reviewed this product; [name a contact and arrange a specific review if useful]. Neither is a confirmed buyer at this stage.

## 3. How it works, parts, and budget

**Earlier text sketch:** The [redrawn block diagram PDF](../exports/2026-10-31/BLOCK_DIAGRAM.pdf) is the current form upload.

```text
Compliant battery pack → protected power distribution → regulated supply → classic ESP32 / ESP-Drone
                                               └──────→ motor cutoff → four drivers → four 8520 motors
MPU-6050 motion sensor ↔ classic ESP32 ↔ Wi-Fi ↔ ESP-Drone iOS/Android apps
Classic ESP32 → motor commands to the four drivers
Guided lessons → learner uses the kit and interface
```

**Owned parts:** Freenove ESP32-S3 WROOM N16R8 board (FNK0099); MPU-6050; an earlier set of four 3–5 V 8520 motors (two clockwise and two counterclockwise) with matched 45 mm propellers for bench tests; LEDs; TP4056 Type-C charger module; buck and boost converters; 1S LiPo cell; and 22 AWG power wire. A **new** matched set of four 8520 motors and props will be purchased for the final kit and priced in its BOM. The owned S3 board is no longer the selected controller. Two classic ESP32 boards at ₦5,866 each and two MPU-6050 modules at ₦1,766.16 each are planned from AliExpress; verify the ESP32 board's exact input supply, GPIOs and mass before finalizing the proposed 5 V boost path. No finished Kubit drone, adapted firmware, CAD, or lessons are recorded. ESP-Drone firmware and apps are pre-existing third-party work.

**Still to specify or source:** Four AO3400 SOT-23 motor-driver channels (MOSFET selected; mounting, flyback protection and electrical validation pending); 3D-printed frame; a rule-compliant battery pack and matching charger; connectors and fasteners. The AO3400 is selected; its assembled channels, exact ESP32 board, propeller fit, battery and power path still need electrical and weight checks. A separate 2S charger/protection board is not suitable for the proposed 1S system. Possible suppliers: Microscale, Hub360, AliExpress. Confirm arrival dates for any imported critical parts.

**Battery and safety:** Declare the lithium battery and powered moving parts in the official plan. The published rules permit a LiFePO4 pack with a BMS or a **commercial lithium pack with an integrated BMS**. The selected BETAFPV BT2.0 1S 550 mAh battery with a separate 6MOS protection board remains provisional under that rule. Charge only to 4.20 V using the CX405 in LiPo mode, with a correctly wired BT2.0 adapter. The old cell and TP4056 remain inventory rather than the selected charging path. Ask the plan reviewer explicitly whether a team-assembled 1S LiPo with a separate BMS is approved; follow the written answer and use a compliant pack if rejected. A TP4056 charger module is not a substitute for BMS compliance. Document the chosen pack's continuous and peak discharge ratings, mass, and charger. Include a clear motor stop method, bench tests without propellers, and staged tethered tests in a clear area before free flight.

**Bill of materials and price:** Fill in real part numbers, quantities, supplier, availability, and Nigerian naira prices before submitting. Include parts already owned, shipping, 3D-print material, failed/replacement parts, charger, and packaging. [Link or attach the itemised BOM.] Prototype budget: **₦[itemised estimate needed]**, funded by Joseph and the team. Proposed selling price: **₦50,000–₦65,000**, pending the actual landed unit cost and margin. Estimate what would change at 50 units: assembly method, sourcing, quality test, enclosure/frame print time, replacement parts, and support for the learning material.

**Parts requirement:** Joseph reports more than **₦25,000 in precompetition component purchases**. The rules count past *Microscale* purchases toward the 1 November threshold. [Confirm at least ₦25,000 was spent at Microscale, and keep order numbers and the purchasing email available privately so the organiser can verify them. Purchases from Hub360 or AliExpress do not count.]

**Purchase update - 31 October 2026:** Joseph plans to buy 2 classic ESP32 boards from AliExpress at ₦5,866 each (₦11,732 total), 2 MPU-6050 modules from AliExpress at ₦1,766.16 each (₦3,532.32 total), and 1 roll of double-sided tape, 1 m long × 20 mm wide × 1 mm thick, at ₦1,776.16 (supplier unconfirmed). These are recorded as unit prices; purchase/payment, delivery, product links and shipping/tax treatment are not yet confirmed. The new purchase subtotal is **₦17,040.48**. One kit still uses one ESP32 and one MPU-6050; the second units are planned inventory, not extra parts fitted to that kit. Allocate tape by measured length used per kit at ₦1.77616 per mm; do not charge the full roll to every kit or duplicate it in other assembly consumables.

**Motor-driver update - 31 October 2026:** Select four AO3400 N-channel MOSFETs per drone (AliExpress listing: AO3400 / A09T, SOT-23). One 100-piece pack costs **₦2,694**, equivalent to **₦26.94 each** and **₦107.76 for four per kit**. Charge the full pack to the planned purchase budget and only four devices to one kit; 96 devices remain after the first kit, enough for 24 further four-motor sets before losses. Exact supplier link, delivered variant and shipping/tax remain to be confirmed. Keep the 150 Ω gate resistors, 10 kΩ pull-downs and external motor-transient protection; provide SOT-23 pads on the carrier PCB or price suitable adapters.

The known partial planned purchase subtotal is **₦41,626.31**, including the full ₦2,694 AO3400 pack and previously listed charger shipping; see `../../docs/hardware/BOM_WORKSHEET.md` for quantities and outstanding costs.

**Execution reference:** Follow the assembly and validation sequence in [the current build plan](../../docs/planning/BUILD_PLAN_FORM.md). Joseph prepares and tests the surface-mount carrier; learners assemble the kit around it and perform the guided measurements. Quote carrier assembly, inspection and bench adapters separately. Delivery dates may require milestone revision; no powered-test results are yet recorded.

## 4. Timeline and team

**8 November — first power-on:** Assemble one AO3400 SOT-23 channel, including the gate resistor, pull-down and transient protection. The classic ESP32 running adapted ESP-Drone reads the MPU-6050 and drives one motor on the bench. Record reset/off-state, current and temperature checks; repeat with the final motor before approving the channel. Show sensor values and motor response in a dated video. A first lesson lets a learner reproduce one of those observations. No free flight is needed for this milestone.

**22 November — working prototype and buyer check:** Four tested AO3400 channels on a lightweight carrier, motors, frame, power system and ESP-Drone apps are integrated. Check combined-load current/temperature, motor order, mass and connection-loss stopping on each phone platform. Demonstrate a tethered control test in a clear area, progressing to controlled flight only if stability and battery checks pass. Glory tests the kit or lesson sequence; record her response and any observed learner difficulty.

**6 December — final submission:** Demonstrate the improved kit doing its core task, with the learner exercises, buyer feedback, real landed cost and proposed selling price, and a practical plan for making 50 units. Supply the judges with clear schematic, code, BOM, assembly/test instructions, and build log.

**Team responsibilities:** Bolujo Joseph (team lead): hardware, firmware, sourcing, and initial user testing. Hosea-Ramon Precious: 3D frame design and lessons. Ajibola Victory: market and sales research, customer outreach, and product marketing. Glory Akanbi: independent expert testing, not a team member. Joseph will coordinate the build log and documentation with the team.

**Public build log:** Publish real progress in at least four of the six build weeks, plus both milestone posts, tagging the organiser and using **#BuildNigeria2026**. Public posts can show tests, failures, and improvements without revealing the full circuit, firmware, or supplier details. [Optional: name one subsystem to withhold from public posts in the private Build Plan.]

## 5. Prior work and declarations

**Existing work before 26 October:** No completed drone, firmware, CAD, dashboard, or lessons. The owned components listed above are the starting inventory. Judges score work built during the programme, so document that work separately.

**Safety declarations:** Lithium battery and powered moving parts. [Also tick high current or any other official form item if applicable after the circuit is specified.] No mains-powered part is currently planned.

**Open decisions before submission:** Confirm the proposed club can provide learners; recruit one novice learner tester; fill the itemised BOM and prototype budget; seek written battery clarification in the plan; confirm AO3400 mounting, motor-transient protection and electrical validation. Glory has agreed to test but has not committed to buy. The organiser has reportedly cleared participation. Do not silently fill the remaining items with guesses.
