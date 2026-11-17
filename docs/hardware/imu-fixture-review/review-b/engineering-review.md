# IMU fixture — actuator and concept review B

6 November 2026. **Phases 1–3 complete; concept submitted for review, not approved.**

## Recommendation

Use **one existing SG90 for horizontal pitch and one micro positional servo with at least 280° measured smooth usable roll travel**. Retain perpendicular axes, a short folded arm and a flat taped-board tray. DFRobot SER0053 is the reference candidate, not a validated purchase. If a candidate fails travel, stability or repeatability checks, do not build around its advertised range.

The important new finding is that **two ordinary 180° SG90s can reach all six faces with axes 45° apart and a different board mounting**. Thus three servos are not inherently necessary. That arrangement consumes the entire 180° span of both joints, with zero endpoint adjustment reserve, and requires more demanding axis and tray indexing. It is a credible low-cost alternative to review, but not the preferred reliable first build. The selected two-actuator arrangement has simpler perpendicular mounting and much greater pitch reserve. No purchase, firmware change, final cutting template or CAD export has been made.

## Evidence retained

Reviewed the original README, decision Markdown/JSON, two-sheet concept PDF, geometry generator, restored Mega sketch and its README, validation record and protractor. Both original reference images were inspected. The handwritten base/short-arm/tray topology is retained. The generated reference image's labels and face drawings are not kinematic evidence.

The user's approximately 0/90/180° observations at 500/1500/2500 us establish the accepted 180° travel basis for the tested SG90. They do not establish loaded precision or a universal PWM map. No endpoint-extension investigation was repeated. Existing source and result files remain intact; this revision has separate geometry and verification outputs. The earlier 5.41 mm clearance applies to Review A only.

Re-evaluation of the established matrix `R = Ry(a) Rx(b) Rz(45°)` reproduces all six force vectors with maximum vector error 2.27e-16. This is floating-point agreement, not angular accuracy. The three-SG90 serial model also reproduces all six faces.

| Face up | Pitch a | Roll b | Serial B offset | Serial C offset |
|---|---:|---:|---:|---:|
| +X | -45° | +90° | +22.5° | +22.5° |
| -X | +45° | -90° | -67.5° | -67.5° |
| +Y | +45° | +90° | +22.5° | +22.5° |
| -Y | -45° | -90° | -67.5° | -67.5° |
| +Z | 0° | 0° | -22.5° | -22.5° |
| -Z | 0° | 180° | +67.5° | +67.5° |

World Z is up; +X means sensor +X up and ideal specific force +1 g on X. Gravitational acceleration has the opposite sign. All angles are mechanical joint angles, not `Servo.write()` values. For A, command a calibrated per-unit map relative to the horizontal reference. For the wide roll servo, its measured center corresponds to tray roll +45°, so the mechanical offset is b−45°; required offsets are −135° to +135°.

## Options compared

Masses below are **design budgets**, not weighed assemblies. Assumed moving payload (tray, board, connectors, tape, attached lead) is 12 g; one roll servo is 9 g; arm/cradle/horns total 6 g for A. Controllers and power remain on the bench. Costs exclude a common supply, shipping, taxes and tools.

| Criterion | A: SG90 + wide roll | B: three serial SG90s | C: two SG90s + 2:1 roll transmission | D: two SG90s, 45° axes |
|---|---|---|---|---|
| Six-face reach | Exact; 90° pitch / 270° roll | Exact; 90° / 135° / 135° | Exact ideally; 90° pitch / 135° motor roll | Exact; 180° at each joint |
| Actuators | 2 | 3 | 2 | 2 |
| Nominal endpoint reserve | Pitch 45°/end; roll >=5°/end after measurement | Pitch 45°; each roll 22.5° | Pitch 45°; roll motor 22.5° | Zero at both joints |
| Mechanism / extras* | Lowest; 1 cradle, 1 tray bracket, no extra shaft | 1 extra moving servo cradle and horn joint | 2 wheels, belt/cord or gears, output axle, 2 supports, tension adjustment | Oblique cradle and different tray indexing; no transmission |
| Stability / backlash | Two servo gear trains + card compliance | Three gear trains; roll errors add; cradle bends | Gear/belt error plus amplified motor error | Two gear trains; endpoint/indexing errors hard to trim |
| Moving mass budget | ~27 g | ~39–45 g | ~32–42 g | ~27–33 g, geometry dependent |
| Static pitch torque estimate | ~0.10 kgf·cm | ~0.17–0.20 kgf·cm | ~0.12–0.17 kgf·cm | Requires layout; likely similar mass, larger pitch sweep |
| Roll burden | ~0.017 kgf·cm plus lead torque | B supports C and cradle; more bending | Motor needs 2× output torque / efficiency | Full-range operation and tray offset must be checked |
| Fabrication accuracy | Square faces, stiff horn plates | Parallel shaft directions, cradle symmetry, added alignment | Accurate wheel centers/radii, axle alignment/tension | Accurate 45° axis angle, 3D indexing and full endpoint span |
| Cardboard / assembly | Best; short folds and local gussets | Possible, bulkier and more flexible | Poor for reliable low backlash with household tools | Possible; a 45° folded saddle, more clearance development |
| Incremental actuator cost | SER0053 listed US$5 + delivery | Zero only if a third SG90 is already owned | No extra servo; transmission parts/materials unknown | Zero if two SG90s available |
| Later printing | Straightforward rigid cradles | Feasible but permanently more joints | Printing improves wheels/supports, does not remove lash | Printing improves oblique alignment, not endpoint reserve |
| Decision | **Preferred, conditional on actuator acceptance** | Fallback if all-SG90 and reserves are required | Do not choose merely to save a servo purchase | Valid alternative, mechanically unvalidated; no reserve |

*Extras exclude common base, pedestal, arm, tray, horns, straps and wire. Part counts depend on whether folds are integrated; these are functional components, not a promised cut-piece count.

### A — reference actuator and mounting

Manufacturer pages checked 6 November 2026: [DFRobot SER0053](https://www.dfrobot.com/product-2118.html) lists 9 g, 300° ±10°, PWM 500–2500 us, 4.8–6 V, rated torque >=0.32 kgf·cm and stall torque >=1.0 kgf·cm at 4.8 V. At 6 V these are >=0.4 and >=1.2 kgf·cm. Price displayed: US$5, excluding delivery/import charges. Listing is not proof of local availability, backlash or positioning accuracy. Its clutch is overload protection, not a precision coupling. Manually turning 360° does not mean 360° commanded position control. The [manufacturer drawing](https://dfimg.dfrobot.com/enshop/image/data/SER0053/2_0x0.png.webp) supports a nominal 23 × 12 mm case footprint, 27.3 mm axial height, 32.5 mm ears and 27.8 mm hole pitch. Shaft/horn interfaces must be measured.

[TowerPro SG90 Analog](https://towerpro.com.tw/product/sg90-analog/) gives 9 g, approximately 23 × 12.2 × 29 mm and 1.8 kgf·cm stall torque at 4.8 V. These are reference specifications; the owned units' loaded capabilities are not established. Stall torque is not continuous working torque.

The roll case rests on two glued pads in the folded arm, restrained by removable tape bands around its body. Leave ears and wire exit clear; do not rely on friction alone. Use its supplied horn and center screw. Pitch uses the existing SG90 horn and screw. No shaft coupler or external bearing is initially needed at these small assumed loads; internal servo output supports carry the cantilever. Their allowable bending loads are unspecified, so no numerical shaft safety factor is claimed.

### B — serial stages: mechanically plausible, not yet cleared

Put B behind C, both output directions along +local X. B's horn carries a laminated endplate with two short folded cheeks supporting C's case. C's horn then carries the tray. The bodies cannot occupy the same axial space: budget roughly another 29–35 mm of axial stack plus horn/plate spacing. Board reach is likely 85–95 mm, compared with 57 mm in A. A higher pivot (roughly 95–105 mm) or a changed swept envelope may be needed. These are packaging estimates, not approved dimensions.

Strict coaxiality is unnecessary for orientation: parallel axes produce the same sum of rotations even if their lines are offset. Offset adds translation, swept volume and varying gravity torque. Avoid a bearing coupling between the two outputs; it would overconstrain cardboard alignment. An open cradle is necessary to retain access to B's screw before installing C, and to C's screw from beyond the tray tab.

For a 9 g C servo plus 3 g cradle with a 10 mm radial center-of-mass offset, B receives another ~0.012 kgf·cm gravity torque. More importantly, a 24 g downstream load 35 mm ahead of B gives ~0.084 kgf·cm output-shaft bending moment. These are different load components; comparing bending to motor stall torque is invalid. A 12 g tray/board at 90 mm, C at 55 mm, B at 20 mm and 9 g supports at 35 mm gives ~0.207 kgf·cm pitch torque. Keep the downstream assembly close and symmetric.

Use a pitch loop for all moving leads, a B loop for C's supply plus payload wires, and a C loop for payload wires only. Each loop needs anchors on both sides of its joint. Center both roll loops at q=0, giving ±67.5° relative travel. Gear backlash and compliance from B and C add in net roll; equal commanded angles do not ensure equal physical angles. Coaxial stacking, strap protrusions and cradle swing must be swept physically; Review A/B clearance values do not apply to this option.

### C — travel multiplication

For output/input angular ratio k, 270° output needs 270/k input. With 5° input reserve per end, k must be >=270/170=1.588. A nominal 1.5:1 ratio consumes the full 180° and has no reserve. **2:1** gives 135° motor travel and 22.5° reserve per end. Output torque is approximately efficiency × input torque / 2; angular motor error is doubled before adding transmission error.

A 24 mm pitch-diameter driver and 12 mm output pulley illustrate 2:1, with a separate supported output axle carrying the tray. Belt tension imposes shaft radial load. Smooth string/pulleys can slip or change effective radius; opposed anchored tendons need controlled wrap, preload and two cable paths. Small cardboard gears require accurate concentric teeth and supports and wear under reversal. A printed or purchased toothed belt and supported axle is credible later but adds more interfaces than A. Do not hang an unsupported transmission wheel and tray from a cardboard hole and call it a bearing.

## Alternative reachability and minimum actuator count

### Exact 45°-axis counterexample (D)

At zero joints let A rotate about world Y and B about `m=(1,1,0)/sqrt(2)`. B follows A. These directions are 45° apart. Define the fixed board mounting matrix, columns being sensor axes in the zero-joint arm frame:

```
S = [ 1/2       1/2        1/sqrt(2) ]
    [ 1/2       1/2       -1/sqrt(2) ]
    [-1/sqrt(2) 1/sqrt(2)  0         ]
R = Ry(a) Rot(m,b) S
f/g = R.T [0,0,1]
```

S is orthonormal with determinant +1. This mounts the board vertically at joint centers: its plane contains m and world Z, and its X/Y directions lie at ±45° in that plane. The roll shaft lies along the tray plane. A 45° servo saddle and an indexed tray tab can realize this without a spatial linkage. This changes the mounting and pose table; the original 45° in-plane table remains correct for A.

| Face | a | b |
|---|---:|---:|
| +X | -90° | -90° |
| -X | +90° | -90° |
| +Y | -90° | +90° |
| -Y | +90° | +90° |
| +Z | 0° | -90° |
| -Z | 0° | +90° |

The new script checks all six exactly. No oblique assembly clearance is claimed. Full ±90° pitch also swings the arm beneath and above the pivot; a higher stand, suitable setback and servo-body clearance would need development. A near-180° measured span and uncertain loaded endpoints offer no assurance of 2° absolute alignment. Horn indexing can shift the window but cannot enlarge it. If both endpoints are demonstrably usable and the user accepts zero reserve, D may become the cheapest viable prototype; it merits reconsideration before buying hardware if cost is the dominant priority.

### What other changes accomplish

- Merely moving axes in space changes positions and loads, not their orientation map. It cannot fix missing gravity vectors.
- With the original perpendicular horizontal pitch/roll, `f` before the board mounting is `[-sin a, cos a sin b, cos a cos b]`. For pitch within ±90° and any 180° roll interval, all vectors lie in a closed hemisphere. A fixed board rotation only rotates that hemisphere; it cannot contain all three independent antipodal axis pairs. This proves the limitation for that useful centered-pitch family, not every indexed or oblique mechanism.
- With in-plane board angle theta between 0° and 90°, the original positive-cosine-pitch solution requires pitch span `2 max(theta,90°−theta)` and roll span 270°. Theta=45° minimizes pitch span at 90°; it does not solve the roll limit.
- Swapping pitch and roll labels or using an outer world-vertical yaw does not rescue the original table. For `R=Rz(yaw)Q`, `R.T z=Q.T z`: yaw cancels. An inner axis that tilts with its carrier can affect gravity, but then its actual map must be checked; D is one such explicitly derived alternative.
- An exploratory 80-start numerical search varied both axis directions, arbitrary board mounting and six joint pairs inside ±85°. It found no exact solution; best total vector residual was 0.2107. This is **not an impossibility proof** and is not the basis for claiming a global minimum travel. The analytic counterexample above is the useful positive finding.
- One fixed-axis direct-drive actuator cannot reach all six: its gravity-vector orbit has constant projection on that shaft axis. The six ±basis vectors cannot all share that projection. A one-motor cam/indexer or tumbling mechanism could sequence multiple axes, but adds contacts, detents and a transmission. No global lower bound is asserted over all conceivable mechanisms.

**Minimum practical count under the simple serial rotary architecture: two.** A meets the intended endpoint reserve with a suitable wide servo. D uses two existing SG90s at zero reserve. Three is a practical fallback with ordinary SG90s and comfortable reserve, not a universal necessity.

## Preferred mechanical concept B

This is an intentionally small revision of the existing assembly, allowing more realistic payload space and screw access. Approximate dimensions in mm:

| Feature | Review B | Reason |
|---|---:|---|
| Base | 90 × 80 × 3 | Adds lateral room for the wider arm; tape to bench |
| Pitch shaft height above base | 75 | Inversion clearance with connector envelope |
| Pitch origin | X=-15 relative to base center, Y=0 | Same fore/aft placement |
| Roll axis lateral location | Y=+20 | Clearance and arm packaging |
| Roll case rear / horn plane | local X=4 / 36 | Moves case away from pitch screw access line |
| Board center reach | local X=57 | Consequence of case and larger tray |
| Tray | 36 × 36 × 3, X=39…75 | Holds 24 × 20 board at 45° with ~2.4 mm edge margin |
| Tray lower face | 5 above roll axis | Short folded tray tab |
| PCB/tape | 24 × 20 × 1.6 / 0.5 | Assumed complete board footprint, must measure |
| Components + connector keep-out | Full PCB footprint, 10 above PCB | Conservative provisional upper envelope |
| Arm | 39 long × 30 wide channel; ~17 deep walls | Closed load path through horn plate, floor and walls |
| Structural card laminate | Nominal 1.5 | Layer count deferred until thickness measured |

Do not remove connectors as a hidden condition of feasibility. If actual connectors overhang the 24 × 20 footprint or exceed the 10 mm height envelope, enlarge the keep-out and rerun the concept check. Account for solder protrusions below the PCB, use equal-thickness tape pads on clear underside regions, and avoid pressing components into card. The full PCB is mounted, never just the sensor IC.

The stationary SG90 has a horizontal +Y output supported by its own case. Its case sits in a braced pedestal pocket. Its horn drives a laminated plate bonded into the arm channel. The roll servo output points along local +X; its case is supported on pads and retained by bands. The supplied roll horn drives a downturned tray tab, reinforced by two small local gussets. Glued card joints carry shear through broad faces; avoid unreinforced edge-only bonds. Use the supplied two horn center screws; any tiny horn-to-card screws are optional reinforcement only after testing the bond. Tape bands retain servo cases without trapping their leads.

Keep an access opening at each horn center screw. At A, the roll case begins 4 mm forward of the pitch screw centerline, leaving a nominal straight approach along Y for a small screwdriver; its actual handle/bit corridor needs measurement. At B, the tab requires an opening along X; screw access is below the tray. Fit horn screws before the board, with removable tape straps. The sketches indicate these access points; they do not specify final hole sizes.

### Clearance screen and scope

The same box geometry generates every view and all six poses. 903 states at 0.5° intervals cover the union of allowed transitions: first return pitch to zero, move roll within -90…180°, then move pitch to target. No simultaneous arbitrary motion is authorized by this screen.

Minimum sampled relative bulk-part separation: **6.00 mm**. Conservative between-sample allowance: **0.679 mm**, leaving **5.32 mm** throughout those paths. Moving-to-base height bound: **8.56 mm**. The component/connector envelope is included. Fixed attachments, contacting parts of the same rigid group and intended shaft/horn interfaces are excluded. Flexible wires, straps, real horn contours, screwdriver volumes, cardboard flex and tolerances are not collision validated. These are concept envelope checks, not build123d CAD validation.

The box model represents pedestal material conservatively; the drawing uses two triangular braces. The tray gussets are drawn triangular and checked with containing boxes. Never interpret a nominal 5 mm modeled gap as a guaranteed physical gap after assembly.

### Loads and stiffness

With masses in kg and radii in cm, conservative pitch gravity estimate is `0.009×2 + 0.012×5.7 + 0.006×2.5 = 0.1014 kgf·cm` (~0.00995 N·m). Roll estimate with 14 mm radial payload offset is `0.012×1.4 = 0.0168 kgf·cm`. Actual centers of mass can differ. A provisional 0.02 kgf·cm cable allowance and a factor of three for acceleration/uncertainty give approximately 0.36 pitch and 0.11 roll kgf·cm. This is a screening budget, not a certified factor of safety or a measured wire torque. Roll is below SER0053's listed 4.8 V rated torque; pitch remains subject to loaded tests because SG90 continuous rating is unavailable.

The payload's approximate B-shaft bending moment is `0.012×2.1 = 0.0252 kgf·cm`, before wire forces. Shortening the tray and reducing connector/lead mass reduces bending even if roll torque is small. Do not add an external bearing unless the actual horn visibly rocks; otherwise it adds alignment and friction problems.

A 0.5 mm structural deflection over 57 mm is about 0.50°. Aim for less than 0.3 mm load-dependent tip shift (~0.30°), but verify torsion separately. Folded channels, laminated horn plates, triangular pedestal braces and local tray gussets are the useful reinforcements. Tape the light base down; free-standing stability has not been demonstrated.

### Cable and power concept

Use thin flexible leads with strain relief on the tray, arm and stationary pedestal. A loop crosses pitch; a separate loop crosses roll. Index the roll loop at tray roll +45° so its extremes are approximately ±135° from neutral. Route outside the arm's near wall and tray sweep; the red dashed drawing is a routing intention only. No slip ring is needed because motion reverses within bounded travel. Check that connector mass, lead bending and tension do not move the tray.

For the eventual loaded multi-servo fixture, use a regulated external supply with common signal ground, sized using measured current peaks. Do not extrapolate the old one-unloaded-servo USB test to the assembled mechanism. MCU choice and firmware remain deferred; the Mega tester is unchanged.

## Accuracy and independent acceptance

The 2° absolute and 1° repeatability values are targets, not claims. Gear lash, shaft rock, cardboard creep, horn flex, tape tilt, axis misalignment and wire torque could dominate. A notional worst-case allocation of 0.5° each to datum alignment, servo mapping, structure/cable effects and mounting yields 2°, with no proof those allocations are achieved. Additional serial roll joints make this budget harder, not easier. Per-face pulse trim can correct repeatable bias; it cannot remove scatter or loose joints.

Use an independent optical reference to avoid loading the tray with a heavy angle gauge. Put lightweight orthogonal fiducial edges/pointers aligned to PCB X/Y and a square-established PCB normal on the tray. Use two perpendicular camera views with plumb references adjacent to the fixture, fixed cameras, an image scale and a calibrated perspective model (or distant views with quantified perspective error). Reconstruct each selected signed axis in 3D and measure its angle from vertical; one camera alone can miss out-of-plane tilt. A 60 mm pointer gives 1.05 mm tip displacement per degree (sensitivity illustration, not a required attachment). Prefer existing board-edge fiducials; any added pointer must remain light and clear the full sweep. Choose imaging resolution and reference setup to resolve <=0.3–0.5°, and cross-check with a known square/level or independently verified inclinometer on a stationary reference. Do not claim that pixel count alone establishes accuracy.

Fiducials reference PCB artwork/edges and the assumed chip orientation. Package-to-PCB or die-to-package misalignment is a separate uncertainty; the fixture cannot independently identify that using an uncalibrated IMU alone. A demonstrably aligned sensor-package datum improves the reference if available.

For every face, record at least ten full cycles with approaches from both directions where mechanically allowed. Report maximum tilt from the intended vertical (target <=2°), maximum pairwise angular spread at each face (target <=1°), mean bias, approach hysteresis and drift. Measure the assembled fixture under the intended wire load, after warm-up, without touching it. Check separate joint motion to locate excessive lash. Use repeatable approach directions only if bidirectional tests show a benefit; verify that any take-up move stays within the cleared paths and reserves.

Start each stationary collection after **two seconds**. Compare independent optical motion and raw accelerometer windows; extend dwell until vibration/jitter and mean drift are acceptably small for the intended calibration uncertainty. Accelerometer stability helps determine settling but does not validate absolute orientation. A 2° tilt produces about 0.035 g transverse projection; mechanical tolerance must be included in the calibration error budget.

## Review gate and reproduction

Review the preferred A layout, the larger provisional board/connector envelope and the decision to retain endpoint reserve. After concept approval: measure real hardware and cardboard thickness, then develop cardboard cut/fold patterns and practical assembly verification. **Only after cardboard concept validation** proceed to build123d assembly, complete joint/clearance validation and STEP/STL exports. No CAD-environment claim is made at this stage.

Run `python3 tools/imu_fixture_review_b.py` for numerical checks; use the bundled Python with `--render` for the PDF/SVG review sheets. `alternative-kinematics.json` records both verified alternative tables. `verification.json` records only the preferred arrangement's envelope screen. `exploratory-search.py` preserves the bounded numerical exploration; it is not a proof or a hardware test.
