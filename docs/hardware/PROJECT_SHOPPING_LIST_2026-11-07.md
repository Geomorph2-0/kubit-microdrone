# Project shopping checklist — 7 November 2026

> **Note, 18 Nov 2026 (added; the text below is unchanged):** This checklist is the 7 Nov snapshot. Since then the user has reported fitting diodes, resistors and four motors on the bench, and reported ordering SOT-23-to-DIP adapter PCBs (13 Nov, unverified). Delivery and stock are not reconciled (T11/T12). Current status: [master tracker](../../docs/planning/PROJECT_TRACKER.md).

For one four-motor prototype and its bench tests. Quantities are total required,
not an instruction to duplicate owned parts. Prices and supplier availability
have not been quoted. This checklist consolidates the BOM and latest inventory;
it does not place an order or change the selected architecture.

## Confirmed available

- Working classic ESP32 and original HW-123, soldered together; USB data cable.
- AO3400 / A09T MOSFET available; quantity not confirmed.
- 150 Ω and 10 kΩ resistors available; quantities not confirmed.
- 330 µF, 10 V capacitors available; low-ESR/ripple specification unconfirmed.
- A two-wire motor available; exact motor size/rating and total count unconfirmed.
- One bare unprotected Li-ion cell, measured 3.92 V by Joseph. This is not
  acceptance of its current capability or selection as the flight battery.
- Multimeter and soldering capability used during the current work.

## Small components to obtain or top up

| Item | Total for one prototype | Purpose and purchase note |
| --- | ---: | --- |
| Schottky flyback diode | 4 | Definitely missing. 1N5822, 3 A/40 V, wire-leaded, is convenient for the bench. One per motor. A smaller SS34 can be evaluated for the flight assembly instead; do not buy both sets automatically. Actual current/thermal behavior remains to test. |
| 100 nF ceramic capacitor, marked 104, ≥25 V | 5 | Four for motor brush suppression, one for battery ADC divider. Suppression value is a starting point. Check whether a motor already has suppression fitted. |
| 100 kΩ, 1% resistor | 2 | Equal battery-voltage divider; ADC configuration and meter calibration still required. |
| AO3400 / A09T MOSFET | 4 | Top up owned stock only. No new 100-piece pack requirement. |
| 150 Ω resistor | 4 | One series gate resistor per motor. Top up only. |
| 10 kΩ resistor | 4 | One gate-source pull-down per motor. Top up only. |
| 330 µF, ≥10 V, low-ESR bulk capacitor | 1 | Already available in value/voltage. Check type and condition before buying another. Current ripple and inrush remain to validate. |
| Local bypass parts | Conditional | 100 nF and roughly 10 µF/≥10 V only if local bypass is missing or noise measurements justify it. Not another unconditional set. |
| 4.7 kΩ I2C pull-ups | Conditional, up to 2 | Existing sensor bus already works. No automatic extra pull-ups. |

The 1N5822 is a bench-friendly selection, not a claim that its mass or heating
is suitable for the final airframe. Its average-current rating depends on the
manufacturer's conditions; motor turn-off current and PWM heating still matter.
[Vishay specification](https://www.vishay.com/docs/88526/1n5820.pdf).
Motor-terminal ceramic suppression follows
[Pololu's motor-noise guidance](https://www.pololu.com/docs/0J15/9).

## Power and propulsion: check ownership before purchase

| Item | Quantity | Required specification or unresolved choice |
| --- | ---: | --- |
| Matched 8520 brushed motor and propeller sets | 4 motors, 4 props total | Two CW and two CCW, planned 45 mm props, correct shaft fit. Previously owned bench motors need not be replaced for initial testing. Exact delivered motor ratings remain to confirm. |
| Flight battery | 1 | Existing plan: BETAFPV BT2.0 1S 550 mAh LiHV, operated at the project's 4.20 V charge limit. A bare generic cell is not an assumed replacement. Confirm ownership and actual motor load before ordering another pack. |
| Battery protection arrangement | 1 | Existing candidate is the 1S 6MOS board in the BOM. Exact board, genuine continuous-current capability, peak response, cutoff and voltage drop still require review. A protection board is not a charger or a bench current limiter. Do not select an arbitrary low-current 1S board for four motors. |
| Compatible 1S charger | 1 bench unit | Existing plan: CX405 in 4.20 V LiPo mode, with appropriate charge current and connector adapter. Confirm actual charger and battery compatibility before purchase. Do not substitute a fixed 4.35 V charger for this project's 4.20 V operating plan. |
| BT2.0 mating connector and charger adapter | 1 of each as needed | Match actual pack and charger. Check polarity; adapters may already be included. Connector provides accessible power disconnect. |
| 1S-to-5 V boost module | 1 provisional | Existing MT3608 plan, if not already owned. Powers the verified DevKit 5 V input, not the motors. Actual board supply path and low-battery/Wi-Fi load performance must be tested. |

The selected battery family is documented by
[BETAFPV](https://betafpv.com/products/bt2-0-550mah-1s-battery-4pcs).
Do not infer independent test results from its advertised discharge rating.
The repository BOM contains historical prices and supplier links, not a new quote.

## Assembly materials and access to tools

- Flexible insulated wire: use existing 22 AWG stock for short power runs if
  suitable; thin flexible wire for signals. Final gauge depends on actual
  current, length, voltage drop and mass. Do not use Dupont leads or solderless
  breadboard rails for motor current.
- Heat-shrink in small sizes, electrical insulation, solder and suitable flux.
  Fine tweezers, cutters and a soldering stand/helping hands if not already owned.
- A firm nonconductive support for the sensor and motor test, insulated MOSFET
  support, and wire strain relief. A simple hands-free support can also complete
  the deferred stationary sensor edge tests. No new servo fixture is required.
- Final frame and motor mounts: one set, after actual board/motor/battery
  dimensions and mass are known. Confirm fastener sizes from the final design.
  Use available tape; do not buy a duplicate roll automatically.
- Borrow or obtain an adjustable bench supply with real current limiting for
  the first motor channel. An output range covering 0–5 V and up to about 5 A
  is a useful one-channel tool target; this is not approval to apply 5 V to the
  motor or a four-motor supply rating. Set voltage/current limits for the actual
  motor before testing.
- Use the existing multimeter. Check its fused current range and leads; borrow
  a suitable current-measurement instrument if necessary. Access to a contact
  temperature probe and oscilloscope helps thermal and switching validation;
  these need not be purchased for one project.
- Borrow a small scale (0.1 g resolution or better) and ruler/calipers for the
  airframe mass/fit budget. A secured load fixture is needed before propeller-
  loaded tests; its details depend on the actual assembly. Eye protection for
  soldering and motor work if not already available.

## Do not buy by default

No second controller or sensor is needed to continue with the working assembly.
No H-bridge, brushless ESC, separate radio transmitter/receiver, extra sensor
regulator, level shifter, LEDs, or servo fixture is in the minimum current plan.
Separate carrier/protoboard and SOT-23 adapter purchases remain excluded by the
existing construction decision. Mechanical/thermal support still needs resolving.

Immediate procurement priorities: four suitable flyback diodes, the ceramic
capacitors, two divider resistors, missing insulation/connector materials, and
access to controlled test power. Reconcile the conditional power/propulsion
items before ordering; quantities currently owned are not fully known.
