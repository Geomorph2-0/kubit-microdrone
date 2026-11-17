#!/usr/bin/env python3
"""Generate a physical-size vector angle scale and matching preview."""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/microdrone-matplotlib")
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

out=Path(__file__).resolve().parent
fig=plt.figure(figsize=(160/25.4,185/25.4),facecolor="white")
ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,160); ax.set_ylim(185,0)
ax.set_aspect("equal"); ax.axis("off")
ax.text(80,7,"SG90 TRAVEL MEASUREMENT",ha="center",fontsize=11,weight="bold")
ax.text(80,13,"View along shaft / clockwise readings increase",ha="center",fontsize=8)
cx,cy=80,88
def point(deg,radius):
    a=math.radians(deg)
    return cx+radius*math.sin(a),cy-radius*math.cos(a)
ax.add_patch(Circle((cx,cy),60,fill=False,lw=.6))
for deg in range(360):
    start=53 if deg%10==0 else 56 if deg%5==0 else 58
    p,q=point(deg,start),point(deg,60)
    ax.plot([p[0],q[0]],[p[1],q[1]],color="#172c3b",lw=.8 if deg%10==0 else .4)
    if deg%10==0:
        x,y=point(deg,67)
        ax.text(x,y,str(deg),ha="center",va="center",fontsize=8)
ax.plot([cx-7,cx+7],[cy,cy],color="#172c3b",lw=.6)
ax.plot([cx,cx],[cy-7,cy+7],color="#172c3b",lw=.6)
ax.add_patch(Circle((cx,cy),4,fill=False,lw=.6,ls="--"))
ax.text(cx,cy+17,"Align center with output shaft",ha="center",fontsize=8)
ax.text(cx,cy+22,"Dashed circle: optional opening",ha="center",fontsize=7)
ax.text(80,160,"Keep scale fixed and pointer free of contact.",ha="center",fontsize=8)
ax.plot([30,130],[168,168],color="black",lw=1)
for x in [30,130]:ax.plot([x,x],[166,170],color="black",lw=1)
ax.text(80,175,"100 mm check bar",ha="center",fontsize=9)
ax.text(80,181,"Print at 100% / actual size. Verify with a ruler.",ha="center",fontsize=8)
fig.savefig(out/"protractor.svg")
fig.savefig(out/"protractor.png",dpi=180)
plt.close(fig)
print(out/"protractor.svg")
