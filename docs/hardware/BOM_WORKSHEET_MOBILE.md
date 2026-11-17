# Microdrone learning kit — BOM worksheet (mobile)

**Supporting-component review — 1 November 2026:** Separate carrier/protoboard and SOT-23 adapter PCBs are removed. The selected assembled modules remain. Keep four gate pull-downs, four gate resistors and four flyback diodes; use the proposed motor-noise/bulk capacitors and battery divider in [COMPONENT_REVIEW.md](COMPONENT_REVIEW.md). Extra GY-521 pull-ups, module bypass parts and external LEDs are conditional/optional. Board-free AO3400 mounting remains to be resolved and thermally checked. Earlier PDF exports and diagrams are historical snapshots.

**Motor and sensor identification — 1 November 2026:** [Microscale motor pair](https://www.microscale.net/products/a-set-of-propellers-and-brushless-motor?variant=47680998670611): seller specifies 3.7 V DC, 0.8 A (load conditions unspecified), 55,000 rpm and 45 mm CW/CCW props. Price is ₦5,000 per pair before VAT/shipping; two pairs remain ₦10,000. Verify the expected two-wire brushed type because the description also says “brushless”; startup/stall current remains unknown. The sensor is the [GY-521 MPU-6050 module](https://www.aliexpress.com/item/1005007169577953.html), advertised 3–5 V VCC; onboard regulator, capacitors and I2C pull-ups are expected but must be checked on the delivered clone. Prior recorded sensor price remains ₦1,766.16; no revised price or completed purchase was stated.

This is the **one-kit bill of materials** for the proposed ₦50,000–₦65,000 selling price. Enter a replacement price for owned parts too: a customer kit must be reproducible. Use exact part names, suppliers, quantities, stock, and delivery time in the Build Plan. Prices and weights are intentionally blank until checked.

### C1 — Classic ESP32 development board, ESP32-WROOM-32 family; exact board, input supply and GPIOs to confirm

- Qty per kit: 1
- Owned?: Planned purchase: 2
- Supplier / SKU: AliExpress; Joseph's price, exact listing pending
- Unit price (₦): **5,866**
- Extended price (₦): **5,866**
- Unit mass (g): **weigh board**

### C2 — GY-521 MPU-6050 module; advertised 3–5 V VCC, verify 3.3 V logic

- Qty per kit: 1
- Owned?: HW-123 owned for bench tests; 2 GY-521 modules planned
- Supplier / SKU: [AliExpress GY-521](https://www.aliexpress.com/item/1005007169577953.html); Joseph's recorded price
- Unit price (₦): **1,766.16**
- Extended price (₦): **1,766.16**
- Unit mass (g): [ ]

### M1 — New 8520 brushed motor, **clockwise**; seller: 3.7 V, 0.8 A (load unspecified); verify brushed type and peak current

- Qty per kit: 2
- Owned?: **Buy new**
- Supplier / SKU: [Microscale pair](https://www.microscale.net/products/a-set-of-propellers-and-brushless-motor?variant=47680998670611); before VAT/shipping
- Unit price (₦): **2,500 allocated, including propeller**
- Extended price (₦): **5,000**
- Unit mass (g): [ ]

### M2 — New 8520 brushed motor, **counterclockwise**; seller: 3.7 V, 0.8 A (load unspecified); verify brushed type and peak current

- Qty per kit: 2
- Owned?: **Buy new**
- Supplier / SKU: [Microscale pair](https://www.microscale.net/products/a-set-of-propellers-and-brushless-motor?variant=47680998670611); before VAT/shipping
- Unit price (₦): **2,500 allocated, including propeller**
- Extended price (₦): **5,000**
- Unit mass (g): [ ]

### P1 — New 45 mm clockwise propeller, bundled with new motors; 45 mm per seller; shaft fit to confirm

- Qty per kit: 2
- Owned?: **Buy new**
- Supplier / SKU: Same motor bundle
- Unit price (₦): **Included in M1/M2**
- Extended price (₦): **0 additional**
- Unit mass (g): [ ]

### P2 — New 45 mm counterclockwise propeller, bundled with new motors; 45 mm per seller; shaft fit to confirm

- Qty per kit: 2
- Owned?: **Buy new**
- Supplier / SKU: Same motor bundle
- Unit price (₦): **Included in M1/M2**
- Extended price (₦): **0 additional**
- Unit mass (g): [ ]

### D1 — **AO3400 / A09T** N-channel MOSFET, SOT-23; verify delivered variant

- Qty per kit: 4
- Owned?: Planned purchase: 100-piece pack
- Supplier / SKU: AliExpress; exact listing pending
- Unit price (₦): **26.94 allocated**
- Extended price (₦): **107.76**
- Unit mass (g): [ ]

### D2 — Schottky flyback diode, one per motor; SS34 3 A/40 V **candidate**, verify repetitive peak/thermal ratings

- Qty per kit: 4
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### D3 — **150 Ω gate resistor and 10 kΩ gate pull-down resistor**

- Qty per kit: 4 of each
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### D4a — Recommended motor brush-noise ceramic capacitor: **100 nF, ≥25 V**, starting value; inspect existing suppression

- Qty per kit: 4
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### D4b — Recommended motor-bus bulk capacitor: **330 µF, ≥10 V, low ESR**; trial range 220–470 µF, verify ripple/inrush

- Qty per kit: 1
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### D4c — Additional local module bypass: 100 nF + about 10 µF, ≥10 V, only where missing or needed after noise checks

- Qty per kit: 0 baseline; conditional
- Owned?: [ ]
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### C3 — Extra I²C pull-ups, **4.7 kΩ** starting value to 3.3 V, only if GY-521 pull-ups absent/inadequate

- Qty per kit: 0 baseline; up to 2 conditional
- Owned?: [ ]
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### B1 — **BETAFPV BT2.0 1S 550 mAh LiHV battery**; rated 4.35 V full, operated at **4.20 V charge limit**

- Qty per kit: 1
- Owned?: No
- Supplier / SKU: [AliExpress listing](https://a.aliexpress.com/_EyrjXDo); **use Joseph's price, not listing price**
- Unit price (₦): **7,500**
- Extended price (₦): **7,500**
- Unit mass (g): [ ]

### B1a — **1S 6MOS Li-ion protection board**; 12 A continuous, 15 A trip, 4.25 ± 0.05 V overcharge detection

- Qty per kit: 1
- Owned?: No; sold as 5-pack
- Supplier / SKU: [AliExpress listing](https://www.aliexpress.com/item/1005005750061279.html)
- Unit price (₦): **734 allocated**
- Extended price (₦): **734**
- Unit mass (g): **0.85**

### B2 — Mating **BT2.0 connector**, power wire, and strain relief

- Qty per kit: 1 set
- Owned?: Some 22 AWG wire
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### B3 — **MT3608 1S-to-5 V boost module**

- Qty per kit: 1
- Owned?: Ownership of this exact module unconfirmed
- Supplier / SKU: [exact module link]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### B4 — Accessible power disconnect provided by B2 connector; separate current-rated switch only if required by final mounting

- Qty per kit: 0 extra baseline
- Owned?: [ ]
- Supplier / SKU: Included in B2
- Unit price (₦): —
- Extended price (₦): **0 additional**
- Unit mass (g): —

### B5 — **AOKoda CX405 4CH charger**; select **4.20 V LiPo mode**, 500 mA/channel; requires suitable BT2.0 adapter/connector; whether sold kit includes one TBD

- Qty per kit: 0 or 1
- Owned?: No; one needed for prototype
- Supplier / SKU: [AliExpress listing](https://www.aliexpress.com/item/1005005769223704.html)
- Unit price (₦): **7,756**
- Extended price (₦): **0 or 7,756**
- Unit mass (g): —

### B6 — Recommended battery sensing: **2 × 100 kΩ, 1% + 1 × 100 nF ceramic**; protected/switched supply to ADC1, firmware/calibration required

- Qty per kit: 1 set
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### F1 — 3D-printed frame, including material and print time

- Qty per kit: 1
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### F3 — Screws, standoffs, vibration mounting, and fasteners

- Qty per kit: 1 set
- Owned?: [ ]
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### F4 — Double-sided tape: 1 m roll, 20 mm wide, 1 mm thick

- Qty per kit: Length used per kit TBD
- Owned?: Planned purchase: 1 roll
- Supplier / SKU: [supplier / listing pending]; Joseph's price
- Unit price (₦): **1,776.16 / roll**
- Extended price (₦): **1.77616 × length in mm**
- Unit mass (g): Weigh length used

### U1 — Optional external status LEDs and calculated series resistors; omit from minimum build

- Qty per kit: 0 baseline; up to 2 of each optional
- Owned?: LEDs owned
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): **0 baseline**
- Unit mass (g): [ ]

### U2 — Printed quick-start card / QR link to software and lessons

- Qty per kit: 1
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]

### S1 — Packaging and shipping/import cost allocated to one kit

- Qty per kit: 1
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): —

### L1 — SOT-23 assembly, joint inspection, per-channel and combined-load test labour allocated to one kit

- Qty per kit: 1
- Owned?: No
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): —

### A1 — Solder, insulation, strain relief and mechanical support for board-free wiring; do not duplicate B2 wire or F4 tape

- Qty per kit: 1 set
- Owned?: [ ]
- Supplier / SKU: [ ]
- Unit price (₦): [ ]
- Extended price (₦): [ ]
- Unit mass (g): [ ]


**Motor/propeller price update - 1 November 2026:** Joseph quotes **₦5,000 per pair**, containing one clockwise and one counterclockwise 8520 motor with their corresponding propellers. One drone needs **two pairs: ₦10,000 total**, including all four propellers. For the separate BOM rows, allocate ₦2,500 to each motor with its propeller; the propeller rows carry no additional cost. The supplied Microscale listing confirms 45 mm props and gives 3.7 V / 0.8 A motor specifications; load conditions, startup/stall current, motor type, shaft fit, final shipping/tax and purchase status remain unconfirmed.

**Controller change (31 October 2026):** The owned Freenove ESP32-S3 is not included in this kit BOM. The planned purchase is two classic ESP32 boards at ₦5,866 each, with one allocated to the kit. Use ESP-Drone firmware and the existing iOS/Android apps; installation and hardware compatibility remain to be tested.

**Purchase update - 31 October 2026:** Joseph plans to buy 2 classic ESP32 boards from AliExpress at ₦5,866 each (₦11,732 total), 2 MPU-6050 modules from AliExpress at ₦1,766.16 each (₦3,532.32 total), and 1 roll of double-sided tape, 1 m long × 20 mm wide × 1 mm thick, at ₦1,776.16 (supplier unconfirmed). These are recorded as unit prices; purchase/payment, delivery, product links and shipping/tax treatment are not yet confirmed. The new purchase subtotal is **₦17,040.48**. One kit still uses one ESP32 and one MPU-6050; the second units are planned inventory, not extra parts fitted to that kit. Allocate tape by measured length used per kit at ₦1.77616 per mm; do not charge the full roll to every kit or duplicate it in other assembly consumables.

**Motor-driver update - 31 October 2026:** Select four AO3400 N-channel MOSFETs per drone (AliExpress listing: AO3400 / A09T, SOT-23). One 100-piece pack costs **₦2,694**, equivalent to **₦26.94 each** and **₦107.76 for four per kit**. Charge the full pack to the planned purchase budget and only four devices to one kit; 96 devices remain after the first kit, enough for 24 further four-motor sets before losses. Exact supplier link, delivered variant and shipping/tax remain to be confirmed. Keep the 150 Ω gate resistors, 10 kΩ pull-downs and external motor-transient protection; separate carrier and adapter PCBs are now excluded; resolve mechanical support, insulation and heat removal for the AO3400 assembly.

**Electrical integration:** The [AOS AO3400 datasheet](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400.pdf) specifies a 30 V drain-source rating. At VGS = 2.5 V, ID = 4 A and TJ = 25°C, RDS(on) is 24 mΩ typical and 52 mΩ maximum. The advertised 24 mΩ is not a guaranteed maximum at the ESP32's 3.3 V drive. The 5.8 A headline current is listed at VGS = 10 V and depends on thermal conditions; it is not a validated continuous motor current for the chosen mounting. Confirm the received part/variant and pinout, then measure motor startup current, switching behaviour and temperature at the actual 3.3 V gate drive and PWM settings. SOT-23 mounting, insulation and thermal behaviour must be resolved without assuming a carrier or adapter PCB.

**Known priced components per kit:** ₦25,973.92 for one ESP32, one MPU-6050, four AO3400 MOSFETs, four motors with bundled propellers, one battery and one allocated protection board. This is a partial subtotal, excluding tape allocation, charger, remaining parts, shipping, tax and labour.

**Kit landed cost:** ₦[sum of extended prices]. **Proposed sale price:** ₦50,000–₦65,000. Calculate gross margin at each price as `price − landed cost` and `(price − landed cost) / price × 100%`. If landed cost reaches or exceeds ₦50,000, the lower target price is not viable.

The selected path is the **550 mAh BETAFPV BT2.0 1S LiHV battery charged only to 4.20 V**, paired with the linked **6MOS 1S Li-ion protection board** and AOKoda CX405 in **4.20 V LiPo mode**. Joseph reports **₦7,500 per battery**; its 4.35 V full-charge rating remains true, but the chosen lower charge limit gives less usable capacity. The seller describes the 6MOS board as **12 A continuous**, **15 A overcurrent detection**, and **4.25 ± 0.05 V overcharge detection**. The 5-board lot is listed at **₦3,670** (₦734/board, excluding shipping/tax). Because the cutoff tolerance begins at 4.20 V, the board may interrupt a 4.20 V charge near its endpoint; verify the assembled battery/charger behavior before use. The CX405 costs **₦7,756**, with listed shipping **₦2,965.83** (tax excluded), and lists mCPX/MOLEX/JST connectors, so include a compatible BT2.0 adapter or connector modification. The competition organiser's written ruling on this separately assembled pack is pending. The version-one controller uses the existing ESP-Drone iOS and Android apps over local Wi-Fi with adapted ESP-Drone firmware on a classic ESP32, so no separate transmitter or receiver is in this base BOM. Include a fail-safe motor stop in firmware.

## Prototype-only purchases and cash budget

These are required prototype purchases that differ from the per-kit allocation above. The previously owned 8520 motors and propellers can be used for initial bench tests; the four newly purchased motors and matching props above are the planned final-kit parts. Record actual prices and who pays. Purchase quantities include Joseph's two ESP32 boards, two MPU-6050 modules, one tape roll, one 100-piece AO3400 pack and two motor/propeller pairs. Do not add extra stock beyond the stated purchases.

### 8520 motor pair with matching propellers (1 CW + 1 CCW)

- Suggested quantity: 2 pairs
- Price (₦): **10,000** (2 × 5,000)
- Purpose: Four motors and four included propellers; Joseph's quote

### Classic ESP32 development board

- Suggested quantity: 2 planned
- Price (₦): **11,732** (2 × 5,866)
- Purpose: AliExpress; one board per kit, second unit held as inventory

### MPU-6050 module

- Suggested quantity: 2 planned
- Price (₦): **3,532.32** (2 × 1,766.16)
- Purpose: AliExpress; one module per kit; existing owned module remains inventory

### Double-sided tape, 1 m × 20 mm × 1 mm

- Suggested quantity: 1 roll planned
- Price (₦): **1,776.16**
- Purpose: Full roll in purchase budget; allocate measured length to each kit

### BETAFPV BT2.0 1S 550 mAh battery

- Suggested quantity: 1
- Price (₦): **7,500**
- Purpose: Selected battery, operated at 4.20 V charge limit

### AO3400 / A09T MOSFET pack

- Suggested quantity: 1 pack of 100 planned
- Price (₦): **2,694**
- Purpose: Four per drone; 96 remain after first kit; AliExpress

### AOKoda CX405 charger for prototype use

- Suggested quantity: 1
- Price (₦): 7,756 + 2,965.83 listed shipping, before tax
- Purpose: **4.20 V LiPo mode**; BT2.0 adapter still needed

### 6MOS protection-board purchase

- Suggested quantity: 1 five-board lot
- Price (₦): 3,670 before shipping/tax
- Purpose: Seller's minimum lot; one board used in first kit, four unused

### Delivery fees and outside printing

- Suggested quantity: [ ]
- Price (₦): [ ]
- Purpose: Complete the prototype


**Known partial prototype purchase budget:** **₦51,626.31** = ₦10,000 for two motor/propeller pairs + ₦2,694 for the AO3400 pack + ₦17,040.48 for the board/sensor/tape purchases + the previous ₦21,891.83 battery/protection-board/charger subtotal (including only the previously listed ₦2,965.83 charger shipping). This is planned expenditure, not confirmed payment or a complete project budget. Other parts, unrecorded shipping, tax, delivery and printing remain to be added. Joseph and the team will fund it. **Microscale eligibility:** Joseph reports over ₦25,000 in prior component purchases; confirm that at least ₦25,000 was spent at Microscale. Keep receipts and the registration-linked purchasing email for private verification.

## Decisions that determine the parts

1. Use the **550 mAh BT2.0** variant of the linked BETAFPV battery at Joseph's **₦7,500** price, but charge it only to **4.20 V**. Select the linked **6MOS** protection board and put the CX405 in **4.20 V LiPo mode** with a correctly wired BT2.0 adapter. Check for premature BMS cutoff near full charge and ask the organiser whether the assembled combination meets the competition battery rule.
2. Buy two of the recorded Microscale motor/propeller pairs. Confirm brushed motor type and obtain or measure propeller-loaded/startup current; the listing's 0.8 A has no test conditions.
3. Record the exact ESP32 listing and both delivery dates; the GY-521 listing is now recorded. The ESP32 price is ₦5,866 each, quantity two; confirm exact board, mass, GPIOs and power input. Retain the MT3608 5 V supply as provisional until the selected board input is checked; do not apply 5 V to a bare ESP32 module. Confirm whether the owned boost module is an MT3608.
4. Validate the existing ESP-Drone iOS and Android apps separately with the adapted firmware: installation, Wi-Fi connection, commands, available telemetry, connection-loss detection and a fail-safe motor stop. No custom browser controller is planned.
5. Provide SOT-23 mounting for the selected AO3400 devices and verify pinout, 3.3 V gate-drive switching, motor startup current and thermal behaviour. No carrier or adapter PCB purchase is included.
6. Confirm AliExpress arrival dates and local availability for milestone-critical parts. If parts miss the 8 November or 22 November targets, record completed work and revise the affected test date. Any replacement quote is separate from the planned quantities; do not silently add another order.

**Assembly and test costing:** Follow the [current build plan](../planning/BUILD_PLAN_FORM.md): one supported/insulated AO3400 bench channel, then four channels, then loaded integration and app checks. Include soldering, inspection, mounting and test time in L1 and non-duplicated consumables in A1. Carrier, protoboard and adapter PCB lines are removed; final board-free mounting remains unresolved.

Price candidates through Microscale, Hub360, and AliExpress. Record *one chosen supplier* and a backup for each critical part. The Build Plan should show real part names and rough prices even where final engineering choices remain open. A 15 A label on a protection board does not establish the motors' current, pack capability, or competition compliance.
