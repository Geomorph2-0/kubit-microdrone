#!/usr/bin/env python3
"""Digital checks for the Kubit frame (preliminary, provisional dimensions).

Reads values echoed by frame.scad (part="echo") and the exported STLs, then
checks mesh integrity, propeller clearance, board/stack heights, battery and
feet, driver-adapter placement, USB access, minimum walls, mass and CG.

These are geometric checks on a model built from PROVISIONAL dimensions.
They are not a physical fit, strength, balance or thrust result.

Usage: python3 tools/check.py [--root DIR]   (exit 1 if any FAIL)
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

MATERIALS = {  # g/cm^3, typical datasheet densities
    "PLA": 1.24,
    "PETG": 1.27,
    "ABS/ASA": 1.05,
    "PA (nylon)": 1.14,
}
SHELL_T = 1.0      # mm, effective solid shell (perimeters/top/bottom) for mass model
INFILLS = (0.15, 0.25)


# ------------------------------------------------------------------ inputs
def read_echo(root: Path, out: Path, defines: list[str]) -> dict:
    echo = out / "derived.echo"
    cmd = ["openscad", "-o", str(echo), "-D", 'part="echo"']
    for d in defines:
        cmd += ["-D", d]
    subprocess.run(cmd + [str(root / "frame.scad")], check=True, capture_output=True)
    kv = {}
    for line in echo.read_text().splitlines():
        if "KV|" not in line:
            continue
        _, key, val = line.split('"')[1].split("|")
        try:
            kv[key] = float(val)
        except ValueError:
            kv[key] = val
    return kv


def load_stl(path: Path) -> np.ndarray:
    """Return (n, 3, 3) triangles from an ASCII or binary STL."""
    data = path.read_bytes()
    if data[:5] == b"solid" and b"facet" in data[:400]:
        verts = [list(map(float, l.split()[1:4]))
                 for l in data.decode(errors="replace").splitlines() if l.strip().startswith("vertex")]
        return np.asarray(verts, dtype=float).reshape(-1, 3, 3)
    n = int.from_bytes(data[80:84], "little")
    rec = np.frombuffer(data[84:84 + 50 * n], dtype=np.dtype([
        ("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return rec["v"].astype(float)


def mesh_stats(tri: np.ndarray) -> dict:
    v0, v1, v2 = tri[:, 0], tri[:, 1], tri[:, 2]
    cross = np.cross(v1 - v0, v2 - v0)
    area = 0.5 * np.linalg.norm(cross, axis=1).sum()
    signed = np.einsum("ij,ij->i", v0, np.cross(v1, v2)) / 6.0
    vol = signed.sum()
    centroid = (signed[:, None] * (v0 + v1 + v2) / 4.0).sum(axis=0) / vol
    # weld vertices, then edge manifold and connectivity
    pts = np.round(tri.reshape(-1, 3), 4)
    uniq, idx = np.unique(pts, axis=0, return_inverse=True)
    idx = idx.reshape(-1, 3)
    edges = np.sort(np.concatenate([idx[:, [0, 1]], idx[:, [1, 2]], idx[:, [2, 0]]]), axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)
    nonmanifold = int((counts != 2).sum())
    parent = np.arange(len(uniq))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    comps = len({find(i) for i in range(len(uniq))})
    return dict(area=area, volume=vol, centroid=centroid, nonmanifold=nonmanifold,
                components=comps, bbox_min=uniq.min(axis=0), bbox_max=uniq.max(axis=0),
                vertices=uniq, triangles=len(tri))


def mass_g(vol_mm3: float, area_mm2: float, density: float, infill: float) -> float:
    shell = min(vol_mm3, area_mm2 * SHELL_T)
    return density * (shell + infill * (vol_mm3 - shell)) / 1000.0


# ------------------------------------------------------------------ geometry helpers
def rect_point_dist(cx, cy, hx, hy, px, py):
    dx = max(abs(px - cx) - hx, 0.0)
    dy = max(abs(py - cy) - hy, 0.0)
    return math.hypot(dx, dy)


def rects_overlap(a, b, gap=0.0):
    """a, b = (cx, cy, hx, hy)."""
    return abs(a[0] - b[0]) < a[2] + b[2] + gap and abs(a[1] - b[1]) < a[3] + b[3] + gap


class Report:
    def __init__(self):
        self.rows = []

    def add(self, name, status, detail):
        self.rows.append((name, status, detail))

    def check(self, name, ok, detail, warn_only=False):
        self.add(name, "PASS" if ok else ("WARN" if warn_only else "FAIL"), detail)

    @property
    def failed(self):
        return any(s == "FAIL" for _, s, _ in self.rows)


# ------------------------------------------------------------------ main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("-D", dest="defines", action="append", default=[],
                    help="OpenSCAD override, same as used for the export (e.g. -D prop_d=55)")
    args = ap.parse_args()
    root = Path(args.root)
    exports, reports = root / "exports", root / "reports"
    reports.mkdir(exist_ok=True)
    p = read_echo(root, reports, args.defines)
    comp = json.loads((root / "components.json").read_text())
    r = Report()

    motors = [(sx * p["motor_ax"], sy * p["motor_ay"]) for sx in (1, -1) for sy in (1, -1)]
    R = p["prop_d"] / 2
    zmax_under_prop = p["prop_plane_z"] - p["prop_vclear_min"]

    # ---- meshes
    meshes = {}
    for name in ("frame", "motor_fit_coupon", "foot"):
        f = exports / f"{name}.stl"
        if not f.exists():
            r.add(f"mesh: {name}", "FAIL", f"{f.name} missing (run tools/build.py)")
            continue
        m = mesh_stats(load_stl(f))
        meshes[name] = m
        ok = m["nonmanifold"] == 0 and m["components"] == 1 and m["volume"] > 0
        r.check(f"mesh: {name}", ok,
                f"{m['triangles']} triangles, non-manifold edges {m['nonmanifold']}, "
                f"parts {m['components']}, volume {m['volume']:.0f} mm³")
        r.check(f"bed contact: {name}", abs(m["bbox_min"][2]) < 1e-3,
                f"lowest z {m['bbox_min'][2]:.3f} mm (must sit on the bed at z=0)")
    fr = meshes.get("frame")
    if fr is not None:
        size = fr["bbox_max"] - fr["bbox_min"]
        r.add("frame envelope", "INFO", f"{size[0]:.1f} × {size[1]:.1f} × {size[2]:.1f} mm (X × Y × Z)")

    # ---- propeller spacing
    gap_x = 2 * p["motor_ax"] - p["prop_d"]
    gap_y = 2 * p["motor_ay"] - p["prop_d"]
    wheelbase = 2 * math.hypot(p["motor_ax"], p["motor_ay"])
    r.check("prop tip gap (adjacent)", min(gap_x, gap_y) >= 4.0,
            f"front/rear pair {gap_x:.1f} mm, left/right pair {gap_y:.1f} mm (min 4.0); "
            f"diagonal wheelbase {wheelbase:.1f} mm")

    # ---- frame vertices under prop discs must stay below the prop plane
    if fr is not None:
        v = fr["vertices"]
        worst = -1e9
        for mx, my in motors:
            d = np.hypot(v[:, 0] - mx, v[:, 1] - my)
            sel = v[d <= R + 1.0]
            if len(sel):
                worst = max(worst, sel[:, 2].max())
        r.check("frame below prop discs", worst <= zmax_under_prop,
                f"highest frame point under any disc z={worst:.1f}; prop plane "
                f"z={p['prop_plane_z']:.1f} (needs ≤ {zmax_under_prop:.1f})")
        # motor socket of one motor must not reach into a neighbouring disc above the plane
        r.check("socket top below prop plane", p["socket_top_z"] <= zmax_under_prop,
                f"socket top z={p['socket_top_z']:.1f}")

    # ---- ESP32 board and MPU vs prop discs
    board = (p["board_x_offset"], 0.0, p["board_l"] / 2, p["board_w"] / 2)
    overlap = max(R - rect_point_dist(*board, mx, my) for mx, my in motors)
    r.add("board plan overlap with prop discs", "INFO",
          f"{max(overlap, 0):.1f} mm deep into the disc (accepted by design if heights clear; "
          f"a stretched X removes it)")
    if overlap > 0:
        r.check("board stack below prop plane", p["board_top_z"] <= zmax_under_prop,
                f"board top incl. parts z={p['board_top_z']:.1f} (needs ≤ {zmax_under_prop:.1f})")
    mpu = (p["mpu_x_offset"], p["mpu_y_offset"], p["mpu_l"] / 2, p["mpu_w"] / 2)
    mpu_over = max(R - rect_point_dist(*mpu, mx, my) for mx, my in motors)
    # the MPU must be >= 3 mm outside every disc in plan, or >= vclear below the prop plane
    h_ok = -mpu_over >= 3.0
    v_ok = p["mpu_top_z"] <= zmax_under_prop
    r.check("MPU vs prop discs", h_ok or v_ok,
            f"MPU footprint {-mpu_over:+.1f} mm outside the nearest disc (need ≥ 3.0) or top "
            f"z={p['mpu_top_z']:.1f} ≤ {zmax_under_prop:.1f}; prop plane z={p['prop_plane_z']:.1f}")

    # ---- battery and feet
    margin = p["batt_bottom_z"] - (-p["foot_h"])
    r.check("feet reach below battery", margin >= 2.0,
            f"foot bottom z={-p['foot_h']:.1f}, battery bottom z={p['batt_bottom_z']:.1f}, margin {margin:.1f} mm")
    batt = (p["batt_slide"], 0.0, p["batt_l"] / 2, p["batt_w"] / 2)
    sock = min(rect_point_dist(*batt, mx, my) for mx, my in motors) - p["socket_or"]
    r.check("battery clear of motors/props", sock >= 1.0,
            f"battery edge to nearest socket {sock:.1f} mm; battery is under the plate, props above")
    r.check("strap slots outside board footprint", p["strap_y"] - p["strap_slot_t"] / 2 >= p["board_w"] / 2 + 0.3,
            f"slot inner edge |y|={p['strap_y'] - p['strap_slot_t'] / 2:.1f}, board half-width {p['board_w'] / 2:.1f} "
            f"(strap never crosses the plate under the board/pins)")
    # openings (strap slots, foot holes) must not be refilled by later geometry
    probe = reports / "probe.stl"
    probe.unlink(missing_ok=True)
    cmd = ["openscad", "-o", str(probe), "-D", 'part="probe"']
    for d in args.defines:
        cmd += ["-D", d]
    res = subprocess.run(cmd + [str(root / "frame.scad")], capture_output=True, text=True)
    empty = "top level object is empty" in res.stderr or not probe.exists() or probe.stat().st_size < 200
    r.check("strap slots and foot holes open (mesh probe)", empty,
            "no frame material inside the slot/hole probe volumes" if empty
            else "frame material found inside a strap slot or foot hole")
    probe.unlink(missing_ok=True)
    feet_span = 2 * p["foot_r"] * math.cos(math.radians(p["arm_angle"]))
    r.add("feet footprint", "INFO", f"foot radius {p['foot_r']:.1f} mm; square side about {feet_span:.1f} mm")

    # ---- header pins and pedestals
    pins = p["header_below_pcb"] > 0
    row_inner = p["header_row_pitch"] / 2 - 1.27
    r.check("pedestal between header rows", p["ped_w"] / 2 + 0.2 <= row_inner,
            f"pedestal half-width {p['ped_w'] / 2:.2f} vs header plastic inner edge {row_inner:.2f}")
    if pins:
        r.check("header pin tips above plate", p["pin_tip_z"] >= p["plate_t"] + 1.0,
                f"pin tips z={p['pin_tip_z']:.1f}, plate top z={p['plate_t']:.1f}")

    # ---- driver adapters
    lay = p["driver_layout"]
    al, aw, ah = p["adapter_l"], p["adapter_w"], p["adapter_h"]
    if lay == "central_bay":
        top = p["plate_t"] + ah
        y_out = p["bay_cy"] + aw / 2
        ok = (not pins) or y_out <= row_inner - 0.5 or top <= p["pin_tip_z"] - 0.5
        r.check("driver bay vs header pins", ok,
                f"adapters span |y| ≤ {y_out:.1f}, top z={top:.1f}; pin rows from |y|={row_inner:.1f}, "
                f"tips z={p['pin_tip_z']:.1f}")
        r.check("driver bay under board", top <= p["board_bottom_z"] - 0.5,
                f"adapter top z={top:.1f}, board underside z={p['board_bottom_z']:.1f}")
        x_out = p["bay_cx"] + al / 2
        r.check("driver bay between pedestals", x_out + 1.0 <= p["board_l"] / 2 - 4.0,
                f"adapters span |x| ≤ {x_out:.1f}", warn_only=True)
    elif lay == "arm_roots":
        a = math.radians(p["arm_angle"])
        r_in, r_out = p["driver_pad_radius"] - al / 2, p["driver_pad_radius"] + al / 2
        corners = [((rr * math.cos(a) - s * aw / 2 * math.sin(a)), (rr * math.sin(a) + s * aw / 2 * math.cos(a)))
                   for rr in (r_in, r_out) for s in (-1, 1)]
        under_board = any(abs(x - p["board_x_offset"]) < p["board_l"] / 2 and abs(y) < p["board_w"] / 2
                          for x, y in corners)
        top = p["arm_t"] + ah
        ok = not under_board or not pins or top <= p["pin_tip_z"] - 0.5
        r.check("arm-root adapters vs board/pins", ok,
                f"under board footprint: {under_board}; adapter top z={top:.1f}, pin tips z={p['pin_tip_z']:.1f}")
        r.check("arm-root adapters vs socket", p["pad_r_out"] + 0.5 <= p["socket_r_in"],
                f"seat outer radius {p['pad_r_out']:.1f}, socket starts {p['socket_r_in']:.1f}")

    # ---- USB access (no frame material in the plug envelope)
    if fr is not None:
        v = fr["vertices"]
        end = p["board_x_offset"] + p["usb_end"] * p["board_l"] / 2
        inbox = (p["usb_end"] * (v[:, 0] - end) > 0.5) & (np.abs(v[:, 1]) < p["usb_plug_w"] / 2) & \
                (v[:, 2] > p["board_bottom_z"] - 1.0) & (v[:, 2] < p["board_top_z"] + 4.0)
        r.check("USB plug envelope clear", not inbox.any(),
                f"{int(inbox.sum())} frame vertices inside the plug box beyond the USB end")

    # ---- printability minima
    noz = p["nozzle"]
    r.check("socket wall ≥ 3 perimeters", p["socket_wall"] >= 3 * noz - 0.05, f"{p['socket_wall']:.2f} mm")
    r.check("arm rib ≥ 3 lines", p["arm_web_t"] >= 3 * noz - 0.05, f"{p['arm_web_t']:.2f} mm")
    r.check("arm strip ≥ 1.2 mm", p["arm_t"] >= 1.2, f"{p['arm_t']:.2f} mm")
    r.check("arm tip ≥ socket notch support", p["arm_w_tip"] >= 3.0, f"{p['arm_w_tip']:.2f} mm")

    # ---- mass
    mass_rows = []
    frame_mass = {}
    for name, m in meshes.items():
        for mat, rho in MATERIALS.items():
            lo = mass_g(m["volume"], m["area"], rho, INFILLS[0])
            hi = mass_g(m["volume"], m["area"], rho, INFILLS[1])
            full = rho * m["volume"] / 1000
            mass_rows.append((name, mat, lo, hi, full))
            if mat == "PETG":
                frame_mass[name] = (lo + hi) / 2

    # ---- CG and AUW (provisional component masses)
    items = []  # (label, mass, x, y, z)
    cm = comp["masses_g"]
    for (mx, my) in motors:
        items.append(("motor", cm["motor_each"], mx, my, 10.0))
        items.append(("prop", cm["prop_each"], mx, my, p["prop_plane_z"]))
    items.append(("battery", cm["battery"], p["batt_slide"], 0, p["batt_bottom_z"] + 5.5))
    items.append(("ESP32 board", cm["esp32_board"], p["board_x_offset"], 0,
                  (p["board_bottom_z"] + p["board_top_z"]) / 2))
    items.append(("MPU module", cm["mpu_module"], p["mpu_x_offset"], p["mpu_y_offset"], p["mpu_top_z"] - 1.5))
    items.append(("drivers + adapters", cm["drivers_and_adapters"], 0, 0, p["plate_t"] + 1.5))
    items.append(("wiring, tape, solder", cm["wiring_tape_solder"], 0, 0, 5.0))
    if fr is not None:
        c = fr["centroid"]
        items.append(("frame (PETG est.)", frame_mass.get("frame", 0), c[0], c[1], c[2]))
    if "foot" in frame_mass:
        a = math.radians(p["arm_angle"])
        for (mx, my) in motors:
            k = p["foot_r"] / math.hypot(mx, my)
            items.append(("foot", frame_mass["foot"], mx * k, my * k, -p["foot_h"] / 2))
    M = sum(i[1] for i in items)
    cg = np.array([sum(i[1] * i[k] for i in items) / M for k in (2, 3, 4)])
    r.check("CG within 2 mm of motor centre (plan)", math.hypot(cg[0], cg[1]) <= 2.0,
            f"CG x={cg[0]:+.2f}, y={cg[1]:+.2f}, z={cg[2]:+.1f} mm from PROVISIONAL masses; "
            f"trim with batt_slide / board_x_offset after weighing", warn_only=True)

    # ---- write report
    L = []
    L.append("# Kubit frame — digital check report\n")
    L.append("**PRELIMINARY, NOT RELEASED.** Generated by `tools/check.py` from the model and "
             "PROVISIONAL dimensions in `params.scad`. Digital checks only: no printed part, "
             "physical fit, stiffness, balance or thrust result is implied.\n")
    if args.defines:
        L.append("Overrides: " + ", ".join(f"`{d}`" for d in args.defines) + "\n")
    L.append("| Check | Result | Detail |\n|---|---|---|")
    for n, s, d in r.rows:
        L.append(f"| {n} | **{s}** | {d} |")
    L.append("\n## Printed-part mass estimate\n")
    L.append(f"Shell model: solid {SHELL_T:.1f} mm skin (≈3 perimeters / 4–5 top-bottom layers), "
             f"remainder at {int(INFILLS[0]*100)}–{int(INFILLS[1]*100)} % infill. Slicer estimate supersedes this; "
             "weighing the print supersedes both.\n")
    L.append("Most frame sections are thinner than two skins (1.6 mm plate, 1.2–1.3 mm walls), so they "
             "print essentially solid and the infill range collapses to the solid value.\n")
    L.append("| Part | Material | Est. mass (g) | 100 % solid (g) |\n|---|---|---|---|")
    for name, mat, lo, hi, full in mass_rows:
        L.append(f"| {name} | {mat} | {lo:.2f}–{hi:.2f} | {full:.2f} |")
    if "foot" in frame_mass:
        L.append(f"\nFrame + 4 feet in PETG ≈ **{frame_mass['frame'] + 4 * frame_mass['foot']:.2f} g** (midpoint).")
    L.append("\n## All-up-weight estimate (PROVISIONAL component masses — weigh every part)\n")
    L.append("| Item | Mass (g) | x | y | z |\n|---|---|---|---|---|")
    agg = {}
    for lab, m_, x, y, z in items:
        a_ = agg.setdefault(lab, [0, 0, 0, 0, 0])
        a_[0] += m_
        a_[1] += 1
        a_[2] += x
        a_[3] += y
        a_[4] += z
    for lab, (m_, n_, x, y, z) in agg.items():
        L.append(f"| {lab}{' ×' + str(n_) if n_ > 1 else ''} | {m_:.2f} | {x/n_:+.1f} | {y/n_:+.1f} | {z/n_:+.1f} |")
    L.append(f"| **Total (AUW est.)** | **{M:.1f}** | CG {cg[0]:+.2f} | {cg[1]:+.2f} | {cg[2]:+.1f} |")
    L.append(f"\nFor a 2:1 thrust-to-weight ratio each motor would need about **{M/2:.1f} g** of static "
             "thrust at loaded battery voltage. Motor thrust has **not** been measured; this is a "
             "requirement, not a prediction.\n")
    L.append(f"Component masses come from `components.json` ({comp['status']}).\n")
    (reports / "checks.md").write_text("\n".join(L) + "\n")

    width = max(len(n) for n, _, _ in r.rows)
    for n, s, d in r.rows:
        print(f"{s:5}  {n:<{width}}  {d}")
    print(f"\nAUW estimate {M:.1f} g; per-motor thrust for 2:1 = {M/2:.1f} g; report: {reports/'checks.md'}")
    return 1 if r.failed else 0


if __name__ == "__main__":
    sys.exit(main())
