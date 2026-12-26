"""Regenerate the bridge and the two operating states of the 16 rods."""

import json
from fractions import Fraction
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D
from verify import bridge

colors = dict(A="#204566", B="#D56B2B", C="#03867B")
ink = "#142E45"
plt.rcParams.update({"font.size":10, "font.family":"DejaVu Sans","text.color":ink,
                     "axes.labelcolor":ink, "xtick.color":ink, "ytick.color":ink})
fig = plt.figure(figsize=(11,5.0),facecolor="white")
left, right = fig.add_axes([.025,.125,.425,.75]), fig.add_axes([.56,.18,.397,.66])
xy = dict(H=(0,0), P=(2,1.45), J=(1,-.725), Q=(2,-1.45), D=(4,0))
for i,j,l,w in bridge()[1]:
    a,b = np.array(xy[i]),np.array(xy[j])
    left.plot(*zip(a,b),lw=3,c=colors[l])
    if l=="C" and i=="P":
        left.text(2.22,0,"0.83",color=colors[l],weight="bold",ha="left",va="center")
    elif i!="J":
        u,v=(a+b)*.5
        if i=="H" and j=="J":u,v=.37,-.75
        else:v+=.26*np.sign(v)
        left.text(u,v,{("H","J"):"5.80",("H","P"):"3.81",("P","D"):"7.76",
                       ("Q","D"):"3.20"}[i,j],color=colors[l],ha="center",va="center",weight="bold")
for v,(a,b) in xy.items():
    left.add_patch(Circle((a,b),.158,fc=ink if v in ("H","D") else "white",ec=ink,lw=1.7,zorder=3))
    left.text(a,b,v,color="white" if v in ("H","D") else ink,ha="center",va="center",weight="bold")
left.axis("off")
left.set(xlim=(-.35,4.35),ylim=(-1.88,1.88),aspect="equal")
fig.legend([Line2D([],[],color=colors[l],lw=3) for l in colors],
           ["A  constant","B  narrow band","C  high band"],ncols=3,frameon=False,
           loc="lower left",bbox_to_anchor=(.045,.013),fontsize=9,handlelength=1.6)
d = json.loads(Path("network.json").read_text())
points = {v:tuple(float(Fraction(t)) for t in z) for v,z in d["nodes"].items()}
for j in [1,2]:
    right.axvline(j,color="#CAD8E1",ls="--",lw=1)
    right.axhline(j,color="#CAD8E1",ls="--",lw=1)
for i,j,l,w in d["rods"]:
    right.plot(*zip(points[i],points[j]),lw=1.9,color=colors[l],alpha=.87)
for v,(a,b) in points.items():
    right.scatter(a,b,s=36,c=ink,edgecolors="white",linewidths=.7,zorder=5)
    if v in ("J","H","D","Z"):
        right.annotate(v,(a,b),xytext={"J":(6,5),"H":(-24,-1),"D":(7,-1),"Z":(-22,-13)}[v],
                       textcoords="offset points",fontweight="bold")
right.set(xlim=(-.10,3.10),ylim=(-.14,3.14),xticks=range(4),yticks=range(4),
          xlabel="Forward temperature  u",ylabel="Reverse temperature  v")
right.spines[["top","right"]].set_visible(False)
right.spines[["bottom","left"]].set_color("#92A8B6")
for x,t,sub in [(.032,"Six rods   /   4.49151","Forward / reverse flow (H–J–Q in series)"),
                (.531,"Sixteen rods   /   4.50307","Temperature pairs of the ten junctions and terminals")]:
    fig.text(x,.93,t,fontsize=15,weight="bold")
    fig.text(x,.88,sub,fontsize=10,color="#476177")
fig.savefig("bridge.png",dpi=190)
