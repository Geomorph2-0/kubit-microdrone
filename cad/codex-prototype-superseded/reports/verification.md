# Prototype verification report

**Status: UNVERIFIED PROTOTYPE — physical fit and flight not validated.**

STL edge topology, winding, connected-component counts and positive volumes passed. These checks do not certify stiffness, fatigue, print quality or all self-intersections.

| Printed set | Volume (cm³) | Solid PLA (g) | Solid PETG (g) | Components |
|---|---:|---:|---:|---:|
| prototype_frame | 5.030 | 6.237 | 6.388 | 1 |
| prototype_spacers_test | 0.418 | 0.518 | 0.530 | 4 |
| prototype_spacers_final | 0.139 | 0.173 | 0.177 | 4 |
| prototype_legs | 0.981 | 1.217 | 1.246 | 4 |
| prototype_coupon | 2.296 | 2.847 | 2.916 | 1 |

Coupon is excluded from flying mass. Spacer/leg exports already contain four pieces each.

| Build | Printed set PLA / PETG (g) | Stack-to-blade gap (mm) | After wiring + flex allowances (mm) |
|---|---:|---:|---:|
| test | 7.972 / 8.164 | 5.157 | 1.157 |
| final | 7.626 / 7.811 | 10.157 | 6.157 |

Masses assume the modeled material is solid. Fasteners, straps, tape, pads, electronics, solder, motors and battery are excluded. Use the slicer and a scale for the actual total.

## Geometry checks

- Both presets: blade envelopes expanded by 2 mm do not intersect frame/electronics envelopes.
- Both presets: battery does not intersect frame, legs, motors or auxiliary bays at centre and all four adjustment extremes.
- Motor can solids do not penetrate the frame; seating contact is intentional. Terminal/solder details are not modeled.
- Invalid prop spacing, blade height, board height, wall thickness and battery settings are rejected.
- 55/65 mm variants pass parameter guards at 60/68 mm spacing respectively; their meshes/physical propulsion are not validated.

## Remaining physical checks

Motor socket coupon and seating lip; real blade height/deflection; PCB hole locations and hardware; solder/wire/USB clearance; auxiliary support and insulation; battery connector/lead route; landing-leg bending; material fatigue, vibration and thrust/current under the intended load.

Density sources: [PLA SDS](https://prusament.com/wp-content/uploads/2023/05/22_12_07_BL_Prusament-PLA-by-Prusa-Polymers9051-89-2_EN.pdf), [PETG TDS](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf).
