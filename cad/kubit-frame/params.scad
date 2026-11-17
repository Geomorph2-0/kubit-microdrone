// Kubit micro-quadcopter frame — parameters (single source of truth)
// ---------------------------------------------------------------------------
// PRELIMINARY, NOT RELEASED. Written from scratch 13 Nov 2026; nothing reused
// from cad/codex-prototype-superseded/.
//
// Tags:
//   VERIFIED     – checked against a delivered part (none yet)
//   NOMINAL      – part designation / seller listing, not measured
//   PROVISIONAL  – typical or assumed value; measure and replace
//   DESIGN       – a design choice, change freely
//
// Axes: +X = front, +Y = left, +Z = up. Origin = geometric centre of the four
// motors, on the print bed (underside of the centre plate). Units: mm.
// ---------------------------------------------------------------------------

// ---------- Printing tolerance ----------
fit_tol            = 0.20;  // DESIGN  general clearance for slip fits (0.4 mm FDM)
nozzle             = 0.40;  // PROVISIONAL printer not yet known

// ---------- Motors (8520 coreless brushed) ----------
motor_d            = 8.50;  // NOMINAL "85" of 8520 — measure top/mid/bottom
motor_len          = 20.0;  // NOMINAL "20" of 8520 — measure can length
motor_fit_clearance= 0.10;  // PROVISIONAL bore = motor_d + this; set from coupon
socket_wall        = 1.30;  // DESIGN  >= 3 perimeters at 0.4 mm nozzle
socket_h           = 7.0;   // DESIGN  grip length on the can
stop_lip_w         = 0.80;  // DESIGN  radial width of bottom stop lip
stop_lip_t         = 0.60;  // DESIGN  lip thickness (printed on bed, no overhang)
wire_notch_w       = 2.6;   // PROVISIONAL two motor leads side by side; measure
wire_notch_h       = 2.2;   // DESIGN
wire_notch_angle   = 35;    // DESIGN  notch rotated off the arm axis so leads exit beside the rib
socket_slit        = false; // DESIGN  relief slit; off by default (crack risk)
socket_slit_w      = 0.6;   // DESIGN
motor_z0           = 0.0;   // DESIGN  motor can bottom height (rests on lip top)

// ---------- Propellers ----------
prop_d             = 45.0;  // NOMINAL seller listing; measure tip to tip
tip_gap            = 10.0;  // DESIGN  adjacent tip gap. 6 is the minimum for the props alone;
                            //   10 keeps blade tips >= 3 mm from the provisional
                            //   MPU stack, which sits at prop height. Revisit after measuring.
prop_plane_above_motor = 4.0; // PROVISIONAL shaft protrusion + hub; measure
prop_vclear_min    = 3.0;   // DESIGN  min vertical gap prop plane -> parts below

// ---------- Layout ----------
// Symmetric X by default. Stretched-X preset (no board/prop plan overlap):
//   motor_ax = (prop_d + tip_gap)/2;  motor_ay = board_w/2 + prop_d/2 + 3;
// X is the board's long axis, so the stretch goes sideways (Y).
motor_ax           = (prop_d + tip_gap) / 2;   // DESIGN  |x| of each motor
motor_ay           = (prop_d + tip_gap) / 2;   // DESIGN  |y| of each motor

// ---------- Arms ----------
arm_t              = 1.6;   // DESIGN  flat strip thickness (8 layers @0.2)
arm_w_tip          = 4.0;   // DESIGN  strip width at the socket
arm_w_root         = 10.0;  // DESIGN  strip width at the plate (driver pad seat)
arm_web_h          = 3.0;   // DESIGN  vertical rib height above the strip
arm_web_t          = 1.2;   // DESIGN  rib thickness (3 lines at 0.4)
arm_root_fillet    = 3.0;   // DESIGN  fillet radius where arm meets plate

// ---------- Centre plate ----------
plate_t            = 1.6;   // DESIGN
plate_margin       = 2.0;   // DESIGN  plate overhang past board ends
plate_w            = 28.0;  // DESIGN  >= board_w; strap ears stick out beyond it
plate_corner_r     = 3.0;   // DESIGN
plate_rim          = 2.6;   // DESIGN  edge band left after lightening windows
lightening         = true;  // DESIGN

// ---------- ESP32 38-pin DevKit (user confirmed 38-pin, 13 Nov) ----------
// MODEL = read from a third-party STEP model (~/Documents/cad-resources,
// "PCB_ESP32-38Pines.step", 2020), not from the user's board. Where the model
// and the earlier typical value differ, the value that gives MORE clearance is
// kept until the real board is measured.
board_l            = 55.0;  // MODEL 55.0 (matches typical); measure
board_w            = 28.0;  // MODEL 28.0 (matches typical); measure
board_t            = 1.6;   // PROVISIONAL; MODEL says 1.5 — 1.6 kept (more stack height)
board_top_parts_h  = 3.5;   // PROVISIONAL; MODEL: WROOM can top 3.1, USB socket 2.6 above PCB
header_below_pcb   = 8.5;   // PROVISIONAL pins-down header (plastic+pin). 0 = pinless.
                            //   MODEL: 2.0 plastic + pins to 5.5 below PCB; typical
                            //   real headers reach ~8.5, so 8.5 kept until measured
header_row_pitch   = 25.4;  // PROVISIONAL row centre spacing. MODEL says 26.0 but draws a
                            //   2.50 mm pin pitch (real 2.54), so it is approximate;
                            //   25.4 kept because it gives the narrower, safer pedestal
board_hole_d       = 2.24;  // MODEL  4 corner mounting holes (unused by the frame yet)
board_hole_dx      = 52.0;  // MODEL  hole spacing along the board (X)
board_hole_dy      = 25.0;  // MODEL  hole spacing across the board (Y)
usb_overhang       = 0.5;   // MODEL  micro-USB socket past the board end; socket 7.6 wide
header_keepout_w   = 3.2;   // DESIGN  width kept clear around each header row
board_float        = 1.0;   // DESIGN  foam tape thickness under the board (BOM F4)
board_x_offset     = 0.0;   // DESIGN  move board fore/aft to trim CG
usb_end            = -1;    // DESIGN  -1 = USB at rear (-X), +1 = front
usb_plug_w         = 12.0;  // PROVISIONAL cable plug body width for clearance

// ---------- Board pedestals (support under the short ends, between pin rows) ----------
// Each pedestal is a transverse wall with a 45-degree-chamfered top flange
// (printable without support) that carries a strip of foam tape.
ped_wall           = 1.6;   // DESIGN  wall thickness
ped_top_w          = 4.0;   // DESIGN  flange width at the top (tape land)
ped_inset          = 0.0;   // DESIGN  flange outer edge inset from board end
end_stop_h         = 1.6;   // DESIGN  tab height above board underside, non-USB end
end_stop_t         = 1.2;   // DESIGN
end_stop_w         = 6.0;   // DESIGN
end_stop_gap       = 0.4;   // DESIGN  board-end to stop clearance

// ---------- MPU-6050 module (HW-123 fitted now, GY-521 planned) ----------
// MODEL = third-party "MPU 6050 IMU.STEP" (GY-521 layout: 8-pin header on the
// 21 mm edge, two 3.1 mm holes 15.56 apart on the far edge). Not the HW-123 itself.
mpu_l              = 21.1;  // MODEL 21.11 (axis along frame X); measure the HW-123
mpu_w              = 15.8;  // MODEL 15.75; measure
mpu_t              = 1.6;   // PROVISIONAL; MODEL says 1.14 — 1.6 kept (more stack height)
mpu_parts_h        = 2.4;   // MODEL tallest item above PCB = header pin stubs 2.41
                            //   (parts alone 1.6). Earlier provisional value was 1.2.
mpu_pins_below     = 7.6;   // MODEL header plastic + pins below the MPU PCB, if fitted
mpu_gap_above_board= 11.0;  // PROVISIONAL ESP32 PCB top -> MPU PCB bottom; photo needed
mpu_x_offset       = 0.0;   // PROVISIONAL where it is actually fixed
mpu_y_offset       = 0.0;   // PROVISIONAL

// ---------- Battery (BETAFPV BT2.0 1S 550 mAh) ----------
batt_l             = 60.0;  // PROVISIONAL measure (excluding lead)
batt_w             = 19.0;  // PROVISIONAL measure
batt_h             = 11.0;  // PROVISIONAL measure
batt_foam          = 1.0;   // DESIGN  foam/anti-slip pad between plate and battery
batt_slide         = 0.0;   // DESIGN  battery centre X; trim CG after weighing
// One strap at strap_x, through a slot in an "ear" on each side of the plate.
// The ears sit outside the board footprint, so the strap never crosses the
// plate top under the board / header pins, and lie between the arm roots.
strap_w            = 10.0;  // DESIGN  hook-and-loop or rubber strap width
strap_slot_t       = 2.4;   // DESIGN  slot width across the strap (strap thickness + play)
strap_x            = 0.0;   // DESIGN  strap centre X (must stay between the arm roots)
ear_bar            = 2.2;   // DESIGN  bar width outside the slot that the strap wraps

// ---------- Feet (separate sacrificial parts, press-fit + glue) ----------
foot_clear         = 2.5;   // DESIGN  foot bottom below battery bottom
foot_h             = batt_foam + batt_h + foot_clear; // derived: below plate underside
foot_peg_d         = 2.2;   // DESIGN  peg diameter (hole = peg + fit_tol)
foot_peg_l         = 3.5;   // DESIGN
foot_boss_d        = 5.6;   // DESIGN
foot_boss_h        = 4.0;   // DESIGN  boss height on arm (peg depth)
foot_pad_d         = 6.0;   // DESIGN
foot_radius_inset  = 9.5;   // DESIGN  boss centre this far inboard of motor axis

// ---------- Motor-driver adapters (AO3400 on SOT-23-to-DIP adapter) ----------
// User reports adapters ordered 13 Nov; size unknown.
driver_layout      = "central_bay"; // DESIGN "central_bay" (2x2 under board) | "arm_roots" | "none"
adapter_l          = 10.0;  // PROVISIONAL measure (along the arm)
adapter_w          = 7.6;   // PROVISIONAL measure
adapter_h          = 3.0;   // PROVISIONAL PCB + SOT-23 + solder; assumes no pins below
driver_pad_radius  = 24.5;  // DESIGN  arm_roots: pad centre distance along the arm
bay_gap            = 1.0;   // DESIGN  central_bay: gap between the 2x2 seats
seat_ledge         = 1.5;   // DESIGN  central_bay: ledge left under each adapter edge (window inside)
driver_pad_rim_h   = 0.8;   // DESIGN  locating rim height
driver_pad_rim_t   = 1.0;   // DESIGN
driver_tie_w       = 2.6;   // DESIGN  tie/strap slot width
driver_tie_t       = 1.2;   // DESIGN

// ---------- Quality / preview ----------
$fn = 64;
use_ref_models     = true;  // assembly view: show the converted third-party ESP32 and MPU
                            //   STEP models (reference/*.stl) instead of plain boxes

// ---------- Derived (do not edit) ----------
motor_bore      = motor_d + motor_fit_clearance;
socket_or       = motor_bore / 2 + socket_wall;
arm_angle       = atan2(motor_ay, motor_ax);
arm_len         = sqrt(motor_ax * motor_ax + motor_ay * motor_ay);
plate_l         = board_l + 2 * plate_margin;
bay_need        = (driver_layout == "central_bay") ? adapter_h + 1.0 : 0;  // drivers under board
board_bottom_z  = plate_t + max(header_below_pcb + 1.0, bay_need, 2.0) + board_float;
ped_h           = board_bottom_z - board_float;            // pedestal top z
ped_w           = header_row_pitch - header_keepout_w - 2 * fit_tol;
ped_x           = board_l / 2 - ped_inset - ped_top_w / 2;  // |x| of pedestal centre
pin_tip_z       = board_bottom_z - header_below_pcb;
board_top_z     = board_bottom_z + board_t + board_top_parts_h;
mpu_bottom_z    = board_bottom_z + board_t + mpu_gap_above_board;
mpu_top_z       = mpu_bottom_z + mpu_t + mpu_parts_h;
prop_plane_z    = motor_z0 + motor_len + prop_plane_above_motor;
batt_bottom_z   = -(batt_foam + batt_h);
motor_positions = [[ motor_ax,  motor_ay], [ motor_ax, -motor_ay],
                   [-motor_ax,  motor_ay], [-motor_ax, -motor_ay]];
