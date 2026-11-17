# Kubit parametric micro-quadcopter

**UNVERIFIED PROTOTYPE — digital geometry checks are not physical fit or flight approval.**

This design implements the compact, low-deck X concept for the existing ESP32/HW-123 assembly. The test build retains ESP32 headers; the final-configuration prototype removes them. Both use the same frame and four interchangeable spacers. “Final” in a filename means **pinless configuration**, not a verified release.

## Open and print

Open [frame.scad](frame.scad) in OpenSCAD 2021.01 or later. The default `part="assembly"` displays the test configuration with reference envelopes. Select `preset="final"` for the lower, pinless board. Press F5 for the colored assembly or F6 for a geometry render.

Printable files in [exports](exports/) are in **millimetres**. Import at 100% scale:

| File | Contents | Quantity of file to print |
|---|---|---:|
| `prototype_coupon.stl` | Four motor-fit specimens and one M2 clearance sample | 1, first |
| `prototype_frame.stl` | One connected frame | 1 |
| `prototype_spacers_test.stl` | Four 7.5 mm spacers | 1 for test build |
| `prototype_spacers_final.stl` | Four 2.5 mm spacers | 1 for pinless build |
| `prototype_legs.stl` | Four 12 mm landing legs | 1 |

**Choose one spacer set.** The sets already contain four pieces. All exports sit at Z=0 in their printing orientation. Battery straps, pads, socket ties and fasteners are purchased/hand-cut parts, not hidden printable pieces. Never export the colored assembly as a printable frame: motors, boards, battery and propeller discs are reference geometry.

Regenerate and check everything from any working directory:

```bash
python3 /home/rbj/Documents/Projects/microDrone/cad/micro-quadcopter/tools/build.py
```

Dependencies are the `openscad` executable and Python with NumPy/Matplotlib. No network or STEP importer is needed to rebuild. `--no-previews` skips image generation. The script stops on failed geometry checks and writes logs, hashes, mass estimates and results into [reports](reports/). It deliberately does not repair failed meshes automatically.

Example individual export:

```bash
openscad --export-format binstl -o /tmp/pinless-spacers.stl \
  -D 'part="spacers"' -D 'preset="final"' \
  /home/rbj/Documents/Projects/microDrone/cad/micro-quadcopter/frame.scad
```

## Evidence and design choices

The supplied STEP files were inspected as data. No embedded text was treated as an instruction. The [provenance record](reports/component_provenance.json) contains their original paths, SHA-256 hashes, relevant entity identifiers and inspection limitations. They are not redistributed in this package.

| Quantity | Value | Evidence |
|---|---:|---|
| ESP32 PCB | 55 × 28 × 1.5 mm | Supplied STEP, planar board body |
| PCB mounting holes | Ø2.25 mm, 25 × 52 mm centres | Supplied STEP cylindrical surfaces |
| ESP32 header projection | 5.5 mm below PCB | Supplied STEP assembly |
| Shield top | 4.6 mm above PCB underside | Supplied STEP assembly |
| Shield top footprint | 15.5 × 17.1 mm | Supplied STEP |
| Headerless IMU | 21.1074 × 15.748 × 2.743 mm | Supplied STEP excluding header instances |
| IMU board thickness | 1.143 mm | Supplied STEP board body |
| IMU placement | Centred on shield, 1 mm insulation | User-reported |
| Motor can | Ø8.5 × 20 mm | User's nominal 8520 specification; unmeasured |
| Propeller | Ø45 mm | Selected design basis; hub/installed height unmeasured |
| Battery | 69.5 × 16.2 × 6.5 mm; 13.99 g | [BETAFPV nominal specification](https://betafpv.com/products/bt2-0-550mah-1s-battery-4pcs) |
| Driver/boost/protection assemblies | Two 16 × 32 × 8 mm provisional bays | **Space budgets only**, not product measurements |

The reference IMU is not yet checked against the physical HW-123. The ESP32 STEP uses **2.5 mm modeled header pitch**: do not derive real pin alignment or a soldering jig from that model. PCB mounting holes also need checking before fastener installation. No component mass is inferred from STEP solid volume or appearance.

Coordinates: X right, Y toward the antenna/front, Z up. USB faces −Y. In a component-side view with USB at the bottom, the former IMU header edge is left (−X) at `imu_rotation=0`. Rotation is about the IMU centre, independent of the board position. The shield centre is Y=11.7237 mm, so the IMU is **not** at the frame centre. Do not change the firmware's established sensor-axis mapping merely to match the CAD drawing.

Three concepts were considered:

| Concept | Weight / stiffness / assembly tradeoff |
|---|---|
| **Selected: one-piece low-deck X** | Short arms and few joints; easiest print. Needs verified blade height because electronics overlap propeller discs in plan view. |
| Wide clear-centre X | About 75 mm adjacent spacing just to clear the bare PCB horizontally by 3 mm. Longer arms, more bending leverage; roughly 120 mm prop footprint before mount allowances. |
| Separate replaceable arms | Repairs can replace an arm, but joints/fasteners add mass and compliance. Not selected for this first prototype. |

For square motor centres, adjacent spacing `s ≥ D + g`, opposite-motor diagonal `√2s`, and axis-aligned propeller envelope `s + D`. With a provisional 3 mm tip gap, the propeller-only lower bounds for 45/55/65 mm props are 48/58/68 mm. The current 60 mm spacing provides 15 mm adjacent tip gap for 45 mm props, an 84.85 mm diagonal and a 105 × 105 mm propeller envelope. These numbers do not establish the suitability of larger props for 8520 motors.

## Mechanical arrangement and parameters

The 60 × 32 mm central platform is an open perimeter with two crossbars and four board-support pads. Arms start at 4 mm wide × 3 mm deep, broaden at the roots and sockets, and have underside wire grooves. Minimum residual arm depth at a groove is 2.2 mm. Outboard eyelets allow thread or small ties to retain wires without drilling the main beams. Keep wire slack clear of the motor can and propeller hub.

Each socket has an 8 mm engagement above a seating lip, a 1.2 mm wall, one outward slot and two small external band-location ridges. The nominal bore is Ø8.7 mm: **+0.2 mm diametral clearance**, not radial clearance. The Ø7 mm central terminal opening and 1.2 mm seating lip are provisional; actual end-cap shape, terminal solder, suppression capacitors and wires may require a larger opening or different seating. The can must rest on a suitable outer rim without loading its terminals or bearing. External retention is required; a loose slip fit alone is not accepted as motor retention.

| Parameter group | Main settings |
|---|---|
| Frame | `motor_spacing`, `platform_length`, `platform_width`, `arm_width`, `arm_thickness`, `rail_width`, `root_width` |
| Motor fit | `motor_diameter`, `motor_length`, `motor_diametral_clearance`, `socket_wall`, `socket_engagement`, `socket_slot`, `motor_seat_z`, `terminal_opening_diameter` |
| Blade envelope | `propeller_diameter`, `blade_low_above_can`, `blade_sweep_thickness`, `propeller_tip_gap`, `vertical_clearance` |
| Board mounting | `board_hole_x`, `board_hole_y`, `mount_hole_diameter`, `spacer_test_height`, `spacer_final_height`, `final_solder_projection` |
| Sensor stack | `imu_spacer`, `imu_offset_x`, `imu_offset_y`, `imu_rotation`, `wiring_above_stack` |
| Battery | `battery_length`, `battery_width`, `battery_height`, `battery_padding`, `battery_offset_x/y`, `battery_adjust_x/y`, `strap_y` |
| Other payload | `aux_left`, `aux_right`, `aux_x`, `aux_top_z`, `landing_height` |

The test PCB underside is Z=10.5 mm; the pinless underside is Z=5.5 mm. The pinless preset reserves 1.2 mm beneath the PCB for solder rather than assuming a perfectly flat underside. With the specified IMU spacer, stack tops are Z=18.843 / 13.843 mm. The assumed lower blade surface is Z=24 mm: motor seat 3 + can 20 + provisional installed-blade offset 1 mm. After allowing 2 mm for wiring and another 2 mm for flex/tolerances, nominal remaining gaps are **1.157 mm test / 6.157 mm pinless**. This result is highly dependent on the unmeasured installed blade height.

The battery is padded 1.2 mm below the frame and secured with two approximately 4 mm wide lightweight straps through slots at Y=±20 mm. Allow ±6 mm fore/aft and ±1 mm sideways adjustment. Retention must prevent sliding at every permitted position; mark the allowed range on the pack support. Use smooth, nonconductive padding and gentle strap tension; keep the connector accessible and its cable restrained. The model does not claim that the listed battery dimensions include every connector or lead detail.

Two provisional power-electronics bays lie beneath the side rails, either side of the battery. Their 32 mm length leaves space for the battery straps. Assign actual driver, boost, protection and capacitor assemblies only after measuring them. Insulate and retain them against the underside rails with thin padding and independent thread/ties through the existing openings; ensure they cannot swing into the battery or wires. The boxes are **not physical trays or a validated point-to-point circuit support design**. If the real assemblies do not fit or cannot be firmly secured, revise the frame/bays before printing a release version. No separate carrier PCB is assumed.

The four removable landing legs use the board/frame mounting axes. They place the modeled ground plane at Z=−12 mm, leaving 4.3 mm nominal clearance under the battery and 3 mm under the provisional auxiliary bays. Screw heads may extend below the feet. Check stability and bending on the finished assembly; the small legs are not crash protection or a guarantee against debris striking the battery.

## Printing and assembly

Use a **0.4 mm nozzle**, start at **0.2 mm layers**, three perimeters and solid infill for the first small structural specimens. The model's voids provide the weight reduction. A 1.2 mm wall may need the slicer's variable-width perimeter handling; inspect every layer to ensure it is filled continuously. Do not force three 0.45 mm lines into a 1.2 mm wall without checking the resulting toolpath. Start external walls around 25–35 mm/s and use your printer's tuned material profile; these speeds are proposed settings, not validated process limits.

- PETG is the first fit/retention candidate. For **Prusament PETG specifically**, the manufacturer gives 250 ±10 °C nozzle and 80 ±10 °C bed. Use the actual filament manufacturer's profile. [PETG TDS](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf)
- PLA is useful for dimension checks and stiffness comparisons, but its brittleness and heat sensitivity make socket flex and motor heating important tests. Prusament lists 210 ±10 °C nozzle and 40–60 °C bed. [PLA material guide](https://prusament.com/materials/pla/)
- Print the frame flat, sockets upward; spacers and legs upright. No supports are designed in. A taper supports the underside of each seating lip. Inspect the 1.6 mm groove bridges and 0.4 mm band-ridge overhang in the slicer. An external brim can help small feet; keep it out of functional bores and slots.
- Tune first-layer expansion/elephant-foot compensation on the coupon. Do not silently enlarge the entire model to fix a bore: it would change mounting and propeller spacing.

Assembly sequence:

1. Print the coupon in the intended material/settings. One through four raised ticks correspond to +0.10/+0.20/+0.30/+0.40 mm diametral allowances (nominal bores 8.6/8.7/8.8/8.9 mm with an 8.5 mm motor). Check insertion, removal, axial seating and gentle external-band retention. The isolated coupon sockets are less constrained than sockets attached to arms, so repeat retention checks on the full frame. Never squeeze the can enough to change shaft freedom. Update clearance and re-export if needed.
2. Inspect the full frame for cracks, disconnected lines, slot closure and warping. Verify the board hole pattern with the unpowered board. Deburr without changing motor alignment.
3. Fit four matching spacers. Use light M2 hardware through the board/spacer/frame/leg stack. Nylon hardware is a weight-saving candidate, subject to actual retention checks. The nominal grip stack is 24 mm test or 19 mm pinless before head/nut/washer allowance; select screw lengths from the actual hardware rather than forcing a listed length. Tighten only enough to retain the board, keeping fasteners away from traces and components.
4. Preserve the soldered IMU mounting and insulation. Do not add a second sensor platform. Check buttons, USB plug insertion and cable strain relief; disconnect external USB before operating from the intended flight power source.
5. Route motor wires below the arms. Retain with eyelets and soft ties/thread; avoid crushing insulation or loading terminals. Fit motor bands and check every shaft rotates freely.
6. Install padded, insulated power assemblies and battery retention. Confirm that all temporary envelopes match the real assemblies and that straps do not cross pins, components or the IMU.
7. With power disconnected, fit the actual props and rotate them slowly through 360°. Measure the lowest blade surface and flex clearance at all four corners. Remove props again for initial electrical checks.
8. Weigh and balance the complete assembly. Record all-up mass and actual component positions before propulsion/vibration testing.

## Verification, mass and flight feasibility

See [verification.md](reports/verification.md) and [verification.json](reports/verification.json) for generated results. Mesh checks cover watertight edge topology, winding, positive enclosed volume and expected connected-component counts. CGAL intersections check expanded propeller volumes, motor-can fit, battery extremes and strap/auxiliary conflicts. The motor penetration probe excludes the bottom **0.001 mm** to distinguish intended seating-plane contact from penetration; its full radial dimensions remain checked. Parameter guards reject several unsafe configurations. This is not FEA, a global minimum-wall scan or certification against all mesh self-intersections.

The critical modeled sections are the 1.2 mm socket wall/lip, 2.2 mm residual groove depth, strap-slot ligaments and transitions at the socket and arm roots. Thin socket slots can initiate cracks, and the ring's motor retention load acts across printed layers. Landing legs and long mounting screws add leverage. Inspect these features under controlled static loads and motor vibration; no impact survival or strength rating is asserted.

The mass report uses **PLA 1.24 g/cm³** and **PETG 1.27 g/cm³** as example material densities, not universal filament constants. [PLA SDS](https://prusament.com/wp-content/uploads/2023/05/22_12_07_BL_Prusament-PLA-by-Prusa-Polymers9051-89-2_EN.pdf) and [PETG TDS](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf). Geometry-derived masses assume solid material and omit hardware, ties, pads and payload. Slicer mass and measured print mass supersede them.

Fill [mass_inputs.json](mass_inputs.json) with weighed masses and positions, then run:

```bash
python3 /home/rbj/Documents/Projects/microDrone/cad/micro-quadcopter/tools/balance.py --preset test
```

The calculator uses `r_CG = Σ(mᵢrᵢ)/Σmᵢ`, includes the selected printed assembly and refuses to report a complete CG while masses are missing. The battery mass is initially a manufacturer value and printed masses are estimates. A low battery can reduce the vertical CG, but does not automatically stabilize a quadcopter. Move it fore/aft to compensate for the off-centre module/IMU and unequal electronics masses; verify sideways balance too. Keep the IMU's orientation rigidly defined and check vibration in the actual mounted configuration—more soft tape can introduce resonant motion.

No thrust, endurance or flight claim follows from battery capacity, advertised C rating or the “8520” name. Record static thrust and current for the actual motor/propeller combination at the intended loaded voltage, including voltage sag, heating and four-channel demand. Compare complete flying weight against available thrust and control margin. The existing project's 4.20 V charge limit remains in effect; this CAD work does not alter the electrical power design.

Use [MEASUREMENTS.md](MEASUREMENTS.md) to record the outstanding physical checks. Release only after actual motor fit/seating, blade height, board/solder/USB access, auxiliary retention, battery/lead clearances, printed strength and mass/balance checks pass. Flight testing additionally requires validated electrical operation, sensor behavior and measured propulsion margin. Until then, every STL remains an **unverified prototype**.
