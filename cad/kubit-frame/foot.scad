// Kubit landing foot — sacrificial, print 4 (+ spares). Printed standing on
// its pad, no supports (the flange underside is a 45-degree cone).
// Push the peg up into the boss on each arm and add a drop of CA glue if loose.
// Length is derived from the battery height so the battery never touches
// the ground (foot_h = batt_foam + batt_h + foot_clear).
include <params.scad>

flange_d = foot_boss_d;
flange_t = 1.2;
leg_top_d = 3.6;

module foot() {
    // pad
    cylinder(d = foot_pad_d, h = 0.8);
    // tapered leg
    translate([0, 0, 0.8]) cylinder(d1 = foot_pad_d - 1.2, d2 = leg_top_d, h = foot_h - 0.8 - flange_t);
    // 45-degree flange underside, then flat flange that bears on the arm underside
    translate([0, 0, foot_h - flange_t - (flange_d - leg_top_d) / 2])
        cylinder(d1 = leg_top_d, d2 = flange_d, h = (flange_d - leg_top_d) / 2);
    translate([0, 0, foot_h - flange_t]) cylinder(d = flange_d, h = flange_t);
    // peg (hole in boss is foot_peg_d + fit_tol)
    translate([0, 0, foot_h]) cylinder(d = foot_peg_d, h = foot_peg_l - 0.3);
    translate([0, 0, foot_h + foot_peg_l - 0.3]) cylinder(d1 = foot_peg_d, d2 = foot_peg_d - 0.6, h = 0.3);
}
foot();
