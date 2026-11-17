#!/usr/bin/env python3
"""Export STLs and previews for the Kubit frame, then run tools/check.py.

Usage: python3 tools/build.py [-D name=value ...]
  -D overrides are passed to OpenSCAD for every part (e.g. -D prop_d=55).
Outputs: exports/*.stl, previews/*.png, reports/checks.md. Exit 1 on any FAIL.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = {"frame": ("frame.scad", ['part="frame"']),
         "motor_fit_coupon": ("motor_fit_coupon.scad", []),
         "foot": ("foot.scad", [])}
VIEWS = {  # name: (file, defines, camera rot x,y,z, projection)
    "assembly_iso": ("frame.scad", ['part="assembly"'], "60,0,35", "p"),
    "assembly_top": ("frame.scad", ['part="assembly"'], "0,0,0", "o"),
    "assembly_side": ("frame.scad", ['part="assembly"'], "90,0,0", "o"),
    "assembly_front": ("frame.scad", ['part="assembly"'], "90,0,90", "o"),
    "frame_iso": ("frame.scad", ['part="frame"'], "55,0,25", "p"),
    "frame_top": ("frame.scad", ['part="frame"'], "0,0,0", "o"),
    "coupon_top": ("motor_fit_coupon.scad", [], "0,0,0", "o"),
}


def run(cmd):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        sys.stderr.write(res.stderr)
        raise SystemExit(f"failed: {' '.join(cmd)}")
    for line in res.stderr.splitlines():
        if "WARNING" in line or "ERROR" in line:
            print("  openscad:", line)


def main():
    extra = []
    args = sys.argv[1:]
    while args:
        a = args.pop(0)
        if a == "-D" and args:
            extra += ["-D", args.pop(0)]
    for d in ("exports", "previews", "reports"):
        (ROOT / d).mkdir(exist_ok=True)
    for name, (src, defs) in PARTS.items():
        print(f"export {name}.stl")
        cmd = ["openscad", "-o", str(ROOT / "exports" / f"{name}.stl")]
        for d in defs:
            cmd += ["-D", d]
        run(cmd + extra + [str(ROOT / src)])
    for name, (src, defs, rot, proj) in VIEWS.items():
        print(f"render previews/{name}.png")
        cmd = ["openscad", "-o", str(ROOT / "previews" / f"{name}.png"), "--imgsize=1200,900",
               f"--camera=0,0,0,{rot},200", "--viewall", "--autocenter", f"--projection={proj}",
               "--colorscheme=Tomorrow"]
        for d in defs:
            cmd += ["-D", d]
        run(cmd + extra + [str(ROOT / src)])
    return subprocess.call([sys.executable, str(ROOT / "tools" / "check.py")] + extra)


if __name__ == "__main__":
    sys.exit(main())
