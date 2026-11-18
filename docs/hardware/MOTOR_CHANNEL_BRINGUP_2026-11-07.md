# One motor-channel preparation — 7 November 2026

> **Note, 18 Nov 2026 (added; the text below is unchanged):** This is the 7 Nov preparation record. Since then motor GPIOs were assigned (M1 13, M2 32, M3 19, M4 4; see [motor bench profile](../../esp-drone/docs/kubit-motor-bench.md)), flyback diodes were fitted, and four channels have run props-off (user-reported, E37–E43). Statements below that no GPIO is assigned, no diode exists or no motor test is ready are historical. Current status: [master tracker](../../docs/planning/PROJECT_TRACKER.md).

Status: partial inventory received; flyback diode unavailable. No motor assembly
or powered test verified.
Sensor startup and manual tilt checks are complete within E30/E31 limits.
This record begins T12–T15 preparation, not T20 electrical acceptance.

## Actual parts to identify

| Item | Planned reference | Actual part and availability |
| --- | --- | --- |
| Motor | Two-wire brushed 8520, propeller removed | User confirms two wires; 8520 dimensions/rating and propeller removal not yet confirmed |
| Switch | AO3400 / A09T, N-channel SOT-23 | User corrected identification to AO3400 / A09T; actual pin orientation to check against datasheet during assembly |
| Flyback diode | SS34 candidate; actual manufacturer required | User reports unavailable |
| Gate series resistor | 150 Ω starting value | User confirms available |
| Gate-to-source pull-down | 10 kΩ | User confirms available |
| Motor suppression capacitor | 100 nF ceramic starting value | Awaiting value and voltage rating |
| Supply bulk capacitor | 330 µF starting value | User confirms 330 µF, 10 V; polarity and condition not inspected |
| Test supply | Suitable voltage/current range for actual motor | User confirms bare, unprotected single Li-ion cell; measured 3.92 V. Capacity/current rating unknown |
| Measurements | Multimeter; other instruments if available | Multimeter used in earlier IMU checks; current capability unconfirmed |
| Mechanical support | Supported, insulated switch and motor mounting | Unresolved; no carrier/adapter purchase assumed |

Values above carry forward the component review. They are not measured results
or approval of the unknown delivered parts. The first motor may be an existing
owned unit; do not assume the planned new set has arrived.

## Firmware and pin audit

Current sdkconfig.hw123-candidate has MOTOR01–04_PIN all set to zero as inactive
portable-profile placeholders. These are not approved gate connections. The
sensor-only image skips motor/controller initialization. No firmware change or
flash was made for this preparation.

Keep SDA21, SCL22 and INT23 reserved for the HW-123. No motor GPIO is assigned
yet. GPIO0 is a boot strapping pin, so the inactive placeholder must not become
a motor gate assignment. Choose the bench GPIO after actual wiring is reviewed.
GPIO34–39 are inputs only. Avoid flash, serial and boot-strapping conflicts.
Reference: [Espressif ESP32 GPIO documentation](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/gpio.html).

The motor driver source maps four LEDC channels through configured motor pins.
Reusing full flight startup would add unnecessary behavior to the first channel
check. Prepare a separate bounded motor test after pin, supply and parts are
known. It must start off and return off on stop/timeout. Observe the physical
off state before any commanded motor pulse; software intent alone is not T21.

## Circuit review sequence

1. Identify the actual motor, MOSFET and diode, including pin orientation.
2. Select the supply arrangement and the common return path.
3. Draw the one-channel wiring against the actual parts and selected GPIO.
4. Resolve switch support, insulation and wire strain relief.
5. Assemble with all power disconnected and the propeller removed.
6. Inspect connections and unpowered electrical checks before power is applied.
7. Verify off states, then perform bounded pulses with current and temperature
   limits based on the actual parts, supply and mounting.

The planned topology is the existing low-side N-channel circuit in
[component review](COMPONENT_REVIEW.md). Motor power does not pass through an
ESP32 GPIO or its 3V3 regulator. Do not connect USB and an external DevKit supply
until the actual board's power sharing has been established. The exact first
bench supply arrangement remains pending.

The [AOS AO3400 datasheet](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400.pdf)
specifies on-resistance at 2.5 V gate drive, but its thermal figures depend on
specified PCB mounting. Those figures do not establish a safe current for an
unsupported device soldered to wires. Confirm the delivered variant before
using a package pinout or current limit. No motor vibration or flight acceptance
follows from the completed sensor-only tests.

## User update: missing diode and available battery

Joseph reports no flyback diode and a 3.7 V Li-ion battery for testing.
The nominal battery label is not a measured terminal voltage or confirmation
of protection. Remaining motor, switch, resistor and capacitor identities are
still unconfirmed. Requested cell count, protection and measured voltage.
Keep the battery disconnected while identifying parts and preparing wiring.

The selected low-side motor circuit requires its external recirculation diode
before powered motor testing. The MOSFET body diode and brush-noise capacitor
do not replace that path. Do not replace the missing part with an unidentified
diode. Next work can include part identification and unpowered circuit review;
no motor-power test is ready yet.

## Further actual-parts confirmation

Joseph confirms a two-wire motor, A09R marking on the switch, 150 Ω and 10 kΩ
resistors, and 330 µF 10 V capacitors. The battery is one bare Li-ion cell with
no protection and a user-measured terminal voltage of 3.92 V. No new electrical
measurement has been made by the agent. The small ceramic capacitor remains
unconfirmed. Two wires alone do not establish the motor's size or rating.

The A09R text alone has not established an AO3400 identity. Consult the exact
supplier description and a clear package photograph before assigning gate,
source or drain. Official marking references reviewed on 7 November:
[AO3400](https://www.aosmd.com/res/markings/AO3400.pdf) and
[AO3400A](https://www.aosmd.com/res/markings/AO3400A.pdf).
No claim that the reported part is defective or counterfeit follows from this
identification gap. Do not silently change the reported R to a T.

The bare cell has no reported current limiting or cutoff. For the first powered
channel test, establish a suitable protected supply arrangement or a current-
limited bench supply, with an accessible disconnect and part-based limits.
This step and the missing diode remain open; keep the cell disconnected.
Do not power the motor from ESP32 3V3 or connect the cell directly to 3V3.
Next action: inspect the MOSFET photograph and supplier identification, then
finish the unpowered schematic. Firmware and motor GPIO remain unchanged.

## Corrected switch identification and unpowered connection plan

Joseph corrected the switch identification to AO3400 / A09T. Treat the earlier
A09R entry as a corrected reading, not a second device. This is user-reported
identity, not an independent authenticity test. A further photograph is not
required merely to repeat this confirmation. Verify package orientation against
the AO3400 datasheet when wiring; do not infer pins from arbitrary rotation.

The following is the one-channel net plan. GPIO, physical mounting and test
supply remain unassigned. No powered assembly acceptance is implied.

| Connection | Endpoint |
| --- | --- |
| Selected motor-control GPIO | 150 Ω resistor, then MOSFET gate |
| MOSFET gate | 10 kΩ resistor to MOSFET source |
| MOSFET source | Motor supply return |
| ESP32 GND | Same return, separate from the motor's high-current return wire |
| MOSFET drain | Motor negative lead |
| Motor positive lead | Motor supply positive, through accessible disconnect |
| Required flyback diode anode | Motor negative / MOSFET drain |
| Required flyback diode cathode | Motor positive / motor supply positive |
| 330 µF capacitor positive | Motor supply positive |
| 330 µF capacitor negative | Motor supply return |

Keep the motor supply disconnected. The missing external flyback diode is
still required; the bulk capacitor does not replace it. Supply arrangement
must account for the bare unprotected cell. No direct connection from the cell
to ESP32 3V3 is part of this plan. Motor rating, ceramic suppression capacitor,
mechanical support and physical package orientation still need confirmation.
