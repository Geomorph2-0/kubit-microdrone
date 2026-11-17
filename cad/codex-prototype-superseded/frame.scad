/* Kubit micro-quadcopter — UNVERIFIED PROTOTYPE, millimetres.
 * +X right, +Y antenna/front, +Z up. USB is at -Y.
 * Model-derived dimensions are identified in README.md. All print fits,
 * motor seating, blade heights and auxiliary envelopes are provisional.
 * Reference geometry is never included in printable-part selectors.
 */

/* [Output] */
part = "assembly"; // [assembly,frame,spacers,legs,coupon,metrics,collision]
preset = "test"; // [test,final]
show_components = true;
show_propellers = true;
show_auxiliary = true;
collision_target = "electronics"; // [electronics,battery,motors,rotors,straps,all]
$fn = 64;

/* [Frame] */
motor_spacing = 60; // Adjacent motor-centre spacing, NOT diagonal wheelbase
platform_length = 60;
platform_width = 32;
arm_width = 4;
arm_thickness = 3;
rail_width = 4.5;
root_width = 8;
nozzle_diameter = 0.4;

/* [Motor socket - all fits provisional] */
motor_diameter = 8.5;
motor_length = 20;
motor_diametral_clearance = 0.2;
socket_wall = 1.2;
socket_engagement = 8;
socket_slot = 1;
motor_seat_z = 3;
seat_thickness = 1.2;
terminal_opening_diameter = 7;
band_ridge = 0.4;
wire_channel_width = 1.6;
wire_channel_depth = 0.8;
wire_eye_diameter = 1.8;

/* [Propeller envelope - installed height unmeasured] */
propeller_diameter = 45;
propeller_tip_gap = 3;
blade_low_above_can = 1;
blade_sweep_thickness = 2;
vertical_clearance = 2; // Extra allowance for flex/tolerances
wiring_above_stack = 2;

/* [ESP32 and IMU - STEP-derived except stated allowances] */
board_length = 55;
board_width = 28;
board_thickness = 1.5;
board_hole_x = 25;
board_hole_y = 52;
board_hole_diameter = 2.25;
header_projection = 5.5;
final_solder_projection = 1.2;
spacer_test_height = 7.5;
spacer_final_height = 2.5;
spacer_outer_diameter = 4.8;
mount_hole_diameter = 2.3; // M2 trial clearance; coupon before hardware selection
shield_top_from_board_bottom = 4.6;
shield_length = 17.1;
shield_width = 15.5;
shield_y = 11.723713351;
imu_length = 21.1074;
imu_width = 15.748;
imu_height = 2.743;
imu_board_thickness = 1.143;
imu_spacer = 1;
imu_offset_x = 0;
imu_offset_y = 0;
imu_rotation = 0; // Zero: former header edge -X (left), viewed with USB at bottom

/* [Battery and provisional power electronics] */
battery_length = 69.5; // Manufacturer nominal; not a physical measurement
battery_width = 16.2;
battery_height = 6.5;
battery_padding = 1.2;
battery_offset_x = 0;
battery_offset_y = 0;
battery_adjust_x = 1;
battery_adjust_y = 6;
strap_width = 4;
strap_thickness = 0.8;
strap_slot_length = 5.2;
strap_slot_width = 1.8;
strap_y = 20;
// Generic space reservations, NOT claimed dimensions of MT3608/driver/BMS.
aux_right = [16,32,8];
aux_left = [16,32,8];
aux_x = 18;
aux_top_z = -1;
landing_height = 12;
landing_diameter = 5.6;

/* [Hidden] */
eps = 0.02;
bore = motor_diameter + motor_diametral_clearance;
socket_od = bore + 2*socket_wall;
socket_top = motor_seat_z + socket_engagement;
spacer_height = preset == "test" ? spacer_test_height : spacer_final_height;
board_z = arm_thickness + spacer_height;
pin_projection = preset == "test" ? header_projection : final_solder_projection;
imu_bottom = board_z + shield_top_from_board_bottom + imu_spacer;
stack_top = imu_bottom + imu_height;
blade_low = motor_seat_z + motor_length + blade_low_above_can;
motor_points = [for (x=[-1,1],y=[-1,1]) [x*motor_spacing/2,y*motor_spacing/2]];
mount_points = [for (x=[-1,1],y=[-1,1]) [x*board_hole_x/2,y*board_hole_y/2]];
root_x = platform_width/2 - rail_width/2;
root_y = platform_length/2 - 10;
function mix2(a,b,t) = a*(1-t)+b*t;
function root_for(p) = [sign(p[0])*root_x,sign(p[1])*root_y];
function angle_to(a,b) = atan2(b[1]-a[1],b[0]-a[0]);

module constraints() {
    assert(preset == "test" || preset == "final", "Unknown assembly preset");
    assert(motor_spacing >= propeller_diameter + propeller_tip_gap,
           "Adjacent propeller sweeps violate the configured tip gap");
    assert(socket_wall+0.000001 >= 3*nozzle_diameter, "Socket wall below three nozzle widths");
    assert(arm_thickness-wire_channel_depth >= 2,
           "Wire groove leaves less than 2 mm of arm depth");
    assert(socket_engagement > 0 && socket_engagement < motor_length,
           "Socket engagement must be positive and shorter than motor can");
    assert(motor_diametral_clearance >= 0 && socket_slot > 0,
           "Use nonnegative bore clearance and a positive socket slot");
    assert(terminal_opening_diameter < motor_diameter && terminal_opening_diameter > 0,
           "Motor seating annulus missing");
    assert(motor_seat_z >= seat_thickness && seat_thickness > 0,
           "Motor seat must remain above the print bed");
    assert(motor_seat_z >= arm_thickness, "Arm union would enter the motor seating volume");
    assert(socket_top < blade_low-vertical_clearance, "Socket reaches blade envelope");
    assert(board_z-pin_projection >= arm_thickness+strap_thickness+0.4,
           "Pins or solder allowance interfere with deck/straps");
    assert(stack_top+wiring_above_stack+vertical_clearance <= blade_low,
           "Electronics stack plus wiring/flex allowance reaches the blades");
    assert(platform_width >= board_width && platform_length >= board_length,
           "Platform cannot support the board");
    assert(board_hole_x+spacer_outer_diameter <= platform_width &&
           board_hole_y+spacer_outer_diameter <= platform_length,
           "Board supports overhang platform");
    assert(mount_hole_diameter < spacer_outer_diameter-2*nozzle_diameter,
           "Spacer wall too thin");
    assert(abs(battery_offset_x)<=battery_adjust_x && abs(battery_offset_y)<=battery_adjust_y,
           "Battery adjustment outside allowed range");
    assert(battery_padding+battery_height+2 <= landing_height,
           "Battery has less than 2 mm nominal ground clearance");
    assert(max(aux_left[2],aux_right[2])-aux_top_z+2 <= landing_height,
           "Auxiliary bay has less than 2 mm nominal ground clearance");
    assert(battery_width/2+battery_adjust_x+0.5 <= board_hole_x/2-landing_diameter/2,
           "Battery adjustment reaches landing legs");
    assert(battery_width/2+battery_adjust_x+0.5 <= aux_x-max(aux_left[0],aux_right[0])/2,
           "Battery adjustment reaches auxiliary bays");
    assert(strap_slot_width+2.4 <= rail_width && strap_slot_length > strap_width,
           "Strap slots leave inadequate rail ligaments");
    assert(max(aux_left[1],aux_right[1])/2+strap_width/2+1 <= strap_y,
           "Auxiliary bay reaches battery strap path");
    assert(strap_y+strap_slot_length/2+mount_hole_diameter/2+1 <= board_hole_y/2,
           "Strap slot too close to PCB mounting hole");
    assert(battery_length/2-battery_adjust_y >= strap_y+strap_width/2,
           "Battery can slide beyond a retaining strap");
    children();
}

module rounded_rectangle(w,l,r) {
    hull() for(x=[-1,1],y=[-1,1]) translate([x*(w/2-r),y*(l/2-r)]) circle(r=r);
}
module bar2d(a,b,wa,wb) {
    hull() { translate(a) circle(d=wa); translate(b) circle(d=wb); }
}
module central_platform() {
    linear_extrude(arm_thickness) union() {
        difference() {
            rounded_rectangle(platform_width,platform_length,3);
            rounded_rectangle(platform_width-2*rail_width,platform_length-2*rail_width,2);
        }
        // Two battery-support crossbars; most of the PCB underside remains open.
        for(y=[-strap_y,strap_y]) translate([0,y]) square([platform_width,3],center=true);
        for(p=mount_points) translate(p) circle(d=spacer_outer_diameter+1.2);
    }
}
module arm(p) {
    r=root_for(p);
    linear_extrude(arm_thickness) union() {
        bar2d(r,mix2(r,p,0.35),root_width,arm_width);
        bar2d(mix2(r,p,0.2),p,arm_width,arm_width);
        bar2d(mix2(r,p,0.78),p,arm_width,socket_od-1.2);
        // Separate eyelet avoids drilling through the main 4 mm beam.
        translate(mix2(r,p,0.55)) rotate(angle_to(r,p)) translate([0,arm_width/2+1])
            difference() { circle(d=4.4); circle(d=wire_eye_diameter); }
    }
}
module motor_socket(clearance=motor_diametral_clearance) {
    id=motor_diameter+clearance;
    od=id+2*socket_wall;
    difference() {
        union() {
            cylinder(h=socket_top,d=od);
            // Sloped bands locate a light external tie without cutting into the wall.
            for(z=[motor_seat_z+1,motor_seat_z+4.6]) translate([0,0,z])
                cylinder(h=0.6,d1=od+2*band_ridge,d2=od);
        }
        translate([0,0,motor_seat_z]) cylinder(h=socket_engagement+eps,d=id);
        translate([0,0,-eps]) cylinder(h=motor_seat_z+2*eps,d=terminal_opening_diameter);
        // Taper beneath the seating lip grows it gradually rather than printing
        // an abrupt inward ledge; the upper seat retains its full thickness.
        translate([0,0,-eps]) cylinder(h=motor_seat_z-seat_thickness+eps,
                                      d1=id,d2=terminal_opening_diameter);
        translate([0,-socket_slot/2,-eps]) cube([od,socket_slot,socket_top+2*eps]);
    }
}
module frame() {
    difference() {
        union() {
            central_platform();
            for(p=motor_points) {
                arm(p);
                translate([p[0],p[1],0]) rotate([0,0,atan2(p[1],p[0])]) motor_socket();
            }
        }
        for(p=mount_points) translate([p[0],p[1],-eps])
            cylinder(h=arm_thickness+2*eps,d=mount_hole_diameter);
        // Clear the arm/socket UNION too, so no arm material plugs terminal access.
        for(p=motor_points) translate([p[0],p[1],-eps])
            cylinder(h=motor_seat_z+eps,d=terminal_opening_diameter);
        for(p=motor_points) translate([p[0],p[1],-eps])
            cylinder(h=motor_seat_z-seat_thickness+eps,d1=bore,d2=terminal_opening_diameter);
        for(x=[-root_x,root_x],y=[-strap_y,strap_y])
            translate([x-strap_slot_width/2,y-strap_slot_length/2,-eps])
                cube([strap_slot_width,strap_slot_length,arm_thickness+2*eps]);
        for(p=motor_points) {
            r=root_for(p); a=mix2(r,p,0.32); b=mix2(r,p,0.9);
            translate([0,0,-eps]) linear_extrude(wire_channel_depth+eps)
                bar2d(a,b,wire_channel_width,wire_channel_width);
        }
    }
}
module spacer(h=spacer_height) {
    difference() { cylinder(h=h,d=spacer_outer_diameter);
        translate([0,0,-eps]) cylinder(h=h+2*eps,d=mount_hole_diameter); }
}
module landing_leg() {
    difference() { cylinder(h=landing_height,d=landing_diameter);
        translate([0,0,-eps]) cylinder(h=landing_height+2*eps,d=mount_hole_diameter); }
}
module spacers(assembled=false) {
    for(i=[0:3]) translate(assembled ? [mount_points[i][0],mount_points[i][1],arm_thickness]
        : [(i%2)*9,floor(i/2)*9,0]) spacer();
}
module legs(assembled=false) {
    for(i=[0:3]) translate(assembled ? [mount_points[i][0],mount_points[i][1],-landing_height]
        : [(i%2)*10,floor(i/2)*10,0]) landing_leg();
}
module coupon() {
    // Left to right: +0.10, +0.20, +0.30, +0.40 mm DIAMETRAL allowance.
    // Matching seating lips, slots and band ridges. Raised tick count identifies bore.
    difference() {
        union() {
            translate([-8,-12,0]) cube([64,6,1.2]);
            for(i=[0:3]) {
                translate([i*16,0,0]) motor_socket(0.1*(i+1));
                translate([i*16-2,-9,0]) cube([4,6,1.2]);
                for(t=[0:i]) translate([i*16-2.4+t*1.5,-10.7,1.2]) cube([0.7,2,0.4]);
            }
        }
        // M2 clearance sample, safely separate from motor fit specimens.
        translate([-5,-9,-eps]) cylinder(h=1.2+2*eps,d=mount_hole_diameter);
    }
}
module box(size,center_xy=[0,0],bottom=0) {
    translate([center_xy[0]-size[0]/2,center_xy[1]-size[1]/2,bottom]) cube(size);
}
module pcb() {
    difference() {
        box([board_width,board_length,board_thickness],[0,0],board_z);
        for(p=mount_points) translate([p[0],p[1],board_z-eps])
            cylinder(h=board_thickness+2*eps,d=board_hole_diameter);
    }
}
module electronics_envelope() {
    box([board_width,board_length,shield_top_from_board_bottom+wiring_above_stack],
        [0,0],board_z);
    translate([imu_offset_x,shield_y+imu_offset_y,imu_bottom]) rotate([0,0,imu_rotation])
        box([imu_width,imu_length,imu_height+wiring_above_stack]);
    if(preset=="test") for(x=[-13,13]) box([1.2,46,header_projection],[x,0],board_z-header_projection);
    else box([board_width,board_length,final_solder_projection],[0,0],board_z-final_solder_projection);
}
module auxiliary_envelopes() {
    box(aux_left,[-aux_x,0],aux_top_z-aux_left[2]);
    box(aux_right,[aux_x,0],aux_top_z-aux_right[2]);
}
module battery(offset=[battery_offset_x,battery_offset_y]) {
    box([battery_width,battery_length,battery_height],offset,
        -battery_padding-battery_height);
}
module motors(exclude_seat_contact=false) {
    // The flat seat is an intentional contact surface, not a solid penetration.
    // Collision probes omit only its bottom 0.001 mm; radial dimensions stay exact.
    lift=exclude_seat_contact ? 0.001 : 0;
    for(p=motor_points) translate([p[0],p[1],motor_seat_z+lift])
        cylinder(h=motor_length-lift,d=motor_diameter);
}
module propeller_sweeps(expansion=0) {
    for(p=motor_points) translate([p[0],p[1],blade_low-expansion])
        cylinder(h=blade_sweep_thickness+2*expansion,d=propeller_diameter+2*expansion);
}
module straps() {
    for(y=[-strap_y,strap_y]) difference() {
        box([2*root_x,strap_width,arm_thickness+strap_thickness+battery_padding+battery_height+strap_thickness],
            [0,y],-battery_padding-battery_height-strap_thickness);
        box([2*root_x-2*strap_thickness,strap_width+eps,arm_thickness+battery_padding+battery_height],
            [0,y],-battery_padding-battery_height);
    }
}
module assembly() {
    color("DarkSlateGray") frame();
    color("DarkOrange") spacers(true);
    color("DarkSlateGray") legs(true);
    if(show_components) {
        color("ForestGreen") pcb();
        color("Silver") box([shield_width,shield_length,shield_top_from_board_bottom-board_thickness],
            [0,shield_y],board_z+board_thickness);
        color("SteelBlue") translate([imu_offset_x,shield_y+imu_offset_y,imu_bottom])
            rotate([0,0,imu_rotation]) box([imu_width,imu_length,imu_board_thickness]);
        color("Black") box([5.4,5.4,0.9],[imu_offset_x,shield_y+imu_offset_y],imu_bottom+imu_board_thickness);
        color("Gray") box([7.56,5.48,3.03],[0,-25.24],board_z+1.038);
        if(preset=="test") color("Goldenrod") for(x=[-13,13],y=[-22.5:2.5:22.5])
            box([0.6,0.6,header_projection],[x,y],board_z-header_projection);
        color("Silver") motors();
        color("Firebrick") battery();
        color("Black") straps();
        if(show_auxiliary) color([0.9,0.55,0.15,0.45]) auxiliary_envelopes();
    }
    if(show_propellers) color([0.1,0.65,0.9,0.2]) propeller_sweeps();
}
module collision() {
    if(collision_target=="electronics") intersection() {
        propeller_sweeps(vertical_clearance);
        union() { frame(); electronics_envelope(); auxiliary_envelopes(); }
    }
    if(collision_target=="battery") intersection() {
        battery(); union() { frame(); legs(true); auxiliary_envelopes(); motors(); }
    }
    if(collision_target=="motors") intersection() { frame(); motors(true); }
    if(collision_target=="rotors") intersection() { propeller_sweeps(); battery(); }
    if(collision_target=="straps") intersection() { straps(); auxiliary_envelopes(); }
    // Batch checks share CGAL's cached frame geometry in a single process.
    if(collision_target=="all") union() {
        intersection() {
            propeller_sweeps(vertical_clearance);
            union() { frame(); electronics_envelope(); auxiliary_envelopes(); }
        }
        for(offset=concat([[0,0]], [for(x=[-battery_adjust_x,battery_adjust_x],
                                      y=[-battery_adjust_y,battery_adjust_y]) [x,y]]))
            intersection() {
                battery(offset);
                union() { frame(); legs(true); auxiliary_envelopes(); motors(); propeller_sweeps(); }
            }
        intersection() { frame(); motors(true); }
        intersection() { straps(); auxiliary_envelopes(); }
    }
}
module metrics() {
    echo(status="UNVERIFIED PROTOTYPE",preset=preset);
    echo(motor_spacing=motor_spacing,diagonal=motor_spacing*sqrt(2),prop_envelope=motor_spacing+propeller_diameter);
    echo(board_z=board_z,stack_top=stack_top,blade_low=blade_low,
         stack_blade_gap=blade_low-stack_top,
         remaining_after_wiring_and_flex=blade_low-stack_top-wiring_above_stack-vertical_clearance);
    echo(pin_or_solder_to_strap=board_z-pin_projection-arm_thickness-strap_thickness,
         battery_ground_gap=landing_height-battery_padding-battery_height,
         auxiliary_ground_gap=landing_height+aux_top_z-max(aux_left[2],aux_right[2]));
    // A machine-readable tuple drives analysis without duplicating defaults in Python.
    echo(DATA=[motor_spacing,propeller_diameter,arm_thickness,board_z,stack_top,blade_low,
        wiring_above_stack,vertical_clearance,battery_width,battery_length,battery_height,
        battery_padding,battery_adjust_x,battery_adjust_y,landing_height,board_hole_x,
        board_hole_y,landing_diameter,aux_x,aux_left,aux_right,aux_top_z,
        board_width,board_length,board_thickness,shield_width,shield_length,shield_y,
        shield_top_from_board_bottom,imu_width,imu_length,imu_height,imu_bottom,
        header_projection,spacer_height,motor_diameter,motor_length,motor_seat_z,
        blade_sweep_thickness,imu_rotation,imu_offset_x,imu_offset_y]);
}

constraints() {
    if(part=="assembly") assembly();
    else if(part=="frame") frame();
    else if(part=="spacers") spacers();
    else if(part=="legs") legs();
    else if(part=="coupon") coupon();
    else if(part=="metrics") metrics();
    else if(part=="collision") collision();
    else assert(false,"Unknown part selector");
}
