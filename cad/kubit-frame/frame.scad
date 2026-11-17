// Kubit micro-quadcopter frame — unibody X (concept A)
// PRELIMINARY, NOT RELEASED: built on PROVISIONAL dimensions (see params.scad).
// Printed plate-down, no supports. Feet are separate parts (foot.scad).
//
// Render choices (override with openscad -D):
//   part = "frame"     printable frame only (default)
//   part = "assembly"  frame + ghost components for visual checks
//   part = "echo"      only echo derived values for tools/check.py
include <params.scad>

part = "frame";
eps  = 0.01;   // overlap so stacked features fuse into one solid

// ---------------------------------------------------------------- helpers
module rrect(l, w, r, h) {               // rounded rectangle, centred in XY
    r2 = min(r, l / 2 - 0.01, w / 2 - 0.01);
    linear_extrude(h)
        offset(r = r2) square([l - 2 * r2, w - 2 * r2], center = true);
}
module at_motors() { for (p = motor_positions) translate([p[0], p[1], 0]) children(); }
// place children along each arm: local +X points from origin to the motor
module along_arms() {
    for (p = motor_positions) rotate([0, 0, atan2(p[1], p[0])]) children();
}

// ---------------------------------------------------------------- derived layout
strap_y  = plate_w / 2 + 0.6 + strap_slot_t / 2;             // slot centre, outside the board
ear_out  = strap_y + strap_slot_t / 2 + ear_bar;               // ear outer edge |y|
ear_l    = strap_w + 1 + 2 * 2.4;                              // ear length along X
bay_cx   = adapter_l / 2 + bay_gap / 2 + driver_pad_rim_t;   // central bay seat centres
bay_cy   = adapter_w / 2 + bay_gap / 2 + driver_pad_rim_t;
rib_r0   = (board_w / 2 + 0.8) / sin(abs(arm_angle));          // rib starts outside board
pad_r_in = driver_pad_radius - adapter_l / 2 - driver_pad_rim_t;
pad_r_out= driver_pad_radius + adapter_l / 2 + driver_pad_rim_t;
foot_r   = (driver_layout == "arm_roots")
           ? arm_len + socket_or + foot_boss_d / 2 - 0.6        // outboard of socket
           : arm_len - foot_radius_inset;                       // inboard, on the arm
foot_hole_d = foot_peg_d + fit_tol;
socket_r_in = arm_len - socket_or;                              // socket inner face radius

// ---------------------------------------------------------------- motor socket
module motor_socket_solid() {
    cylinder(r = socket_or, h = socket_h);
}
module motor_socket_cut() {
    // through bore, leaving the stop lip at the bottom
    translate([0, 0, stop_lip_t]) cylinder(d = motor_bore, h = socket_h + 1);
    translate([0, 0, -1]) cylinder(d = motor_bore - 2 * stop_lip_w, h = socket_h + 2);
}
module motor_wire_notch() {     // in local arm coords; motor at +X = arm_len
    translate([arm_len, 0, 0]) rotate([0, 0, wire_notch_angle])
        translate([-socket_or - 1, -wire_notch_w / 2, -1])
            cube([socket_or + 1, wire_notch_w, wire_notch_h + 1]);
}
module motor_slit() {
    if (socket_slit)
        translate([arm_len, -socket_slit_w / 2, stop_lip_t])
            cube([socket_or + 1, socket_slit_w, socket_h]);
}

// ---------------------------------------------------------------- arm
module arm_strip() {             // local coords
    r_wide = (driver_layout == "arm_roots") ? pad_r_out : rib_r0;
    hull() {
        translate([0, -arm_w_root / 2, 0]) cube([0.01, arm_w_root, arm_t]);
        translate([r_wide, -arm_w_root / 2, 0]) cube([0.01, arm_w_root, arm_t]);
    }
    hull() {
        translate([r_wide - arm_root_fillet, -arm_w_root / 2, 0])
            cube([0.01, arm_w_root, arm_t]);
        translate([arm_len, 0, 0]) cylinder(d = arm_w_tip, h = arm_t);
    }
}
module arm_rib() {               // vertical web, also gussets into the socket
    r0 = (driver_layout == "arm_roots") ? pad_r_out : rib_r0;
    r1 = arm_len;                // runs into the socket wall (bore is cut later)
    if (r1 > r0)
        translate([r0, -arm_web_t / 2, 0]) cube([r1 - r0, arm_web_t, arm_t + arm_web_h]);
}
module foot_boss_solid() {
    translate([foot_r, 0, 0]) cylinder(d = foot_boss_d, h = foot_boss_h);
    if (driver_layout == "arm_roots")   // bridge from socket to outboard boss
        hull() {
            translate([arm_len, 0, 0]) cylinder(d = arm_w_tip, h = arm_t);
            translate([foot_r, 0, 0]) cylinder(d = foot_boss_d, h = arm_t);
        }
}
module foot_boss_cut() {
    translate([foot_r, 0, -1]) cylinder(d = foot_hole_d, h = foot_boss_h + 2, $fn = 32);
}

// ---------------------------------------------------------------- driver seats
module seat_rim(l, w) {          // locating rim around one adapter, on top of z0
    difference() {
        rrect(l + 2 * (driver_pad_rim_t + fit_tol), w + 2 * (driver_pad_rim_t + fit_tol),
              1, driver_pad_rim_h);
        translate([0, 0, -1]) rrect(l + 2 * fit_tol, w + 2 * fit_tol, 0.5, driver_pad_rim_h + 2);
    }
}
module seat_tie_slots(l) {       // two slots through the floor, at the seat ends
    for (s = [-1, 1])
        translate([s * (l / 2 + fit_tol + driver_pad_rim_t + driver_tie_t / 2 + 0.6), 0, -1])
            cube([driver_tie_t, driver_tie_w, 10], center = true);
}
function bay_centres() = [for (sx = [-1, 1], sy = [-1, 1]) [sx * bay_cx, sy * bay_cy]];
module driver_seats_solid() {
    if (driver_layout == "central_bay")
        for (c = bay_centres()) translate([c[0], c[1], plate_t - eps]) seat_rim(adapter_l, adapter_w);
    if (driver_layout == "arm_roots")
        along_arms() translate([driver_pad_radius, 0, arm_t - eps]) seat_rim(adapter_l, adapter_w);
}
bay_tie_x = bay_cx + adapter_l / 2 + fit_tol + driver_pad_rim_t + driver_tie_t / 2 + 0.8;
function bay_floor_l() = 2 * bay_tie_x + driver_tie_t + 4;
function bay_floor_w() = 2 * bay_cy + adapter_w + 2 * (driver_pad_rim_t + fit_tol) + 2;

// ---------------------------------------------------------------- centre plate
module plate_keep_regions() {    // areas that must stay solid (2D)
    for (s = [-1, 1]) translate([board_x_offset + s * ped_x, 0])
        square([ped_top_w + 2, ped_w + 2], center = true);
    if (driver_layout == "central_bay")
        square([bay_floor_l(), bay_floor_w()], center = true);
    // end-stop tab footprint
    translate([board_x_offset - usb_end * (board_l / 2 + end_stop_gap + end_stop_t / 2), 0])
        square([end_stop_t + 2, end_stop_w + 2], center = true);
}
module centre_plate() {
    difference() {
        translate([board_x_offset, 0, 0]) rrect(plate_l, plate_w, plate_corner_r, plate_t);
        if (lightening)
            translate([0, 0, -1]) linear_extrude(plate_t + 2)
                offset(r = 1) offset(delta = -1)            // round window corners
                difference() {
                    translate([board_x_offset, 0])
                        square([plate_l - 2 * plate_rim, plate_w - 2 * plate_rim], center = true);
                    plate_keep_regions();
                }
    }
}

module strap_ears() {             // side tabs carrying the strap slots
    for (s = [-1, 1])
        hull() {
            translate([strap_x - ear_l / 2, s > 0 ? plate_w / 2 - 2 : -(plate_w / 2 - 2) - 0.5, 0])
                cube([ear_l, 0.5, plate_t]);
            translate([strap_x, s * (ear_out - 1.5), 0])
                linear_extrude(plate_t) offset(r = 1.5) square([ear_l - 3, 0.01], center = true);
        }
}
module strap_slots(grow = 0) {     // grow < 0 gives the probe box used by check.py
    for (s = [-1, 1])
        translate([strap_x, s * strap_y, plate_t / 2])
            cube([strap_w + 1 + 2 * grow, strap_slot_t + 2 * grow, plate_t + 2 + 2 * grow], center = true);
}

// ---------------------------------------------------------------- board cradle
module pedestal() {              // transverse wall + 45-degree flange, centred on x=0
    ch = (ped_top_w - ped_wall) / 2;                 // chamfer run = rise at 45 deg
    translate([0, 0, plate_t]) {
        translate([-ped_wall / 2, -ped_w / 2, -eps]) cube([ped_wall, ped_w, ped_h - plate_t + eps]);
        hull() {
            translate([-ped_wall / 2, -ped_w / 2, ped_h - plate_t - ch - 0.6])
                cube([ped_wall, ped_w, 0.01]);
            translate([-ped_top_w / 2, -ped_w / 2, ped_h - plate_t - 0.6])
                cube([ped_top_w, ped_w, 0.6]);
        }
    }
}
module board_cradle() {
    for (s = [-1, 1]) translate([board_x_offset + s * ped_x, 0, 0]) pedestal();
    // end stop at the non-USB end (USB end left open)
    translate([board_x_offset - usb_end * (board_l / 2 + end_stop_gap + end_stop_t / 2), 0, 0])
        translate([-end_stop_t / 2, -end_stop_w / 2, 0])
            cube([end_stop_t, end_stop_w, board_bottom_z + end_stop_h]);
}

// ---------------------------------------------------------------- frame
module frame() {
    difference() {
        union() {
            centre_plate();
            strap_ears();
            along_arms() { arm_strip(); arm_rib(); foot_boss_solid(); }
            at_motors() motor_socket_solid();
            board_cradle();
            driver_seats_solid();
        }
        at_motors() motor_socket_cut();
        strap_slots();                         // cut after the arms so nothing refills them
        along_arms() { motor_wire_notch(); motor_slit(); foot_boss_cut(); }
        if (driver_layout == "central_bay")   // weight-saving window inside each seat
            for (c = bay_centres()) translate([c[0], c[1], 0])
                cube([adapter_l - 2 * seat_ledge, adapter_w - 2 * seat_ledge, 10], center = true);
        if (driver_layout == "central_bay")   // one tie per row of two seats, outer-end slots
            for (sx = [-1, 1], sy = [-1, 1])
                translate([sx * bay_tie_x, sy * bay_cy, plate_t / 2])
                    cube([driver_tie_t, driver_tie_w, plate_t + 2 + 2 * driver_pad_rim_h], center = true);
        if (driver_layout == "arm_roots")
            along_arms() translate([driver_pad_radius, 0, 0]) seat_tie_slots(adapter_l);
    }
}

// ---------------------------------------------------------------- ghosts (assembly only)
module ghost_parts() {
    // motors
    color("silver") at_motors() translate([0, 0, motor_z0 + stop_lip_t])
        cylinder(d = motor_d, h = motor_len);
    // prop discs
    color([0.2, 0.4, 1.0, 0.25]) at_motors() translate([0, 0, prop_plane_z - 0.5])
        cylinder(d = prop_d, h = 1);
    // ESP32 board, top parts, header pins
    if (use_ref_models) {
        // third-party STEP model converted by tools/step_to_ref.py (USB at -X)
        color("darkgreen") translate([board_x_offset, 0, board_bottom_z])
            mirror([usb_end > 0 ? 1 : 0, 0, 0]) import("reference/esp32_38pin_ref.stl");
    } else translate([board_x_offset, 0, 0]) {
        color("darkgreen") translate([0, 0, board_bottom_z]) rrect(board_l, board_w, 1, board_t);
        color("gray") translate([0, 0, board_bottom_z + board_t])
            rrect(board_l * 0.6, board_w * 0.65, 0.5, board_top_parts_h);
        color("gold") translate([usb_end * (board_l / 2 - 3), 0, board_bottom_z + board_t])
            rrect(7, 8, 0.5, 3);
        if (header_below_pcb > 0)
            color("black") for (s = [-1, 1])
                translate([0, s * header_row_pitch / 2, pin_tip_z])
                    rrect(board_l - 2, 2.5, 0.2, header_below_pcb);
    }
    // MPU
    color("royalblue") translate([mpu_x_offset, mpu_y_offset, mpu_bottom_z])
        if (use_ref_models) import("reference/mpu6050_ref.stl");
        else rrect(mpu_l, mpu_w, 1, mpu_t + mpu_parts_h);
    // battery
    color("orange") translate([batt_slide, 0, batt_bottom_z]) rrect(batt_l, batt_w, 2, batt_h);
    // feet
    color("dimgray") along_arms() translate([foot_r, 0, 0]) rotate([180, 0, 0]) foot_ghost();
    // driver adapters
    color("purple") {
        if (driver_layout == "central_bay")
            for (c = bay_centres()) translate([c[0], c[1], plate_t]) rrect(adapter_l, adapter_w, 0.3, adapter_h);
        if (driver_layout == "arm_roots")
            along_arms() translate([driver_pad_radius, 0, arm_t]) rrect(adapter_l, adapter_w, 0.3, adapter_h);
    }
}
module foot_ghost() { cylinder(d1 = 3.6, d2 = foot_pad_d, h = foot_h); }

// ---------------------------------------------------------------- echo for checks
module echo_values() {
    echo(str("KV|motor_bore|", motor_bore));
    echo(str("KV|socket_or|", socket_or));
    echo(str("KV|socket_h|", socket_h));
    echo(str("KV|socket_wall|", socket_wall));
    echo(str("KV|motor_ax|", motor_ax));
    echo(str("KV|motor_ay|", motor_ay));
    echo(str("KV|arm_len|", arm_len));
    echo(str("KV|arm_t|", arm_t));
    echo(str("KV|arm_w_tip|", arm_w_tip));
    echo(str("KV|arm_web_t|", arm_web_t));
    echo(str("KV|arm_top_z|", arm_t + arm_web_h));
    echo(str("KV|prop_d|", prop_d));
    echo(str("KV|tip_gap|", tip_gap));
    echo(str("KV|prop_plane_z|", prop_plane_z));
    echo(str("KV|prop_vclear_min|", prop_vclear_min));
    echo(str("KV|board_l|", board_l));
    echo(str("KV|board_w|", board_w));
    echo(str("KV|board_x_offset|", board_x_offset));
    echo(str("KV|board_bottom_z|", board_bottom_z));
    echo(str("KV|board_top_z|", board_top_z));
    echo(str("KV|header_below_pcb|", header_below_pcb));
    echo(str("KV|header_row_pitch|", header_row_pitch));
    echo(str("KV|pin_tip_z|", pin_tip_z));
    echo(str("KV|ped_w|", ped_w));
    echo(str("KV|mpu_l|", mpu_l));
    echo(str("KV|mpu_w|", mpu_w));
    echo(str("KV|mpu_x_offset|", mpu_x_offset));
    echo(str("KV|mpu_y_offset|", mpu_y_offset));
    echo(str("KV|mpu_top_z|", mpu_top_z));
    echo(str("KV|socket_top_z|", socket_h));
    echo(str("KV|batt_l|", batt_l));
    echo(str("KV|batt_w|", batt_w));
    echo(str("KV|batt_slide|", batt_slide));
    echo(str("KV|batt_bottom_z|", batt_bottom_z));
    echo(str("KV|foot_h|", foot_h));
    echo(str("KV|foot_r|", foot_r));
    echo(str("KV|arm_angle|", arm_angle));
    echo(str("KV|plate_l|", plate_l));
    echo(str("KV|plate_w|", plate_w));
    echo(str("KV|plate_t|", plate_t));
    echo(str("KV|strap_y|", strap_y));
    echo(str("KV|strap_x|", strap_x));
    echo(str("KV|strap_w|", strap_w));
    echo(str("KV|ear_out|", ear_out));
    echo(str("KV|strap_slot_t|", strap_slot_t));
    echo(str("KV|driver_layout|", driver_layout));
    echo(str("KV|adapter_l|", adapter_l));
    echo(str("KV|adapter_w|", adapter_w));
    echo(str("KV|adapter_h|", adapter_h));
    echo(str("KV|driver_pad_radius|", driver_pad_radius));
    echo(str("KV|bay_cx|", bay_cx));
    echo(str("KV|bay_cy|", bay_cy));
    echo(str("KV|pad_r_out|", pad_r_out));
    echo(str("KV|socket_r_in|", socket_r_in));
    echo(str("KV|nozzle|", nozzle));
    echo(str("KV|usb_end|", usb_end));
    echo(str("KV|usb_plug_w|", usb_plug_w));
}

// openings that must stay clear: check.py renders this and expects it empty
module opening_probes() {
    strap_slots(-0.15);
    along_arms() translate([foot_r, 0, -0.5]) cylinder(d = foot_hole_d - 0.3, h = foot_boss_h + 1, $fn = 16);
}
if (part == "frame")    frame();
if (part == "probe")    intersection() { frame(); opening_probes(); }
if (part == "assembly") { color("white") frame(); ghost_parts(); }
if (part == "echo")     { echo_values(); cube(0.01); }
