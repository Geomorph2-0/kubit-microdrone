# Kubit frame — parametric micro-quadcopter frame (OpenSCAD)

> **Status: PRELIMINARY, NOT RELEASED — 13 Nov 2026 (Africa/Lagos).**
> This is a clean-start design. No geometry, numbers or code were reused from the
> superseded Codex prototype (`../codex-prototype-superseded/`, E34).
> Most component dimensions are **provisional** (typical values, not caliper
> readings). All checks are **digital only**: nothing has been printed, fitted,
> weighed, balanced or flown. Evidence: E35.

![Assembly with ghost components](previews/assembly_iso.png)

## Contents

| File | Purpose |
|---|---|
| `params.scad` | **All dimensions**, each tagged VERIFIED / NOMINAL / PROVISIONAL / DESIGN |
| `frame.scad` | Unibody X frame, built from modules; `part="frame"`, `"assembly"` or `"echo"` |
| `motor_fit_coupon.scad` | Seven test sockets, bores `motor_d −0.2 … +0.4 mm` — **print first** |
| `foot.scad` | Sacrificial landing foot (print 4 + spares) |
| `components.json` | Component masses used for the AUW/CG estimate (all provisional) |
| `tools/build.py` | Exports STLs and PNG previews, then runs the checks |
| `tools/check.py` | Mesh, clearance, battery/feet, driver, USB, wall, mass and CG checks |
| `exports/` | `frame.stl`, `motor_fit_coupon.stl`, `foot.stl` (preliminary) |
| `previews/` | Assembly iso/top/side/front, frame iso/top, coupon |
| `reports/checks.md` | Latest check report with mass and CG tables |
| `reference/` | ESP32 and MPU-6050 assembly ghosts converted from third-party STEP models (see below) |
| `tools/step_to_ref.py` | Converts those STEP models into `reference/*.stl` (needs `cadquery-ocp`) |

## Build

Needs `openscad` (tested with 2021.01) and Python 3 with NumPy.

```bash
cd cad/kubit-frame && python3 tools/build.py
```

It exits non-zero if any check FAILs. To try a variant without editing the
file, pass numeric overrides, for example
`python3 tools/build.py -D tip_gap=6`. Overrides must be **plain numbers or
strings**: OpenSCAD 2021 evaluates `-D` expressions before the file's own
variables exist. A variant build overwrites `exports/`, so rebuild with no
overrides before printing.

## Design summary

### Hardware and what is known

| Item | Value in model | Status |
|---|---|---|
| 8520 motor | Ø8.5 × 20 mm | NOMINAL (designation). Batches vary about ±0.1 mm. |
| Motor rating | 3.7 V, 0.8 A, 55 000 rpm | Seller listing; no load conditions |
| Propeller | 45 mm, 2-blade; plane 4 mm above the can top | Diameter from the seller listing; hub height PROVISIONAL |
| ESP32 DevKit, 38-pin (user confirmed 13 Nov) | 55 × 28 × 1.6 mm, parts 3.5 mm, header pins down 8.5 mm, rows 25.4 mm apart | PROVISIONAL "typical"; there is no universal 38-pin size |
| MPU module (HW-123 now, GY-521 planned) | 21 × 16 mm, 11 mm above the ESP32 PCB | PROVISIONAL; real stack height unknown |
| BETAFPV BT2.0 1S 550 mAh | 60 × 19 × 11 mm | PROVISIONAL; not measured |
| AO3400 on SOT-23-to-DIP adapter (user reports ordered 13 Nov) | 10 × 7.6 × 3 mm | PROVISIONAL |
| Printer | Generic 0.4 mm FDM | Unknown model |

### Concept chosen: A — unibody X

**Concepts compared:**

- **A — unibody X.** Lightest, stiffest and fastest to reprint.
- **B — X plate with a clip-on cradle.** Adds a joint and about 0.5–1 g.
- **C — stretched X.** No board/prop overlap, but longer arms and more mass.

A was chosen. C stays available as a parameter preset:
`motor_ay = board_w/2 + prop_d/2 + 3`, which is `39.5` with the current
values. Enter it as a number.

### Layout (default values)

- **Frame:** symmetric X, 55 mm between adjacent motors, **77.8 mm diagonal
  wheelbase**, 66 × 66 × 13.7 mm.
- **Propeller tip gap: 10 mm.** The 45 mm props alone would allow 6 mm (72.1 mm
  wheelbase). The gap is widened because, with the provisional header stack,
  the MPU sits at prop height. At 10 mm its corner stays 3.4 mm outside the tip
  circle; at 6 mm it would be only 0.5 mm outside. Once the real stack height
  is measured, the gap can shrink again (the check will say whether that is
  allowed).
- **Board overlap is accepted on purpose.** The ESP32 overlaps each prop disc by
  about 9 mm in plan view. This is the usual micro-quad compromise. It is
  allowed only because the board top (z = 17.2) is checked to be at least 3 mm
  below the prop plane (z = 24.0). Expect some loss of downwash over the board
  ends. If measured thrust is marginal, the stretched-X preset removes the
  overlap.
- **Board mounting:**
  - The board floats on 1 mm foam tape over two transverse **pedestals**. The
    pedestals sit between the pin rows, and each has a 45° flange that prints
    without support.
  - The header rows straddle the pedestals and stop the board moving sideways.
  - A small end-stop tab holds the front end. The USB end, at the rear (−X), is
    left fully open; the check keeps a 12 mm plug envelope clear.
  - The board is never clamped.
- **MPU:** it sits above the ESP32 near the geometric centre. The MPU and ESP32
  are isolated together by the same foam. Align its axes with the frame X/Y;
  the firmware axis mapping is still tracker task T30.
- **Battery:** under the plate, held by **one bought 10 mm strap** (hook-and-loop
  or rubber) plus an anti-slip or hook-and-loop pad on the plate underside. The
  BT2.0 lead points toward the rear.
  - The strap passes through a slot in a small **ear** on each side of the
    plate. The ears sit between the arm roots and outside the board footprint.
    The strap therefore never crosses the plate top, which is under the board,
    the header-pin tips and the driver bay.
  - The slots are cut after the arms are added. A mesh probe in `check.py`
    fails the build if anything refills them or the foot holes.
  - The planned printed strap accessory was dropped in favour of a bought
    strap.
  - Trim `batt_slide` (±8 mm) after weighing.
- **Feet:** four separate press-fit pegs, glued if loose. They are sacrificial
  in crashes and replaceable. Their length is derived from the battery so the
  battery stays at least 2.5 mm off the ground. The motors stay high, so the
  prop plane is not lowered.
- **Motor sockets:**
  - A 7 mm grip with a 1.3 mm wall.
  - A 0.6 mm bottom stop lip, so a motor can be pushed out from below with a
    tool.
  - A 2.6 × 2.2 mm lead notch, angled 35° off the arm so the leads lie beside
    the rib.
  - An optional relief slit (`socket_slit`), off by default.
- **Arms:**
  - A 1.6 mm strip that tapers from 10 mm at the root to 4 mm at the socket.
  - A 1.2 × 3 mm vertical rib from just outside the board footprint into the
    socket wall. The rib acts as a gusset at the socket.
- **Motor drivers (`driver_layout`):**
  - **`"central_bay"` (default).** Four seats in a 2 × 2 grid on the plate,
    under the board and between the header rows. This keeps the CG symmetric,
    shields the drivers, and needs no extra frame. Each seat has a locating rim,
    a weight-saving window with a 1.5 mm ledge, and one tie slot pair per row.
    Motor leads pass under the header-pin tips, which leave a 2 mm gap above
    the plate. Gate wires come straight down from the ESP32.
  - **`"arm_roots"`.** One seat on each arm root, with the feet moved outboard.
    With the provisional pins-down headers, **this layout fails its check**:
    each pad reaches under the pin rows. It is usable only with trimmed headers,
    a pinless board, or smaller adapters. The check will report this.
  - **`"none"`.** No driver seats.

### Variants checked (13 Nov)

| Override | Result |
|---|---|
| none (default) | All checks PASS |
| `header_below_pcb=0` (pinless board) | All PASS. The board drops to z = 4.6 above the driver bay and the frame height becomes 8.2 mm. |
| `motor_ay=39.5` (stretched X) | All PASS. No board/prop overlap; envelope 66 × 90 mm, about 0.2 g heavier. |
| `tip_gap=6` | **FAIL**: the provisional MPU is only 0.5 mm outside the blade-tip circle at prop height. |
| `driver_layout="arm_roots"` | **FAIL** with pins-down headers: the pads reach under the pin rows. |

### Phase 1 analysis (summary)

**Propeller spacing, symmetric X.** Spacing s = D + gap, wheelbase = √2·s.

| Props | Gap 6 mm | Gap 8 mm | Gap 10 mm |
|---|---|---|---|
| 45 mm | 72.1 mm | 75.0 mm | 77.8 mm |
| 55 mm | 86.3 mm | 89.1 mm | 91.9 mm |
| 65 mm | 100.4 mm | 103.2 mm | 106.1 mm |

Zero plan overlap with a 55 × 28 mm board needs about a 112 mm symmetric
wheelbase, or the stretched X.

**Likely weak points:**

- Arm roots: peak crash bending. They are wide (10 mm) and fully filled.
- The arm-to-socket transition, which the rib gussets.
- The socket ring in hoop stress across layer lines. The wall is kept at
  ≥ 1.2 mm and the slit is off.
- The lead notch, which locally weakens the socket bottom.
- The plate around the strap slots.
- The feet, which are designed to be the part that breaks.

**The vertical ESP32 + MPU stack:**

- The IMU stays close to the CG.
- The stack raises the CG to about z ≈ 6 mm in the estimate.
- It puts the MPU at prop height, which drove the 10 mm tip gap.
- Rigid header stacks pass vibration straight to the sensor, so the whole
  stack is foam-mounted.

**CG.** The battery (lowest) and the ESP32 sit on the centreline with their long
axes along X. With the provisional masses, the plan CG is within 0.1 mm of the
motor centre. The USB connector and the true board mass distribution are not
modelled.

**Thrust.** With the provisional masses, AUW is about **53 g**. A 2:1 thrust
ratio needs about **26 g static thrust per motor** at loaded battery voltage.
That figure is a **requirement, not a prediction**: the 8520 + 45 mm thrust is
unmeasured. Measure it before any flight claim.

### Mass (from `reports/checks.md`; model estimate, not weighed)

| Part | PLA | PETG | ABS/ASA | PA |
|---|---|---|---|---|
| Frame | ≈6.5 g | ≈6.7 g | ≈5.5 g | ≈6.0 g |
| Foot (each) | 0.30 g | 0.31 g | 0.26 g | 0.28 g |

Thin sections print essentially solid, so the estimate is close to the solid
volume. The slicer's estimate supersedes these, and weighing the print
supersedes both. Values change with every parameter edit; the report is
current, this table is not.

## Printing recommendations

| Setting | Recommendation |
|---|---|
| Material | **PETG** for the flight frame: tougher in crashes than PLA. PLA is fine for the coupon and fit trials. TPU only for experimental feet. |
| Nozzle / layer | 0.4 mm / 0.16–0.20 mm |
| Walls | 3 perimeters (the 1.2–1.3 mm walls then print solid) |
| Top/bottom | 4–5 layers |
| Infill | 20–25 % gyroid; the thin plate and arms print solid anyway |
| Orientation | Frame plate-down as exported. Coupon flat. Feet standing on their pad. |
| Supports | **None.** Sockets are vertical tubes, pedestal flanges are 45°, and the lip is printed on the bed. |
| Adhesion | Brim 3–4 mm around the sockets (small contact patches). PETG needs a release agent on PEI. |
| Hole compensation | Do **not** use slicer XY compensation until the coupon has been read; then pick one or the other. |

Print order:

1. The motor-fit coupon.
2. One foot.
3. The frame.

## Motor-fit coupon

Print it in the frame material, with the frame settings. The raised number is
the bore offset in tenths of a millimetre: "+1" means `motor_d + 0.1`.

The right socket is the tightest one the motor slides into with firm finger
pressure, where it does not fall out when shaken, and where the can is not
visibly squeezed. A brushed motor's can should not be forced: it can distort
the magnet gap.

Set `motor_fit_clearance` to that offset, rebuild, and record the result.

## Assembly order

1. Solder each AO3400 to its adapter and wire it, then test the channel on the
   bench (tracker T20–T24).
2. Seat the adapters in the central bay with foam tape. Tie each row through
   its slot pair.
3. Push in the motors with their leads in the notch. Check the CW/CCW positions
   against the firmware motor map before fitting props.
4. Route the leads along the arms beside the rib and under the header-pin tips
   into the bay.
5. Put foam tape on both pedestal flanges and press the board stack down
   between the header rows, USB toward the rear.
6. Fit the feet. Strap the battery underneath with its lead toward the rear.
7. Weigh everything, enter the masses in `components.json`, rebuild, and trim
   `batt_slide` or `board_x_offset` until the CG check passes with real data.
8. Propellers go on only after the tracker's propulsion and fault-stop gates
   pass.

## Measurements needed before release

Use calipers to 0.05 mm and a 0.1 g scale. Photos help with the stack.

- **ESP32 board:**
  - pin count, plus photos of the top and underside;
  - PCB length, width and thickness;
  - mounting holes (position and diameter);
  - header direction, length below the PCB, and row spacing;
  - tallest top-side and bottom-side parts;
  - USB type and overhang;
  - which end the antenna is on;
  - mass.
- **MPU:**
  - board size and holes;
  - how it is attached to the ESP32, and its gap above the ESP32 PCB (photo);
  - mass.
- **Motor:**
  - diameter at the top, middle and bottom;
  - can length;
  - shaft protrusion plus prop-hub height (this sets the prop plane);
  - lead exit and lead length;
  - mass.
- **Propeller:** tip-to-tip diameter, hub diameter and mass.
- **Battery:**
  - length, width and thickness;
  - BT2.0 connector size and position;
  - lead length;
  - mass.
- **Driver adapter:**
  - length, width and height with the AO3400 soldered;
  - whether pins or wires are used;
  - mass.
- **Printer:** model and nozzle, and the coupon result.

After each measurement, change the matching `params.scad` value and its tag to
VERIFIED, rebuild, and fix any FAIL. When every PROVISIONAL tag that affects fit
is gone, the design can be printed as a release candidate and given a new
evidence number.

## Reference models (third-party STEP)

`reference/esp32_38pin_ref.stl` and `reference/mpu6050_ref.stl` come from
STEP models the user supplied on 13 Nov in `~/Documents/cad-resources`:
`esp32-38-pines-esp-wroom-32-1.snapshot.6/PCB_ESP32-38Pines.step` and
`MPU 6050 IMU.STEP`. The assembly shows them when `use_ref_models = true`.
They are **downloaded models, not the user's boards**. Values read from them
are tagged MODEL in `params.scad`. Where a model value differs from the
earlier provisional one, the value giving more clearance is kept:

| Item | Model | Used | Why |
|---|---|---|---|
| ESP32 PCB | 55.0 × 28.0 × 1.5 | 55 × 28 × 1.6 | model matches typical; thicker kept |
| Header rows | 26.0 apart, 2.50 pin pitch | 25.4 | model pitch is approximate; narrower pedestal is safer |
| Header below PCB | 2.0 plastic, pins to 5.5 | 8.5 | typical real header is longer |
| Tallest top part | WROOM can 3.1, USB 2.6 | 3.5 | margin |
| Mounting holes | 4 × Ø2.24 on 52 × 25 | recorded only | not used by the frame yet |
| MPU PCB | 21.11 × 15.75 × 1.14 | 21.1 × 15.8 × 1.6 | thicker kept |
| MPU height above PCB | pin stubs 2.41, parts 1.6 | 2.4 | earlier 1.2 was too low |

There was no STEP model for the motors, props, battery or AO3400 adapters.
AO3400 is an SMD SOT-23 part (JEDEC body about 2.9 × 1.3 × 1.1 mm). The frame
holds the adapter boards, not the bare SMD part, so the adapter still needs
measuring. To regenerate the STLs, install `cadquery-ocp` in a separate
environment (never the crazyflie `.venv`) and run
`python3 tools/step_to_ref.py`. Check each model's licence before shipping
it in a kit; the files are kept here for design reference only.

## Credits and licence notes

Frame geometry is original to this project. The flight firmware is ESP-Drone
(GPL-3.0), derived from Bitcraze Crazyflie. Its quad sizing (about 45 mm props
on a 90-ish mm frame) informed the decision to accept some board overlap.
