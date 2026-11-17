// Kubit motor-fit coupon — print this FIRST, in the frame material.
// Seven short sockets identical to the frame socket (same wall, stop lip and
// wire notch) with bores motor_d + {-0.2 ... +0.4} mm. The raised number on
// each tab is the bore offset in tenths of a millimetre (e.g. "+1" = motor_d + 0.1).
// Pick the socket where the motor slides in with firm finger pressure, holds
// when shaken, and the can is not visibly squeezed; then set
// motor_fit_clearance in params.scad to that offset and rebuild.
include <params.scad>

offsets   = [-0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4];
coupon_h  = socket_h;                 // same grip length as the frame
pitch     = motor_d + 2 * socket_wall + 4;
tab_l     = 7;

module coupon_socket(bore) {
    or_ = bore / 2 + socket_wall;
    difference() {
        union() {
            cylinder(r = or_, h = coupon_h);
            translate([-3.5, 0, 0]) cube([7, or_ + tab_l, 1.2]);   // label tab (wider than the text)
        }
        translate([0, 0, stop_lip_t]) cylinder(d = bore, h = coupon_h);
        translate([0, 0, -1]) cylinder(d = bore - 2 * stop_lip_w, h = coupon_h + 2);
        translate([-wire_notch_w / 2, -or_ - 1, -1]) cube([wire_notch_w, or_ + 1, wire_notch_h + 1]);
    }
}
function lbl(o) = let(t = round(o * 10)) t > 0 ? str("+", t) : str(t);

for (i = [0 : len(offsets) - 1]) {
    o = offsets[i];
    translate([i * pitch, 0, 0]) {
        coupon_socket(motor_d + o);
        translate([0, motor_d / 2 + socket_wall + tab_l - 3.2, 1.2])
            linear_extrude(0.6) text(lbl(o), size = 2.8, halign = "center",
                                    valign = "center", font = "Liberation Sans:style=Bold");
    }
}
// spine joining the tabs so the coupon is one piece
translate([0, motor_d / 2 + socket_wall + tab_l - 1, 0])
    cube([(len(offsets) - 1) * pitch, 2, 1.2]);
