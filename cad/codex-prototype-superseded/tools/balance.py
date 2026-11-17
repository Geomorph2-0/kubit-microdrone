#!/usr/bin/env python3
"""Mass and CG worksheet. Missing masses are never treated as zero."""
import argparse
import json
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]


def calculate(inputs, verification, preset):
    d=verification["metrics"][preset]
    material=inputs["printed_material"]
    rho=verification["density_g_cm3"][material]
    bx,by=inputs["battery_offset_mm"]
    if abs(bx)>d[12] or abs(by)>d[13]:
        raise ValueError("Battery position outside verified adjustment range")
    positions={"esp32":[0,0,d[3]+d[24]/2],
               "imu":[d[40],d[27]+d[41],d[32]+d[31]/2],
               "battery":[bx,by,-d[11]-d[10]/2],
               "aux_left":[-d[18],0,d[21]-d[19][2]/2],
               "aux_right":[d[18],0,d[21]-d[20][2]/2]}
    for corner,x,y in (("fl",-1,1),("fr",1,1),("rl",-1,-1),("rr",1,-1)):
        positions["motor_"+corner]=[x*d[0]/2,y*d[0]/2,d[37]+d[36]/2]
        positions["prop_"+corner]=[x*d[0]/2,y*d[0]/2,d[5]+d[38]/2]
    mass=0.;moment=np.zeros(3)
    for name,center in (("prototype_frame",None),(f"prototype_spacers_{preset}",[0,0,d[2]+d[34]/2]),
                        ("prototype_legs",[0,0,-d[14]/2])):
        info=verification["meshes"][name]
        m=info["volume_mm3"]/1000*rho
        mass+=m;moment+=m*np.array(info["centroid_mm"] if center is None else center)
    measured=inputs.get("printed_set_measured_mass_g",{}).get(preset)
    if measured is not None:
        if measured<=0:raise ValueError("Measured printed-set mass must be positive")
        moment*=measured/mass;mass=measured
    missing=[]
    for item in inputs["components"]:
        m=item["mass_g"]
        if m is None:
            missing.append(item["name"]);continue
        if not isinstance(m,(float,int)) or not np.isfinite(m) or m<0:
            raise ValueError(f"Invalid mass for {item['name']}")
        xyz=item.get("xyz_mm",positions.get(item.get("position")))
        if xyz is None or len(xyz)!=3 or not np.isfinite(xyz).all():
            raise ValueError(f"Invalid position for {item['name']}")
        mass+=m;moment+=m*np.array(xyz)
    out={"preset":preset,"status":"incomplete" if missing else "estimate; verify physically",
         "known_mass_subtotal_g":round(mass,3),"missing_masses":missing,
         "position_caution":"Default centres are geometric proxies, not measured component mass centres; override xyz_mm as needed.",
         "printed_mass_source":"measured total, geometric distribution" if measured is not None else f"solid-volume {material} estimate"}
    if not missing:
        out["total_mass_g"]=round(mass,3)
        out["cg_xyz_mm"]=(moment/mass).round(3).tolist()
        thrust=inputs.get("total_static_thrust_gf")
        voltage=inputs.get("thrust_test_loaded_voltage_v")
        if thrust is not None:
            if thrust<=0 or voltage is None or voltage<=0:
                raise ValueError("Positive thrust and its loaded test voltage are both required")
            out["static_thrust_to_weight_ratio"]=round(thrust/mass,3)
            out["thrust_test_loaded_voltage_v"]=voltage
            out["flight_status"]="Not established by a static ratio; control authority, sag, heat and dynamics remain to test."
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preset",choices=["test","final"],default="test")
    parser.add_argument("--inputs",type=Path,default=ROOT/"mass_inputs.json")
    args=parser.parse_args()
    result=calculate(json.loads(args.inputs.read_text()),json.loads((ROOT/"reports/verification.json").read_text()),args.preset)
    print(json.dumps(result,indent=2))


if __name__=="__main__":main()
