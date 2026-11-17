#!/usr/bin/env python3
"""Convert third-party STEP models of the ESP32 38-pin DevKit and the
MPU-6050 (GY-521 / HW-123 style) into reference STLs for the assembly ghost.

The STEP files are third-party downloads in ~/Documents/cad-resources (not part
of this repo, not measured parts). Output STLs go to ../reference/ and are
re-oriented into frame coordinates:
    PCB bottom face at z = 0, PCB centred on x = y = 0,
    ESP32: long axis along X, USB end at -X (frame.scad mirrors for usb_end=+1)
    MPU:   long (21 mm) axis along X, header row at -Y.
Zero-volume solids (silkscreen decals) are skipped.

Needs OCP (pip install cadquery-ocp) — kept OUT of the crazyflie .venv.
Usage: python3 tools/step_to_ref.py [cad-resources-dir]
"""
import os
import sys

from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Compound
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.gp import gp_Trsf, gp_GTrsf, gp_Mat, gp_Vec
from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform, BRepBuilderAPI_Transform

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "reference")

# (source relative to resources dir, output name, rotation rows, translation applied
#  in MODEL coordinates before rotation)
#  Rotation rows give frame (X, Y, Z) as combinations of model (x, y, z).
MODELS = [
    # ESP32 model: PCB 28 (x) x 1.5 (y, thickness, bottom y=0) x 55 (z), USB at +z.
    # Frame: X = -z (USB to -X), Y = -x, Z = y.  det = +1 (no mirroring).
    ("esp32-38-pines-esp-wroom-32-1.snapshot.6/PCB_ESP32-38Pines.step",
     "esp32_38pin_ref.stl", ((0, 0, -1), (-1, 0, 0), (0, 1, 0)), (0.0, 0.0, 0.0)),
    # MPU model: PCB x -3.30..17.80, y 10.39..11.53 (thickness), z 8.70..24.45,
    # header row near z = 9.84.  Frame: X = -x, Y = z, Z = y (det = +1), so
    # the header row ends up at -Y and the parts side stays up.
    ("MPU 6050 IMU.STEP",
     "mpu6050_ref.stl", ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), (-7.25, -10.39, -16.575)),
]


def load_solids(path):
    r = STEPControl_Reader()
    if r.ReadFile(path) != 1:
        raise SystemExit(f"cannot read {path}")
    r.TransferRoots()
    shape = r.OneShape()
    b = BRep_Builder()
    comp = TopoDS_Compound()
    b.MakeCompound(comp)
    n = 0
    ex = TopExp_Explorer(shape, TopAbs_SOLID)
    while ex.More():
        p = GProp_GProps()
        BRepGProp.VolumeProperties_s(ex.Current(), p)
        if abs(p.Mass()) > 1e-3:
            b.Add(comp, ex.Current())
            n += 1
        ex.Next()
    return comp, n


def place(shape, rows, shift):
    t = gp_Trsf()
    t.SetTranslation(gp_Vec(*shift))
    g = gp_GTrsf()
    m = gp_Mat(*[float(v) for r in rows for v in r])
    g.SetVectorialPart(m)
    moved = BRepBuilderAPI_Transform(shape, t, True).Shape()
    return BRepBuilderAPI_GTransform(moved, g, True).Shape()


def main():
    res = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Documents/cad-resources")
    os.makedirs(OUT, exist_ok=True)
    for src, name, rows, shift in MODELS:
        comp, n = load_solids(os.path.join(res, src))
        shp = place(comp, rows, shift)
        BRepMesh_IncrementalMesh(shp, 0.05, False, 0.3, True)
        w = StlAPI_Writer()
        w.ASCIIMode = False
        dst = os.path.join(OUT, name)
        w.Write(shp, dst)
        print(f"{name}: {n} solids -> {os.path.getsize(dst)/1e6:.1f} MB")


if __name__ == "__main__":
    main()
