#!/usr/bin/env python3
"""Concept geometry, kinematic checks and vector review sheets; NOT detailed CAD.

Check: system Python with numpy/scipy. Render: Python with numpy/reportlab.
No hardware is driven. All positions are mechanical angles, not PWM commands.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import inspect
import itertools
import json
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/hardware/imu-fixture-review"
PARAMS = OUT / "parameters.json"
POSES = [("+X", -45, 90), ("-X", 45, -90), ("+Y", 45, 90),
         ("-Y", -45, -90), ("+Z", 0, 0), ("-Z", 0, 180)]
SIGNS = np.array(list(itertools.product([-1., 1.], repeat=3)))
FACES = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1],
         [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
INK, BLUE, TEAL, RED = "#173042", "#2465a8", "#087f80", "#bf533d"
CARD, MOTOR, BOARD = "#d1b48a", "#6596c6", "#3f8d74"


def rot(axis, degrees):
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    if axis == "x": return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y": return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


@dataclass
class Box:
    name: str
    group: str
    center: np.ndarray
    half: np.ndarray
    rotation: np.ndarray
    color: str
    check: bool = True

    def vertices(self):
        return (SIGNS * self.half) @ self.rotation.T + self.center


def geometry(p, a=0., b=0.):
    """Explicit box envelopes. Same geometry drives drawings and clearance checks."""
    origin = np.array([p["pitch_origin_x"], 0., p["base_thickness"] + p["pitch_height_above_base"]])
    ra, rb = rot("y", a), rot("x", b)
    roll_origin = np.array([p["roll_horn_x"], p["roll_axis_y"], 0.])
    items = []

    def box(name, group, lo, hi, color=CARD, orientation=None, check=True):
        lo, hi = np.array(lo, float), np.array(hi, float)
        center, half = (lo + hi) / 2, (hi - lo) / 2
        orient = np.eye(3) if orientation is None else orientation
        if group == "arm":
            center, orient = origin + ra @ center, ra @ orient
        elif group == "roll":
            center = origin + ra @ (roll_origin + rb @ (center - roll_origin))
            orient = ra @ rb @ orient
        items.append(Box(name, group, center, half, orient, color, check))

    z = origin[2]
    x0 = origin[0]
    box("base", "fixed", [-p["base_length"]/2, -p["base_width"]/2, 0],
        [p["base_length"]/2, p["base_width"]/2, p["base_thickness"]])
    # Closed folded pedestal; conservative solid envelope for screening.
    box("pedestal", "fixed", [x0-10, -33.5, p["base_thickness"]], [x0+20, -6.5, z-6.1])
    box("brace envelope", "fixed", [-40, -32, 3], [x0-10, -8, z-18], "#b99b71")
    # SG90 external envelope is intentionally conservative; flange/horn details provisional.
    box("SG90 case", "fixed", [x0-7, -35, z-p["sg90_case_width"]/2],
        [x0-7+p["sg90_case_length"], -6, z+p["sg90_case_width"]/2], MOTOR)
    box("SG90 tabs", "fixed", [x0-11.65, -19, z-6.1], [x0+20.65, -17, z+6.1], MOTOR)
    box("A shaft", "fixed", [x0-2, -6, z-2], [x0+2, -3, z+2], "#9faab2", check=False)
    box("A horn", "arm", [-3, -3, -12], [3, 0, 6], "#e8edf1", check=False)
    t = p["card_laminate_thickness"]
    box("arm horn plate", "arm", [-8, 0, -25], [8, 3, 12])
    box("arm channel floor", "arm", [-8, 0, -25], [27, 24, -25+t])
    box("arm channel near wall", "arm", [-8, 0, -25], [27, t, -8])
    box("arm channel far wall", "arm", [-8, 24-t, -25], [27, 24, -8])
    # Pads support the case while leaving a gap underneath the projecting ears.
    box("roll cradle rear pad", "arm", [3, 5, -25+t], [8, 19, -17])
    box("roll cradle front pad", "arm", [22, 5, -25+t], [26, 19, -17])
    y = p["roll_axis_y"]
    box("roll servo case", "arm", [0, y-p["roll_case_width"]/2, -17],
        [p["roll_case_axial_height"], y+p["roll_case_width"]/2, -17+p["roll_case_length"]], MOTOR)
    tab_z = -17 + p["roll_case_length"]/2
    box("roll servo tabs", "arm", [p["roll_tab_base_height"], y-6, tab_z-p["roll_tab_span"]/2],
        [p["roll_tab_base_height"]+2.5, y+6, tab_z+p["roll_tab_span"]/2], MOTOR)
    box("B shaft", "arm", [p["roll_case_axial_height"], y-2, -2],
        [p["roll_horn_x"], y+2, 2], "#9faab2", check=False)
    box("B horn", "roll", [p["roll_horn_x"], y-3, -12],
        [p["tray_start_x"]-t, y+3, 3], "#e8edf1", check=False)
    xs = p["tray_start_x"]
    zt = p["tray_bottom_above_roll_axis"]
    box("tray mounting tab", "roll", [xs-t, y-8, -14], [xs, y+8, zt])
    box("tray", "roll", [xs, y-p["tray_width"]/2, zt],
        [xs+p["tray_length"], y+p["tray_width"]/2, zt+p["tray_thickness"]])
    cx = xs + p["tray_length"]/2
    zb = zt+p["tray_thickness"]+p["tape_thickness"]
    box("IMU board", "roll", [cx-p["board_length"]/2, y-p["board_width"]/2, zb],
        [cx+p["board_length"]/2, y+p["board_width"]/2, zb+p["board_thickness"]],
        BOARD, rot("z", p["board_mount_yaw"]))
    box("sensor chip", "roll", [cx-2, y-2, zb+p["board_thickness"]],
        [cx+2, y+2, zb+p["board_thickness"]+p["board_component_height"]],
        "#33434a", rot("z", p["board_mount_yaw"]))
    return items, origin, roll_origin


def fingerprint(p):
    source = json.dumps(p, sort_keys=True) + repr(POSES)
    source += inspect.getsource(geometry) + inspect.getsource(rot) + inspect.getsource(check)
    return hashlib.sha256(source.encode()).hexdigest()


def check(p):
    from scipy.optimize import lsq_linear
    rows = []
    max_error = 0.
    for name, a, b in POSES:
        r = rot("y", a) @ rot("x", b) @ rot("z", p["board_mount_yaw"])
        f = r.T @ np.array([0., 0., 1.])
        expected = np.zeros(3)
        expected["XYZ".index(name[-1])] = 1 if name[0] == "+" else -1
        max_error = max(max_error, float(np.linalg.norm(f-expected)))
        assert np.allclose(f, expected, atol=1e-12), (name, f)
        rows.append(dict(face=name, pitch_deg=a, tray_roll_deg=b,
                         roll_motor_nominal_deg=p["roll_motor_nominal_center"]+b-p["tray_roll_at_motor_center"],
                         expected_fx_g=round(f[0], 12), expected_fy_g=round(f[1], 12), expected_fz_g=round(f[2], 12)))
    with (OUT/"pose_table.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    # All transitions via a=0 consist of these three one-dimensional path segments.
    step = p["path_step_deg"]
    states = [(float(a), b) for b in [-90., 90.]
              for a in np.linspace(-45, 45, math.ceil(90/step)+1)]
    states += [(0., float(b)) for b in np.linspace(-90, 180, math.ceil(270/step)+1)]
    best, best_pair, best_pose = float("inf"), None, None
    per_pair = {}
    moving_z = float("inf")
    max_pitch_radius = max_roll_radius = 0.
    for a, b in states:
        items, o, ro = geometry(p, a, b)
        for item in items:
            if item.group != "fixed":
                moving_z = min(moving_z, float(item.vertices()[:, 2].min()-p["base_thickness"]))
        for u, v in itertools.combinations([q for q in items if q.check], 2):
            if u.group == v.group: continue  # bonded subassemblies have no relative motion
            uv, vv = u.vertices(), v.vertices()
            gap = np.maximum(np.maximum(uv.min(0)-vv.max(0), vv.min(0)-uv.max(0)), 0.)
            lower = np.linalg.norm(gap)
            key = " / ".join(sorted([u.name, v.name]))
            # Skip expensive solve only if its rigorous AABB lower bound cannot improve this pair.
            if lower >= per_pair.get(key, float("inf")): continue
            m = np.column_stack([u.rotation @ np.diag(u.half), -v.rotation @ np.diag(v.half)])
            result = lsq_linear(m, v.center-u.center, bounds=(-1., 1.), method="bvls", tol=1e-10, max_iter=1000)
            assert result.success, result.message
            upper = float(np.linalg.norm(result.fun))
            if upper > 1e-9:
                normal = -result.fun / upper
                # Support-plane separation is a certified lower bound even with
                # numerical optimization error; verify agreement with the primal.
                distance = max(0., float((v.center-u.center)@normal - np.abs(m.T@normal).sum()))
                assert upper-distance < 1e-6, (u.name, v.name, upper, distance)
            else:
                distance = 0.
            per_pair[key] = distance
            if distance < best:
                best, best_pair, best_pose = distance, key, [a, b]
    # Lipschitz bound from every sampled state to its nearest sample, using maximum
    # rotation radii. Includes both moving bodies for arm/roll pairs conservatively.
    for b in np.linspace(-90,180,271):
        items, o, ro = geometry(p, 0, float(b))
        for q in items:
            if q.group != "fixed":
                d = q.vertices()-o
                max_pitch_radius = max(max_pitch_radius, float(np.linalg.norm(d[:, [0,2]], axis=1).max()))
            if q.group == "roll":
                d = q.vertices()-(o+ro)
                max_roll_radius = max(max_roll_radius, float(np.linalg.norm(d[:, [1,2]], axis=1).max()))
    # Bound between b samples in radius calculation as well.
    max_pitch_radius += max_roll_radius * math.radians(.5)
    interval_bound = 2 * max(max_pitch_radius, max_roll_radius) * math.radians(step/2)
    result = dict(status="PASS" if best-interval_bound >= p["minimum_bulk_clearance"] else "REVISE",
                  model_fingerprint=fingerprint(p),
                  scope="provisional rigid box envelopes on defined zero-pitch transition paths; not final CAD or hardware validation",
                  poses=rows, kinematic_max_vector_error=max_error, sampled_states=len(states),
                  minimum_sampled_rigid_clearance_mm=best, closest_pair=best_pair, closest_pose_deg=best_pose,
                  continuous_path_conservative_lower_bound_mm=best-interval_bound,
                  sample_interval_allowance_mm=interval_bound,
                  minimum_sampled_moving_height_above_base_mm=moving_z,
                  continuous_height_lower_bound_mm=moving_z-interval_bound,
                  pair_minima_mm=per_pair,
                  excluded="same rigid subassembly, actuator shaft/horn interfaces, actual flexible wires, mounting straps and unmeasured hardware details",
                  physical_validation_required=p["unmeasured"])
    (OUT/"verification.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ["pair_minima_mm", "poses", "physical_validation_required"]}, indent=2))
    assert result["status"] == "PASS", "Revise concept clearance before issuing sketch"


class Sheet:
    """Small vector backend: identical primitives go to SVG and ReportLab PDF."""
    def __init__(self, canvas, width=1190.55, height=841.89):
        self.c, self.w, self.h = canvas, width, height
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 {width} {height}">',
                    '<rect width="100%" height="100%" fill="white"/>']

    def color(self, color, stroke=False):
        from reportlab.lib.colors import HexColor
        (self.c.setStrokeColor if stroke else self.c.setFillColor)(HexColor(color))

    def poly(self, pts, fill="none", stroke=INK, width=.7, dash=False, closed=True):
        pts = np.asarray(pts)
        self.c.setLineWidth(width)
        self.c.setDash([4,3] if dash else [])
        self.color(stroke, True)
        if fill != "none": self.color(fill)
        path = self.c.beginPath(); path.moveTo(pts[0,0], self.h-pts[0,1])
        for x,y in pts[1:]: path.lineTo(x, self.h-y)
        if closed: path.close()
        self.c.drawPath(path, stroke=1, fill=fill!="none")
        tag = "polygon" if closed else "polyline"
        ds = ' stroke-dasharray="4,3"' if dash else ''
        self.svg.append(f'<{tag} points="'+" ".join(f"{x:.3f},{y:.3f}" for x,y in pts)+f'" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{ds}/>')

    def line(self, p, q, color=INK, width=.7, dash=False):
        self.poly([p,q], stroke=color, width=width, dash=dash, closed=False)

    def text(self, x,y,text,size=10,color=INK,bold=False,anchor="start"):
        font = "ReviewSans-Bold" if bold else "ReviewSans"
        self.c.setFont(font,size); self.color(color)
        method = {"start":self.c.drawString,"middle":self.c.drawCentredString,"end":self.c.drawRightString}[anchor]
        method(x,self.h-y,text)
        self.svg.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="'+('700' if bold else '400')+f'" fill="{color}" text-anchor="{anchor}">{html.escape(text)}</text>')

    def lines(self,x,y,lines,size=10,color=INK,bold=False,leading=None):
        for i,t in enumerate(lines): self.text(x,y+i*(leading or size*1.4),t,size,color,bold)

    def arrow(self,p,q,color=INK,width=1.,head=5):
        p,q=np.array(p,float),np.array(q,float)
        self.line(p,q,color,width)
        d=q-p
        if np.linalg.norm(d)<1e-6:return
        d=d/np.linalg.norm(d); n=np.array([-d[1],d[0]])
        self.poly([q,q-d*head+n*head*.4,q-d*head-n*head*.4],fill=color,stroke=color,width=.3)

    def dot(self,x,y,r=2,color=INK):
        t=np.linspace(0,2*np.pi,17)
        self.poly(np.array([x+r*np.cos(t),y+r*np.sin(t)]).T,fill=color,stroke=color,width=.2)

    def dimension(self,p,q,label,offset):
        p,q,offset=np.array(p),np.array(q),np.array(offset)
        self.line(p,p+offset, "#8796a1",.45); self.line(q,q+offset,"#8796a1",.45)
        self.arrow(p+offset,q+offset,INK,.6,4);self.arrow(q+offset,p+offset,INK,.6,4)
        m=(p+q)/2+offset
        if abs((q-p)[1]) > 2*abs((q-p)[0]):
            self.text(m[0]+8,m[1]+3,label,9)
        else:
            self.text(m[0],m[1]-5,label,9,anchor="middle")

    def save(self,path):
        Path(path).write_text("\n".join(self.svg+["</svg>"])+"\n")


def project(camera, center, scale, screen_center):
    camera=np.array(camera,float); camera/=np.linalg.norm(camera)
    right=np.cross([0,0,1],camera);right/=np.linalg.norm(right)
    up=np.cross(camera,right)
    def p(points):
        d=np.array(points)-center
        return np.array(screen_center)+scale*np.stack([d@right,-d@up],axis=-1)
    return p,camera


def shade(color, amount):
    rgb=np.array([int(color[i:i+2],16) for i in [1,3,5]],float)
    rgb=np.clip(rgb*amount,0,255).astype(int)
    return '#'+''.join(f'{c:02x}' for c in rgb)


def scene(s,p,screen_center,scale,camera=(1,-1,.65),a=0,b=0,axes=True,brace=True):
    objects,origin,ro=geometry(p,a,b)
    pr,cam=project(camera,np.array([0,0,45.]),scale,screen_center)
    faces=[]
    for ob in objects:
        verts=ob.vertices()
        if ob.name=="brace envelope":
            # Show the actual triangular side braces; numerical check uses their bounding box.
            lo,hi=verts.min(0),verts.max(0)
            for yy in [lo[1],hi[1]-1.5]:
                v=np.array([[lo[0],yy,lo[2]],[hi[0],yy,lo[2]],[hi[0],yy,hi[2]],
                            [lo[0],yy+1.5,lo[2]],[hi[0],yy+1.5,lo[2]],[hi[0],yy+1.5,hi[2]]])
                for f in [[0,1,2],[3,5,4],[0,3,4,1],[1,4,5,2],[0,2,5,3]]:
                    vv=v[f];faces.append((vv.mean(0)@cam,vv,ob.color))
            continue
        for f in FACES:
            vv=verts[f]
            n=np.cross(vv[1]-vv[0],vv[2]-vv[0]);n=n/(np.linalg.norm(n)+1e-12)
            light=.87+.15*abs(n@np.array([.3,-.4,.86]))
            faces.append((vv.mean(0)@cam,vv,shade(ob.color,light)))
    for _,verts,col in sorted(faces,key=lambda t:t[0]):
        s.poly(pr(verts),fill=col,stroke=INK,width=.45 if scale<2 else .65)
    ra,rb=rot('y',a),rot('x',b)
    def world(local):return origin+ra@np.array(local)
    def rolled(local):return origin+ra@(ro+rb@(np.array(local)-ro))
    if axes:
        s.line(pr(origin+[0,-41,0]),pr(origin+[0,33,0]),BLUE,1.,True)
        s.line(pr(world([-5,p['roll_axis_y'],0])),pr(world([76,p['roll_axis_y'],0])),TEAL,1.,True)
        board=next(o for o in objects if o.name=='IMU board')
        start=board.center+board.rotation@np.array([0,0,1.8])
        for axis,col in [(0,RED),(1,TEAL)]:
            end=pr(start+board.rotation[:,axis]*11)
            s.arrow(pr(start),end,col,1.,4)
            if scale>2.5:s.text(end[0]+3,end[1]-3,"XY"[axis],8,col,True)
    return pr,origin,world,rolled


def callout(s,point,x,y,lines,color=INK):
    s.dot(*point,1.8,color)
    # Attach to the closest edge of the text block without running through the label.
    text_width=max(map(len,lines))*5.1
    connector=x+text_width+6 if point[0]>x+text_width/2 else x-8
    s.poly([point,[connector,y-5]],stroke=color,width=.65,closed=False)
    s.lines(x,y,lines,10,color,leading=13)


def header(s,title,subtitle,page):
    s.text(32,36,"MICRODRONE / MECHANICAL DEVELOPMENT",10,TEAL,True)
    s.text(32,67,title,25,INK,True)
    s.text(32,88,subtitle,11,"#5b6d79")
    s.line([32,103],[1158,103],"#b7c5cc",.8)
    s.text(1158,36,f"REVIEW A / 06 NOV 2026 / {page:02d}",9,anchor="end")
    s.line([32,809],[1158,809],"#b7c5cc",.8)
    s.text(32,827,"CONCEPT ONLY  |  All dimensions in mm  |  Do not scale for cutting  |  Actual hardware measurements pending",9)
    s.text(1158,827,"SG90 pitch + 300-degree positional roll servo",9,anchor="end")


def sheet_one(s,p,v):
    header(s,"Compact two-axis IMU platform","Short folded arm / headerless board at 45 degrees / no nested gimbal",1)
    s.text(32,127,"01  ISOMETRIC / neutral tray",12,TEAL,True)
    s.line([730,117],[730,620],"#d9e1e5",.6)
    pr,o,w,r=scene(s,p,[345,347],3.0)
    callout(s,pr(o+np.array([3,-23,0])),45,180,["A / SG90 pitch", "Horizontal output axis", "Required motion: +/-45 deg"],BLUE)
    callout(s,pr(w([17,12,-4])),471,168,["B / SER0053 reference", "300-deg positional servo", "Axis follows the arm"],TEAL)
    callout(s,pr(r([50,15,10])),554,270,["Complete IMU breakout PCB", "Pin headers removed", "Tape board to tray at 45 deg"])
    callout(s,pr(w([18,23,-16])),535,389,["Folded channel arm", "Laminated horn plate", "Glue + tape restraint"])
    callout(s,pr(np.array([-31,-31,25])),48,440,["Folded pedestal", "Two triangular braces", "Tape base to bench"])
    callout(s,pr(r([34,15,-8])),568,480,["Folded tray tab", "Bond to supplied horn", "Keep horn screw accessible"])
    s.dimension(pr([-45,-35,0]),pr([45,-35,0]),"90 base",[0,26])
    s.dimension(pr([45,-35,0]),pr([45,35,0]),"70 base",[33,8])
    # Illustrative service loops, intentionally not represented as proven cable solids.
    pts=[o+np.array([x,y,z]) for x,y,z in [(2,4,-9),(5,8,-31),(15,12,-34),(24,20,-17)]]
    s.poly(pr(pts),stroke=RED,width=1.5,dash=True,closed=False)
    pts=[w([x,y,z]) for x,y,z in [(25,24,-10),(35,39,-3),(50,37,15),(55,20,10)]]
    s.poly(pr(pts),stroke=RED,width=1.5,dash=True,closed=False)
    s.text(54,609,"Red dashed: pitch / roll service loops; route and test on the prototype.",9,RED)
    s.text(54,627,"Blue axis A and teal axis B remain perpendicular throughout motion.",9)

    s.text(750,127,"02  FRONT / looking along +Y",12,TEAL,True)
    pr,o,w,r=scene(s,p,[956,260],2.1,camera=(0,-1,0))
    s.dimension(pr([44,0,3]),pr([44,0,73]),"70 axis height",[20,0])
    s.dimension(pr(w([0,12,15])),pr(w([50,12,15])),"50 to sensor center",[0,-20])
    s.dimension(pr(w([0,15,5])),pr(w([32,15,5])),"32 to B horn",[0,-14])
    # Pitch arc in XZ plane; point follows +pitch downward.
    arc=np.array([o+rot('y',q)@np.array([-26,15,0]) for q in np.linspace(-45,45,37)])
    s.poly(pr(arc),stroke=BLUE,width=.9,dash=True,closed=False)
    s.arrow(pr(arc[-3]),pr(arc[-1]),BLUE,.9,4)
    s.text(755,389,"A: +/-45 deg. Dashed arrow indicates positive pitch.",9,BLUE)

    s.text(750,418,"03  SIDE / looking along -X",12,TEAL,True)
    pr,o,w,r=scene(s,p,[950,537],1.85,camera=(1,0,0))
    s.dimension(pr(w([0,0,0])),pr(w([0,p['roll_axis_y'],0])),f"{p['roll_axis_y']:.0f} offset",[0,-53])
    s.dimension(pr(r([50,p['roll_axis_y']-15,5])),pr(r([50,p['roll_axis_y']+15,5])),"30 tray width",[0,-20])
    # Circular roll movement around B.
    arc=np.array([w([32,p['roll_axis_y']-23*np.sin(np.radians(q)),23*np.cos(np.radians(q))]) for q in np.linspace(45,180,45)])
    s.poly(pr(arc),stroke=TEAL,width=.8,dash=True,closed=False)
    s.arrow(pr(arc[-3]),pr(arc[-1]),TEAL,.8,4)
    s.text(750,655,"B: -90 to +180 deg tray roll (270 deg total).",9,TEAL)

    s.line([32,681],[1158,681],"#b7c5cc",.7)
    s.text(32,704,"REVIEW DIMENSIONS",11,TEAL,True)
    s.lines(32,724,["Base 90 x 70 x 3 laminated; tray 30 x 30 x 3.",
                    "Pitch pivot 70 above base; nominal IMU center reach 50.",
                    "Payload: complete breakout PCB with onboard components."],10)
    s.text(463,704,"CLEARANCE SCREEN",11,TEAL,True)
    s.lines(463,724,[f"Rigid envelope path bound: {v['continuous_path_conservative_lower_bound_mm']:.2f} mm (target >=5).",
                     f"Moving structure / base bound: {v['continuous_height_lower_bound_mm']:.1f} mm.",
                     "Concept boxes only; cable motion and real horn details unverified."],10)
    s.text(32,785,"STAGE GATE: Review layout and mounting access before detailed build123d CAD and cutting templates.",11,INK,True)


def sheet_two(s,p,v):
    header(s,"Six positions, one compact mechanism","Verified rotation matrix: R = Ry(pitch) Rx(roll) Rz(45 deg). Positive face = that sensor axis points up.",2)
    for i,(name,a,b) in enumerate(POSES):
        col,row=i%3,i//3
        x,y=32+col*380,124+row*222
        s.poly([[x,y],[x+366,y],[x+366,y+208],[x,y+208]],fill="#f7f9fa",stroke="#d9e1e5",width=.6)
        s.text(x+13,y+23,name+" UP",17,TEAL,True)
        s.text(x+353,y+22,f"A {a:+d} deg / B {b:+d} deg",10,anchor="end")
        pr,o,w,r=scene(s,p,[x+178,y+112],1.10,a=a,b=b,axes=False)
        items,_,_=geometry(p,a,b)
        board=next(q for q in items if q.name=='IMU board')
        # Selected signed sensor axis is vertical at the verified pose.
        axis=board.rotation[:,"XYZ".index(name[1])]*(1 if name[0]=='+' else -1)
        start=board.center+np.array([0,0,2.5])
        s.arrow(pr(start),pr(start+axis*18),RED,1.5,5)
        s.text(x+13,y+194,f"Roll motor: {150+b-45:.0f} deg nominal",9)
        s.text(x+353,y+194,"Red arrow: selected axis upward",8,anchor="end")
    s.text(32,589,"MOUNTING AND COMMAND CONVENTION",11,TEAL,True)
    s.lines(32,609,["At A=0 and B=0 the tray is level; board X/Y are rotated 45 deg on the tray.",
                   "Index B so motor center 150 deg gives tray roll +45 deg: motor = B +105 deg.",
                   "For reversed installation use motor = center + direction x (B -45 deg).",
                   "A command = measured horizontal reference + direction x A; calibrate pulse maps.",
                   "Numbers above are mechanical positions, not Servo.write() arguments."],10)
    s.text(690,589,"MOVE, THEN MEASURE",11,TEAL,True)
    s.lines(690,609,["1. Return pitch to A=0 at the current roll.",
                    "2. Move roll to the next target within the bounded range.",
                    "3. Move pitch to target; dwell initially 2 seconds.",
                    "4. Capture only after measured motion has settled.",
                    "Keep loops slack; reverse through the allowed range, never wrap."],10)
    s.line([32,692],[1158,692],"#b7c5cc",.7)
    s.text(32,714,"VERIFIED DIGITALLY",11,TEAL,True)
    s.lines(32,735,[f"Six gravity vectors checked; maximum numerical error {v['kinematic_max_vector_error']:.1e} g.",
                    f"{v['sampled_states']} path samples at {p['path_step_deg']:g}-degree intervals + between-sample allowance.",
                    "Rigid groups: pedestal/base, pitch arm, rotating tray. Intended shaft joints excluded."],9.5)
    s.text(690,714,"TO VERIFY ON THE BENCH",11,RED,True)
    s.lines(690,735,["Travel with >=5 deg endpoint reserve; actual component / cable clearance.",
                    "Alignment <=2 deg; repeatability <=1 deg over repeated cycles.",
                    "Flat mounting, horn slip, deflection, chatter and base stability."],9.5)
    s.text(32,791,"Sources: towerpro.com.tw/product/sg90-analog/  |  dfrobot.com/product-2118.html/  |  source details in README.md",8.5)


def render(p):
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pdfmetrics.registerFont(TTFont("ReviewSans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("ReviewSans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
    v=json.loads((OUT/"verification.json").read_text())
    assert v["status"]=="PASS"
    assert v.get("model_fingerprint")==fingerprint(p), "Stale geometry check: rerun --check"
    pdf=ROOT/"output/pdf/imu-fixture-concept-review.pdf"
    pdf.parent.mkdir(parents=True,exist_ok=True)
    c=canvas.Canvas(str(pdf),pagesize=(1190.55,841.89))
    c.setTitle("Compact Two-Axis IMU Platform - Concept Review A")
    c.setAuthor("microDrone mechanical development")
    for i,draw in enumerate([sheet_one,sheet_two],1):
        s=Sheet(c);draw(s,p,v);s.save(OUT/f"concept-sheet-{i}.svg");c.showPage()
    c.save();print(pdf)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check",action="store_true")
    ap.add_argument("--render",action="store_true")
    args=ap.parse_args()
    if not(args.check or args.render):ap.error("choose --check and/or --render")
    p=json.loads(PARAMS.read_text())
    OUT.mkdir(parents=True,exist_ok=True)
    if args.check:check(p)
    if args.render:render(p)


if __name__=="__main__":main()
