# Physical verification record — not yet completed

Record measured values here before promoting any prototype to a final print release. Model/manufacturer values below are references, not completed checks. Enter masses in [mass_inputs.json](mass_inputs.json), separately for the header-equipped and pinless assemblies.

| Item | Current reference / allowance | Measured value / result |
|---|---|---|
| Motor diameters, all four | 8.5 mm nominal | Pending |
| Motor can lengths | 20 mm nominal | Pending |
| Can bottom → lowest installed blade surface | 21 mm assumed | Pending |
| Terminal/end-cap/solder envelope | Ø7 mm opening; 3 mm seat height | Pending |
| Shaft freedom before/after socket retention | Must remain unchanged | Pending |
| Chosen coupon | 1/2/3/4 ticks = 8.6/8.7/8.8/8.9 mm nominal bore | Pending |
| Socket engagement / axial retention | 8 mm engagement plus external band | Pending |
| ESP32 PCB and mounting holes | 55 × 28 mm; Ø2.25 mm; 25 × 52 mm centres | Pending |
| Test header projection below board | 5.5 mm model | Pending |
| Pinless solder projection below board | 1.2 mm allowance | Pending |
| IMU dimensions and placement | 21.11 × 15.75 × 2.74 mm; centred on shield | Pending |
| Actual insulation thickness / stack height | 1 mm insulation; stack +8.343 mm above ESP32 underside | Pending |
| USB plug, buttons and wire access | Accessible without disturbing IMU | Pending |
| Motor-driver assembly dimensions/support | Must fit assigned bay and be firmly insulated/retained | Pending |
| Boost, protection, capacitor and connectors | Two shared 16 × 32 × 8 mm provisional bays | Pending |
| Battery including connector/lead route | Manufacturer body 69.5 × 16.2 × 6.5 mm | Pending |
| Strap width/thickness and battery retention | 4 × 0.8 mm allowance; X ±1 / Y ±6 mm adjustment | Pending |
| Ground clearance and landing-leg stability | 4.3 mm under battery / 3 mm under bays nominal | Pending |
| Printer / material / nozzle / layer height | 0.4 mm nozzle and 0.2 mm layers proposed | Pending |
| Printed frame, spacers and legs mass | See generated volume estimate; weigh real parts | Pending |
| Arm/root/socket quality and stiffness | Inspect after printing and controlled load/vibration checks | Pending |
| Lowest blade clearance with all wiring secured | 2 mm wiring + 2 mm flex/tolerance allowances in CAD | Pending |
| Complete flying mass / balance | No complete estimate until all masses are known | Pending |
| Actual motor/propeller thrust, current, voltage and heating | No measured propulsion data provided | Pending |

For the motor height parameter: `blade_low_above_can = measured(can bottom → lowest blade) − measured(can length)`. Do not use shaft-tip height as the lowest blade height. Include actual propeller hub seating and any measured blade deflection when reviewing the clearance reserve.

Record the final print profile, selected bore allowance, actual hardware lengths and measured component layout alongside the regenerated files. Physical geometry acceptance and flight-readiness acceptance are separate; the latter also depends on the electrical and firmware validation tracked elsewhere in this project.
