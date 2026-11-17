# Compact two-axis IMU platform — concept review A

**Latest continuation:** [Review B — actuator comparison and revised concept](review-b/engineering-review.md), with [five review sheets](../../../output/pdf/imu-fixture-actuator-concept-review-b.pdf). Review B verifies a new two-SG90 oblique-axis counterexample, recommends the wider-travel roll option with endpoint reserve, and includes a larger complete-board/connector envelope. The original Review A results below are preserved. Review B remains pending concept approval; detailed CAD follows cardboard validation.

Date: 6 November 2026. Status: **Stages 1–3, ready for layout review.**

This package implements the plan's sketch-review milestone. Detailed build123d
solids, cutting templates, STEP and STL exports are intentionally deferred until
the concept is reviewed, as requested. The Python source here is an editable
geometric envelope and drawing generator, not a substitute for the later CAD.
No servos were operated and no physical performance is claimed.

**Updated actuator basis:** the user accepts the SG90s as 180° servos after
measuring about 180° between 500–2500 us and only minimal movement beyond.
Extended-range testing is cancelled. See the
[actuator decision and verified three-SG90 alternative](sg90-180-decision.md).
The current drawings still depict the two-actuator concept with a wider-travel
roll actuator; they do not depict or validate a three-SG90 assembly.
The [Mega tester](../../../bench-tests/sg90-mega-travel/README.md) has been
restored to manual 500–2500 us commands. Detailed CAD remains pending layout review.

**Payload clarification:** the test article is always the complete IMU breakout
PCB, with its onboard components retained and pin headers removed. The entire
board attaches to the tray with tape. The small dark component in the drawing
represents a mounted IC on that PCB, not a separate bare-chip test article.
Tray sizing, mass, clearance and wiring must use the complete breakout module.
The 20 x 16 mm board outline is provisional, not a universal MPU6050 module size.

## Review files

- [Printable concept review](../../../output/pdf/imu-fixture-concept-review.pdf):
  two A3 landscape sheets, printable and vector-based.
- `concept-sheet-1.svg`: isometric, front and side views with dimensions.
- `concept-sheet-2.svg`: the six poses, servo indexing and movement sequence.
- `review-1.png`, `review-2.png`: rendered previews of those PDF pages.
- `parameters.json`: adjustable concept dimensions and an explicit measurement list.
- `pose_table.csv`: verified face-to-angle mapping.
- `verification.json`: numerical results, exclusions and pair clearances.
- Repository-root `tools/imu_fixture_review.py`: source for checks and drawings.

The user's handwritten sketch is the primary topology reference: base, short arm,
two servos and a taped flat platform. Dimensions from the illustrated reference
are starting values, not manufacturing measurements. Its labels are not treated
as instructions or as proof of reachability.

## 1. Feasibility and kinematics

Use a stationary SG90 with a horizontal pitch shaft and a moving SER0053-reference
300-degree positional servo with its roll shaft pointing along the short arm.
The two shaft directions are perpendicular. Extended ideal axis lines intersect;
the lateral offset is distance along the pitch-axis direction to clear its case.
The sensor board is rotated 45 degrees **on** the tray, with no tilted wedge.

World Z is upward. The rotation mapping sensor coordinates into world coordinates
is `R = Ry(a) Rx(b) Rz(45 deg)`. At zero pitch and tray roll, the board plane is
horizontal. Positive pitch lowers the arm's positive-X end. Positive roll follows
the right-hand rule about the arm's positive X axis.

For a stationary sensor, ideal specific force divided by g is:

```
u = -sin(a)
v =  cos(a) sin(b)
w =  cos(a) cos(b)

fx/g = (u + v) / sqrt(2)
fy/g = (-u + v) / sqrt(2)
fz/g = w
```

Gravity acceleration itself has the opposite sign. A `+X` pose means sensor +X
points upward and nominal specific force is `[+1, 0, 0] g`. The tray is vertical
for the X/Y poses; "level" means the selected axis is vertical, not that the tray
is horizontal in all six poses.

| Face up | Pitch a | Tray roll b | Nominal 300-degree motor position |
|---|---:|---:|---:|
| +X | -45° | +90° | 195° |
| -X | +45° | -90° | 15° |
| +Y | +45° | +90° | 195° |
| -Y | -45° | -90° | 15° |
| +Z | 0° | 0° | 105° |
| -Z | 0° | 180° | 285° |

The original aligned-board scheme has specific force
`[-sin(a), cos(a)sin(b), cos(a)cos(b)]`. If both angles are restricted to
[-90°, +90°], its Z component cannot be negative: -Z is unreachable. Extending B
to include 180° while keeping both +/-90° Y poses requires 270° total roll travel.
The 45-degree board mounting reduces A's requirement from 180° to 90°, while
retaining B's 270-degree requirement. This establishes the proposed configuration;
it is not a general impossibility proof for every conceivable two-axis mounting.

TowerPro lists the SG90 at 9 g, about 23 x 12.2 x 29 mm, with 1.8 kgf·cm **stall**
torque at 4.8 V. Its response on the digital SG90 page says normal servos operate
over 0–150° unless specified otherwise. Actual units must be tested. Two ordinary
SG90s are therefore not assumed capable of the table above. The accepted fallback
changes only the roll actuator, preserving the arm and two-actuator count.

### Servo indexing and limits

For A, establish the measured motor position `A0` that holds the arm horizontal:
`motor_A = A0 + direction_A * a`. For B, install the horn so the measured motor
center `Bc` corresponds to tray roll +45°:
`motor_B = Bc + direction_B * (b - 45°)`. Directions are +1 or -1 after checking
the actual installation. For a nominal center of 150° and positive direction,
this becomes `motor_B = b + 105°`.

The listed motor angles are not Arduino `Servo.write()` values and do not imply
a universal PWM map. Measure several unloaded pulse/angle points without driving
against stops; retain at least 5° beyond each required extreme. A needs a usable
100° span including that reserve. B needs at least 280°, correctly indexed.
SER0053's published 300° +/-10° is a candidate specification, not a measurement.
Do not substitute a continuous-rotation speed-control servo.

## 2. Mechanical layout and changes from the starting plan

| Feature | Review A |
|---|---:|
| Base | 90 x 70 x 3 mm laminated |
| Pitch axis above base upper surface | 70 mm |
| Pitch axis origin relative to base center | X = -15 mm, Y = 0 |
| Roll axis lateral position | **Y = +15 mm** |
| Roll horn plane along local X | 32 mm |
| Tray extent along local X | 35 to 65 mm |
| Tray | 30 x 30 x 3 mm |
| Tray lower face above roll axis at B=0 | 5 mm |
| Complete breakout PCB envelope, provisional | 20 x 16 x 1.6 mm, plus 2 mm onboard components |
| Tape layer, provisional | 0.5 mm |
| Structural card laminate, provisional | 1.5 mm |

The initial 12 mm lateral offset gave only 4.5 mm between the tray tab and pedestal
near A=42°, B=-90°. **Review A increases that offset to 15 mm.** The base and
50 mm sensor-center reach remain unchanged. Sensor die height is approximately
11 mm from the roll axis in the assumed module envelope; the distance to the
pitch axis is about 51 mm. Both can be adjusted once the actual module is measured.

The pedestal is a closed folded section with two triangular side braces. The arm
is a folded channel with a laminated horn plate. Two small folded/laminated pads
support the roll-servo body while its projecting mounting ears clear the channel
floor. The tray uses a downturned tab bonded to the supplied horn. Preserve access
to both horn center screws. Hole locations, horn profiles and access openings
will be finalized in the detailed CAD stage using the actual supplied horns.

The SER0053 manufacturer drawing gives a 23 x 12 mm case footprint, 27.3 mm case
height, 32.5 mm ear span, 27.8 mm mounting-hole spacing and 2.2 mm holes. The main
case shoulder is shown at 23.2 mm and the underside of the mounting ear at 16.3 mm.
The concept uses a conservative rectangular case envelope. Shaft projection,
eccentricity and horn geometry remain explicit approximations. SG90 flange and
shaft details also remain provisional; do not cut final servo pockets from these
illustrations.

## 3. Clearance verification and its limits

All six rotations match the intended unit specific-force vectors to a maximum
numerical error of 2.27e-16. These floating-point results demonstrate the ideal
kinematics, not real-world angular accuracy.

Every transition is constrained to: return A to zero, change B within [-90°, 180°],
then set A to its next target. The union of those paths is checked using 903
samples at 0.5° intervals. The two nonzero-pitch paths have B=-90° and +90°;
the continuous roll path has A=0°. Simultaneous arbitrary motion outside these
paths has not been cleared.

Distances are computed between oriented rectangular bulk envelopes using bounded
least squares. A support-plane separation lower bound is checked against each
primal solution. An additional 0.588 mm bound, based on rotation radius and angular
sample spacing, conservatively covers motion between samples.

| Result | Value |
|---|---:|
| Minimum sampled bulk-part separation | 6.000 mm |
| Closest pair | SG90 case / arm channel near wall |
| Conservative separation along entire defined paths | **5.412 mm** |
| Minimum sampled moving height above base top | 13.431 mm |
| Conservative moving height above base | **12.844 mm** |

The 5 mm criterion applies between relatively moving bulk assemblies. Bonded
subassemblies and intended shaft/horn joints are excluded. Close-fitting cradle
supports are intentional. The screen does not certify actual horn details,
adhesive straps, mounting screws, cable motion or real manufacturing tolerances.
The modest remaining clearance margin makes physical measurement necessary.

### Wiring

The red dashed loops are routing intentions, not a proven flexible-cable model.
Solder thin flexible wires sideways, relieve strain on the tray, and provide a
separate loop at each joint. Lay out the roll loop near B=45° (motor mid-travel),
so the two extremes use approximately +/-135° of relative motion. Keep the fixed
controller and power supply off the moving arm. Sweep slowly and confirm that no
wire rubs, catches, tightens or pulls the tray away from its pose. Return through
the allowed angle range rather than accumulating turns.

## 4. Loads, stiffness, mounting and bench acceptance

The plan's illustrative pitch load is:

`0.009 kg * 2 cm + 0.008 kg * 5 cm + 0.004 kg * 2 cm = 0.066 kgf·cm`

This is approximately 0.00647 N·m. It is small compared with the published SG90
stall figure, but stall torque is not its continuous working rating. The masses
and lever arms are assumptions, not weighed prototype values. A tray/board mass
of 8 g with an 8 mm roll-axis offset would produce about 0.0064 kgf·cm at B before
wire torque. Recalculate both using actual masses, sensor offset and cable forces.
Use slow movements and check for heating, horn slip or sustained chatter.

For bending, the useful first approximation is `deflection = F L^3 / (3 E I)`.
The stiffness of biscuit-box card, folds, glue joints and laminations is unknown,
so assigning a precise modulus would imply false confidence. The folded section
increases bending stiffness; bench-test it under the actual load. A 0.5 mm tip
change over a 50 mm reach corresponds to about 0.57° and is a useful diagnostic
target, not a prediction. Check torsion and horn-plate peeling as well as bending.

Tape the base to a level bench during initial tests. A lightweight cardboard base
is not assumed free-standing and tip-resistant. If free-standing use is wanted,
weigh the completed parts, check the combined center of mass against the support
polygon in every pose, and add low ballast only as required.

Removing headers helps the board lie flat. Remaining solder protrusions, warped
card and unequal tape thickness can still tilt it. Check the board reference
plane independently. For the first prototype, target alignment within 2° and
repeatability within 1° over at least ten complete cycles. Check approach from
both directions, since backlash and cable torque can change the result. An
uncalibrated accelerometer is not an independent absolute-angle reference.

Begin with a two-second dwell, then inspect raw data and extend the delay until
movement has settled. A 2° tilt can introduce about 0.035 g on a transverse axis,
even though the nominal axis's cosine error is only about 0.00061 g. This is an
experimental calibration holder, not a precision metrology instrument.

## 5. Cardboard assembly intent and next deliverables

Measure sheet thickness from a stack of several biscuit-box sheets before sizing
folds. Laminate the base/tray to about 3 mm and stiff structural panels to about
1.5 mm; press flat during curing. Layer counts must use measured finished laminate
thickness, including glue, rather than assuming six layers always equal 3 mm.

Planned assembly order:

1. Laminate flat panels; form pedestal, braces and channel arm.
2. Measure unloaded actuator travel and establish both horn reference positions.
3. Secure the SG90 to the pedestal and the horn plate to its supplied horn.
4. Fit the roll-servo cradle and retain its case with tape straps.
5. Attach the folded tray tab to the supplied roll horn, keeping screw access.
6. Tape the headerless board at the marked 45° angle, then solder/route flexible leads.
7. Tape the base down and carry out a slow clearance and settling test.

After sketch review: build the editable build123d model; produce material-aware
cut/fold templates and assembly instructions; export checked assembly/part STEP
and structural STL files. The model will include actual mounting interfaces,
individual components and all six poses. Firmware is outside this deliverable.

## Reproduction

Checks use Python 3 with NumPy and SciPy. Drawings use Python 3 with NumPy and
ReportLab, plus the Liberation Sans font files on this machine. Poppler renders
the PDF previews. No package installation or changes to firmware are required.

Run from the repository root:

```bash
python3 tools/imu_fixture_review.py --check
/home/rbj/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 tools/imu_fixture_review.py --render
pdftoppm -scale-to 1800 -png output/pdf/imu-fixture-concept-review.pdf docs/hardware/imu-fixture-review/review
```

Always rerun the checks before rendering after a geometry change. The renderer
requires a passing verification result. Initial envelope details remain editable
in the Python source as well as the main dimensions in the JSON file.

## Sources

- [TowerPro SG90 Analog specifications](https://towerpro.com.tw/product/sg90-analog/).
- [TowerPro SG90 Digital manufacturer response about travel](https://towerpro.com.tw/product/sg90-7/).
- [DFRobot SER0053 specifications](https://www.dfrobot.com/product-2118.html/).
- [SER0053 mechanical dimension drawing](https://dfimg.dfrobot.com/enshop/image/data/SER0053/2_0x0.png.webp).

Published dimensions establish reference envelopes only. The two physical servos,
the actual PCB and the cardboard still require measurement.
