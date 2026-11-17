#!/usr/bin/env python3
"""Export, inspect and illustrate the prototype using OpenSCAD + NumPy/Matplotlib.

No third-party mesh repair: failed exports stop the build. Geometry checks are
not physical verification. Run from any directory. All outputs stay in this CAD
folder. The source STEP files are never modified or required for regeneration.
"""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCAD = ROOT / "frame.scad"
EXPORTS = ROOT / "exports"
REPORTS = ROOT / "reports"
PREVIEWS = ROOT / "previews"
DENSITIES = {"PLA": 1.24, "PETG": 1.27}


def run_scad(output, **defines):
    cmd = ["openscad", "-o", str(output)]
    if str(output).endswith(".stl"):
        cmd += ["--export-format", "binstl"]
    for key, value in defines.items():
        cmd += ["-D", f"{key}={json.dumps(value)}"]
    cmd.append(str(SCAD))
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=240,
                            env={**os.environ, "QT_QPA_PLATFORM": "offscreen"})
    log = result.stdout + result.stderr
    if output.exists() and output.suffix == ".echo":
        log += output.read_text()
    return result.returncode, log


def mesh(path):
    data = path.read_bytes()
    count = int.from_bytes(data[80:84], "little")
    dtype = np.dtype([("normal", "<f4", (3,)), ("v", "<f4", (3, 3)), ("attr", "<u2")])
    assert len(data) == 84 + 50 * count, f"Not a complete binary STL: {path}"
    return np.frombuffer(data, dtype=dtype, count=count, offset=84)["v"].astype(float)


def mesh_report(path, expected_components):
    triangles = mesh(path)
    vertices, inv = np.unique(np.round(triangles.reshape(-1, 3), 5), axis=0, return_inverse=True)
    faces = inv.reshape(-1, 3)
    edges = defaultdict(list)
    parent = list(range(len(faces)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for f, face in enumerate(faces):
        for a, b in zip(face, np.roll(face, -1)):
            edges[tuple(sorted((int(a), int(b))))].append((f, int(a), int(b)))
    for uses in edges.values():
        for entry in uses[1:]:
            parent[find(entry[0])] = find(uses[0][0])
    components = len({find(i) for i in range(len(faces))})
    nonmanifold = sum(len(uses) != 2 for uses in edges.values())
    winding = sum(len(u) == 2 and u[0][1:] != u[1][1:][::-1] for u in edges.values())
    a, b, c = triangles[:, 0], triangles[:, 1], triangles[:, 2]
    twice_area = np.linalg.norm(np.cross(b-a, c-a), axis=1)
    degenerate = int(np.count_nonzero(twice_area < 1e-9))
    signed_v = np.einsum("ij,ij->i", a, np.cross(b, c)) / 6
    volume = float(signed_v.sum())
    center = ((a+b+c) * signed_v[:, None]).sum(axis=0) / (4*volume)
    component_volumes = defaultdict(float)
    for i, v in enumerate(signed_v):
        component_volumes[find(i)] += float(v)
    assert nonmanifold == 0 and winding == 0 and degenerate == 0, (path, nonmanifold, winding, degenerate)
    assert components == expected_components, (path, components, expected_components)
    assert all(v > 0 for v in component_volumes.values()), f"Inverted shell: {path}"
    bounds = np.stack([vertices.min(axis=0), vertices.max(axis=0)])
    assert bounds[0, 2] >= -0.001, f"Printable part below bed: {path}"
    return {
        "file": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "triangles": len(faces), "components": components, "watertight_edge_check": True,
        "consistent_winding": True, "degenerate_faces": degenerate,
        "bounds_mm": bounds.round(4).tolist(), "volume_mm3": round(volume, 3),
        "centroid_mm": center.round(4).tolist(),
        "solid_material_mass_g": {k: round(volume/1000*d, 3) for k, d in DENSITIES.items()},
    }


def export_parts():
    jobs = [("frame", "test", 1), ("spacers", "test", 4), ("spacers", "final", 4),
            ("legs", "test", 4), ("coupon", "test", 1)]
    reports = {}
    for part, preset, count in jobs:
        name = f"prototype_{part}" + (f"_{preset}" if part == "spacers" else "")
        output = EXPORTS / f"{name}.stl"
        code, log = run_scad(output, part=part, preset=preset)
        (REPORTS / f"{name}.log").write_text(log)
        if code or "ERROR:" in log or not output.exists():
            raise RuntimeError(f"OpenSCAD export failed for {name}:\n{log}")
        reports[name] = mesh_report(output, count)
        print(f"{name}: {reports[name]['volume_mm3']} mm³; {count} connected part(s)", flush=True)
    return reports


def measurements(tmp, preset):
    code, log = run_scad(tmp / f"metrics_{preset}.echo", part="metrics", preset=preset)
    if code or "ERROR:" in log:
        raise RuntimeError(log)
    (REPORTS / f"metrics_{preset}.log").write_text(log)
    return ast.literal_eval(re.search(r"ECHO: DATA = (\[.*\])", log)[1])


def clearance_checks(tmp):
    checks = []
    for preset in ("test", "final"):
        output = tmp / f"intersection_{preset}_all.stl"
        print(f"{preset}: checking batched clearance intersections...", flush=True)
        code, log = run_scad(output, part="collision", preset=preset, collision_target="all")
        (REPORTS/f"clearance_{preset}.log").write_text(log)
        # OpenSCAD 2021.01 returns 1 for an empty STL. Require the explicit
        # empty-geometry message; an assertion/crash is never a passing check.
        empty = "Current top level object is empty" in log and "ERROR:" not in log
        checks.append({"preset": preset, "targets": ["expanded_rotors_vs_frame_and_electronics",
            "battery_vs_frame_legs_auxiliary_motors_rotors_at_centre_and_four_extremes",
            "motors_vs_frame", "straps_vs_auxiliary"], "empty_intersection": empty})
        if not empty:
            raise RuntimeError(f"Unexpected collision or render error {preset}:\n{log}")
        print(f"{preset}: clearance intersections passed", flush=True)
    negatives = [
        ({"propeller_diameter": 65}, "tip gap"),
        ({"blade_low_above_can": -6}, "Electronics stack"),
        ({"spacer_test_height": 2}, "Pins or solder"),
        ({"socket_wall": 0.5}, "Socket wall"),
        ({"battery_offset_y": 8}, "Battery adjustment"),
        ({"battery_height": 12}, "ground clearance"),
        ({"aux_left": [16,40,8]}, "strap path"),
    ]
    for i, (defs, expected) in enumerate(negatives):
        _, log = run_scad(tmp / f"invalid_{i}.echo", part="metrics", **defs)
        assert "ERROR: Assertion" in log and expected in log, log
        checks.append({"invalid_parameters": defs, "rejected": True, "reason": expected})
    for diameter in (45, 55, 65):
        # Same compact vertical layout, regenerated motor spacing; no thrust claim.
        spacing = max(60, diameter+3)
        _, log = run_scad(tmp / f"variant_{diameter}.echo", part="metrics",
                          propeller_diameter=diameter, motor_spacing=spacing)
        assert "ERROR:" not in log, log
        checks.append({"variant_prop_mm": diameter, "motor_spacing_mm": spacing,
                       "parameter_constraints_pass": True, "mesh_exported": diameter == 45})
    return checks


def box_faces(size, xy, z, rotation=0):
    w, l, h = size
    v = np.array([[-w/2,-l/2,0],[w/2,-l/2,0],[w/2,l/2,0],[-w/2,l/2,0],
                  [-w/2,-l/2,h],[w/2,-l/2,h],[w/2,l/2,h],[-w/2,l/2,h]], dtype=float)
    theta = np.deg2rad(rotation)
    v[:, :2] = v[:, :2] @ np.array([[np.cos(theta),np.sin(theta)],[-np.sin(theta),np.cos(theta)]])
    v += [*xy, z]
    return [v[idx] for idx in ([0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7])]


def cylinder_faces(x, y, z, radius, height, n=40):
    angles = np.linspace(0, 2*np.pi, n, endpoint=False)
    lo = np.column_stack([x+radius*np.cos(angles), y+radius*np.sin(angles), np.full(n,z)])
    hi = lo + [0, 0, height]
    return [lo[::-1],hi]+[np.array([lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i]]) for i in range(n)]


def render_previews(metrics):
    os.environ.setdefault("MPLCONFIGDIR",str(Path(tempfile.gettempdir())/"kubit-matplotlib"))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    from matplotlib.colors import to_rgb, to_rgba

    def shaded_colors(triangles, color):
        n=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0])
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
        light=np.array([-0.3,-0.4,1.]);light/=np.linalg.norm(light)
        shades=0.55+0.45*np.abs(n@light)
        return shades[:,None]*np.array(to_rgb(color))

    def tessellate(faces, max_edge=5):
        # Small triangles make depth ordering reliable for a raised sensor over
        # a long PCB; sorting one 55 mm quad can otherwise hide the sensor.
        out=[]
        for face in faces:
            pending=[np.array([face[0],face[j],face[j+1]]) for j in range(1,len(face)-1)]
            while pending:
                t=pending.pop()
                lengths=np.linalg.norm(t-np.roll(t,-1,axis=0),axis=1)
                i=int(np.argmax(lengths))
                if lengths[i]<=max_edge:
                    out.append(t)
                else:
                    a,b,c=t[i],t[(i+1)%3],t[(i+2)%3]
                    middle=(a+b)/2
                    pending.extend([np.array([a,middle,c]),np.array([middle,b,c])])
        return np.array(out)

    frame_mesh = mesh(EXPORTS / "prototype_frame.stl")
    frame_display=tessellate(frame_mesh)
    for preset in ("test", "final"):
        d = metrics[preset]
        fig = plt.figure(figsize=(15, 8.4), facecolor="#f5f6f8")
        views = [(121, 30, -62, "ASSEMBLY"), (122, 0, 0, "SIDE / HEIGHT CHECK")]
        for number, elevation, azimuth, label in views:
            ax = fig.add_subplot(number, projection="3d", facecolor="#f5f6f8")
            ax.set_proj_type("ortho")
            scene_faces=[]
            scene_colors=[]

            def add(faces, color, alpha=1, edges=False):
                triangles=tessellate(faces)
                scene_faces.extend(triangles)
                scene_colors.extend([to_rgba(color,alpha)]*len(triangles))

            scene_faces.extend(frame_display)
            scene_colors.extend(np.column_stack([shaded_colors(frame_display,"#526b7c"),np.ones(len(frame_display))]))
            for x in (-d[15]/2, d[15]/2):
                for y in (-d[16]/2, d[16]/2):
                    add(cylinder_faces(x,y,d[2],2.4,d[34]), "#e99b36")
                    add(cylinder_faces(x,y,-d[14],d[17]/2,d[14]), "#344b5c")
            add(box_faces([d[22],d[23],d[24]],[0,0],d[3]), "#29826f")
            add(box_faces([d[25],d[26],d[28]-d[24]],[0,d[27]],d[3]+d[24]), "#b8c4cf")
            add(box_faces([d[29],d[30],d[31]],[d[40],d[27]+d[41]],d[32],d[39]), "#4978be")
            add(box_faces([7.56,5.48,3.03],[0,-25.24],d[3]+1.038), "#b8c4cf")
            if preset == "test":
                for x in (-13,13):
                    for y in np.arange(-22.5,22.51,2.5):
                        add(box_faces([0.6,0.6,d[33]],[x,y],d[3]-d[33]), "#b58b36")
            add(box_faces(d[8:11],[0,0],-d[11]-d[10]), "#bd4e59")
            for sign, size in ((-1,d[19]),(1,d[20])):
                add(box_faces(size,[sign*d[18],0],d[21]-size[2]), "#f0b850",0.35,True)
            for x in (-d[0]/2,d[0]/2):
                for y in (-d[0]/2,d[0]/2):
                    add(cylinder_faces(x,y,d[37],d[35]/2,d[36]), "#96a3af")
                    add(cylinder_faces(x,y,d[5],d[1]/2,d[38]), "#3aa6c9",0.12)
            # Sort all faces together; per-part collections incorrectly occlude the
            # raised PCB with the frame's near sockets in Matplotlib's painter renderer.
            ax.add_collection3d(Poly3DCollection(scene_faces,facecolors=scene_colors,edgecolor="none",zsort="average"))
            extent=(d[0]+d[1])/2+5
            zmin=min(-d[14],-d[11]-d[10],d[21]-max(d[19][2],d[20][2]))-2
            zmax=max(d[5]+d[38],d[4]+d[6])+4
            ax.set(xlim=(-extent,extent), ylim=(-extent,extent), zlim=(zmin,zmax))
            ax.set_box_aspect((2*extent,2*extent,zmax-zmin))
            ax.view_init(elev=elevation, azim=azimuth)
            ax.set_xlabel("X · mm", labelpad=8); ax.set_ylabel("Y · mm",labelpad=8)
            ax.set_zlabel("Z · mm",labelpad=5)
            ax.tick_params(labelsize=8)
            ax.set_title(label, loc="left", fontsize=10, color="#52606c", pad=12)
            ax.grid(False)
            if number == 122:
                ax.set_xticks([])
                ax.set_xlabel("")
                ax.text2D(0.03,0.05,
                    f"Blade lower surface: {d[5]:.2f} mm\nStack top: {d[4]:.2f} mm\n"
                    f"Gap after 2 mm wiring + 2 mm flex allowance: {d[5]-d[4]-d[6]-d[7]:.2f} mm",
                    transform=ax.transAxes, fontsize=10, color="#253c4d", linespacing=1.7)
        fig.suptitle(f"KUBIT / {preset.upper()} BUILD · UNVERIFIED PROTOTYPE",x=0.04,y=0.96,
                     ha="left",fontsize=19,fontweight="bold",color="#263746")
        fig.text(0.04,0.905,f"{d[0]:g} mm motor spacing  /  {d[1]:g} mm props  /  USB toward −Y",fontsize=11,color="#52606c")
        fig.text(0.04,0.06,"Blue: headerless IMU   ·   Red: battery   ·   Amber: provisional electronics bays   ·   Cyan: blade sweeps",
                 fontsize=10,color="#52606c")
        fig.text(0.04,0.025,"Reference envelopes, not detailed STEP renders. Blade height, wiring and physical fits remain unmeasured.",
                 fontsize=10,color="#8b4e24")
        fig.subplots_adjust(left=0.02,right=0.98,top=0.85,bottom=0.12,wspace=0.08)
        fig.savefig(PREVIEWS/f"assembly_{preset}.png",dpi=145,facecolor=fig.get_facecolor())
        plt.close(fig)

    d=metrics["test"]
    fig, ax = plt.subplots(figsize=(9,9),facecolor="#f5f6f8")
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Circle, Rectangle
    ax.set_facecolor("#f5f6f8")
    ax.add_collection(PolyCollection(frame_mesh[:,:,:2],facecolors="#344b5c",edgecolors="none"))
    for x in (-d[0]/2,d[0]/2):
        for y in (-d[0]/2,d[0]/2):
            ax.add_patch(Circle((x,y),d[1]/2,facecolor="#3aa6c9",alpha=0.12,edgecolor="#2489ad",linewidth=1.2))
            ax.add_patch(Circle((x,y),d[35]/2,facecolor="#aab5be",edgecolor="#536978"))
    ax.add_patch(Rectangle((-d[22]/2,-d[23]/2),d[22],d[23],facecolor="#29826f",alpha=0.7))
    from matplotlib.patches import Polygon
    imu_outline=box_faces([d[29],d[30],d[31]],[d[40],d[27]+d[41]],d[32],d[39])[0][:,:2]
    ax.add_patch(Polygon(imu_outline,facecolor="#4978be",alpha=0.9))
    ax.annotate("IMU (orientation configurable)",xy=(d[40]-d[29]/2,d[27]+d[41]),xytext=(-52,5),
                fontsize=9,arrowprops={"arrowstyle":"->","color":"#263746"})
    ax.text(0,-d[23]/2-3,"USB",ha="center",fontsize=10,color="#263746")
    extent=(d[0]+d[1])/2+8
    ax.annotate("",xy=(-d[0]/2,extent-3),xytext=(d[0]/2,extent-3),arrowprops={"arrowstyle":"<->","color":"#263746"})
    ax.text(0,extent-2,f"{d[0]:g} mm adjacent motor spacing",ha="center",fontsize=10)
    ax.set(xlim=(-extent,extent),ylim=(-extent,extent+4),aspect="equal",xlabel="X · mm",ylabel="Y · mm")
    ax.set_title("PLAN VIEW / VERTICAL SEPARATION REQUIRED\nUNVERIFIED PROTOTYPE",loc="left",pad=20,color="#263746")
    fig.text(0.13,0.02,"Board/propeller overlap in this view is intentional; clearance is checked in Z.",fontsize=9)
    fig.tight_layout(rect=(0,0.04,1,1));fig.savefig(PREVIEWS/"plan_view.png",dpi=150);plt.close(fig)

    fig=plt.figure(figsize=(15,5.8),facecolor="#f5f6f8")
    for i,(name,title,color) in enumerate((("frame","ONE-PIECE FRAME","#526b7c"),
                                          ("coupon","MOTOR FIT COUPON","#d9953a"),
                                          ("spacers_test","FOUR TEST SPACERS","#d9953a"))):
        triangles=mesh(EXPORTS/f"prototype_{name}.stl")
        ax=fig.add_subplot(1,3,i+1,projection="3d",facecolor="#f5f6f8")
        ax.set_proj_type("ortho")
        ax.add_collection3d(Poly3DCollection(triangles,facecolors=shaded_colors(triangles,color),edgecolor="none"))
        points=triangles.reshape(-1,3);low=points.min(0);high=points.max(0);extent=high-low
        pad=max(extent)*0.08
        ax.set(xlim=(low[0]-pad,high[0]+pad),ylim=(low[1]-pad,high[1]+pad),zlim=(0,high[2]+pad))
        ax.set_box_aspect((extent[0]+2*pad,extent[1]+2*pad,extent[2]+pad))
        ax.view_init(elev=38,azim=-55)
        ax.set_axis_off();ax.set_title(title,loc="left",fontsize=11,color="#263746")
    fig.suptitle("PRINTABLE GEOMETRY / UNVERIFIED PROTOTYPES",x=0.035,y=0.97,ha="left",fontsize=17,color="#263746")
    fig.text(0.035,0.06,"Actual STL surfaces · Coupon tick counts 1–4 identify increasing diametral allowance · Parts shown at different scales",fontsize=10,color="#52606c")
    fig.subplots_adjust(top=0.82,bottom=0.12,left=0.02,right=0.99,wspace=0.05)
    fig.savefig(PREVIEWS/"printable_parts.png",dpi=150);plt.close(fig)


def report_markdown(result):
    lines = ["# Prototype verification report", "", "**Status: UNVERIFIED PROTOTYPE — physical fit and flight not validated.**", "",
        "STL edge topology, winding, connected-component counts and positive volumes passed. "
        "These checks do not certify stiffness, fatigue, print quality or all self-intersections.", "",
        "| Printed set | Volume (cm³) | Solid PLA (g) | Solid PETG (g) | Components |",
        "|---|---:|---:|---:|---:|"]
    for name, info in result["meshes"].items():
        lines.append(f"| {name} | {info['volume_mm3']/1000:.3f} | {info['solid_material_mass_g']['PLA']:.3f} | "
                     f"{info['solid_material_mass_g']['PETG']:.3f} | {info['components']} |")
    lines += ["", "Coupon is excluded from flying mass. Spacer/leg exports already contain four pieces each.", "",
              "| Build | Printed set PLA / PETG (g) | Stack-to-blade gap (mm) | After wiring + flex allowances (mm) |",
              "|---|---:|---:|---:|"]
    for preset in ("test","final"):
        d=result["metrics"][preset]
        mass=result["printed_set_mass_g"][preset]
        lines.append(f"| {preset} | {mass['PLA']:.3f} / {mass['PETG']:.3f} | {d[5]-d[4]:.3f} | {d[5]-d[4]-d[6]-d[7]:.3f} |")
    lines += ["", "Masses assume the modeled material is solid. Fasteners, straps, tape, pads, electronics, "
        "solder, motors and battery are excluded. Use the slicer and a scale for the actual total.", "",
        "## Geometry checks", "",
        "- Both presets: blade envelopes expanded by 2 mm do not intersect frame/electronics envelopes.",
        "- Both presets: battery does not intersect frame, legs, motors or auxiliary bays at centre and all four adjustment extremes.",
        "- Motor can solids do not penetrate the frame; seating contact is intentional. Terminal/solder details are not modeled.",
        "- Invalid prop spacing, blade height, board height, wall thickness and battery settings are rejected.",
        "- 55/65 mm variants pass parameter guards at 60/68 mm spacing respectively; their meshes/physical propulsion are not validated.", "",
        "## Remaining physical checks", "",
        "Motor socket coupon and seating lip; real blade height/deflection; PCB hole locations and hardware; "
        "solder/wire/USB clearance; auxiliary support and insulation; battery connector/lead route; landing-leg bending; "
        "material fatigue, vibration and thrust/current under the intended load.", "",
        "Density sources: [PLA SDS](https://prusament.com/wp-content/uploads/2023/05/22_12_07_BL_Prusament-PLA-by-Prusa-Polymers9051-89-2_EN.pdf), "
        "[PETG TDS](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf).", ""]
    (REPORTS/"verification.md").write_text("\n".join(lines))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-previews",action="store_true")
    parser.add_argument("--previews-only",action="store_true",
                        help="Redraw images from an existing verification report without re-exporting geometry")
    args=parser.parse_args()
    for p in (EXPORTS,REPORTS,PREVIEWS):p.mkdir(exist_ok=True)
    if args.previews_only:
        saved=json.loads((REPORTS/"verification.json").read_text())
        if saved["source_sha256"] != hashlib.sha256(SCAD.read_bytes()).hexdigest():
            raise RuntimeError("CAD source changed; run the full build before redrawing previews")
        render_previews(saved["metrics"])
        return
    result={"status":"UNVERIFIED PROTOTYPE", "source_sha256":hashlib.sha256(SCAD.read_bytes()).hexdigest(),
            "mesh_weld_tolerance_mm":0.00001, "density_g_cm3":DENSITIES}
    result["meshes"]=export_parts()
    with tempfile.TemporaryDirectory(prefix="kubit-cad-check-") as directory:
        tmp=Path(directory)
        result["metrics"]={preset:measurements(tmp,preset) for preset in ("test","final")}
        result["checks"]=clearance_checks(tmp)
    result["printed_set_mass_g"]={}
    for preset in ("test","final"):
        names=["prototype_frame",f"prototype_spacers_{preset}","prototype_legs"]
        result["printed_set_mass_g"][preset]={material:round(sum(result["meshes"][n]["volume_mm3"]
            for n in names)/1000*density,3) for material,density in DENSITIES.items()}
    if not args.no_previews:render_previews(result["metrics"])
    (REPORTS/"verification.json").write_text(json.dumps(result,indent=2)+"\n")
    report_markdown(result)
    print("All digital checks passed. Physical verification remains required.",flush=True)


if __name__=="__main__":main()
