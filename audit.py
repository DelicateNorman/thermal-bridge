"""Independent physical-unit checks. Run with assertions. SymPy is used for the two solves."""

from fractions import Fraction as F
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import sympy as sp

# Physical coordinate z = 21 theta. The integral below is 21 times
# the integral in theta; consequently the physical flows are 1/21
# of the two readings in the verification file.
cuts = [0, 16, 17, 21]
laws = {"A": [1, 1, 1], "B": [1, 64, 1], "C": [1, 64, 64]}


def band(z):
    return int(z >= 16) + int(z >= 17)


def form(law, i):
    slopes = laws[law]
    a = slopes[i]
    return a, sum((slopes[j]-a)*(cuts[j+1]-cuts[j]) for j in range(i))


def primitive(law, z):
    a, b = form(law, band(z))
    return a*z+b


def recover(data, r):
    ids = sorted(set(data["nodes"])-{"H","D"})
    edges = [(i,j,l,F(w)/{"A":1,"B":4,"C":16}[l]) for i,j,l,w in data["rods"]]
    adj = {i: [] for i in data["nodes"]}
    for i,j,l,w in edges:
        adj[i].append((j,l,w))
        adj[j].append((i,l,w))
    z = dict.fromkeys(ids,0.0)
    z.update(H=21*(1-r),D=21*r)
    # Monotone iteration, exactly invert the three local linear pieces
    # in floating point without consulting any interior certificate temperatures.
    local = {i: [(sum(float(w)*form(l,h)[0] for j,l,w in adj[i]),
                  sum(float(w)*form(l,h)[1] for j,l,w in adj[i])) for h in range(3)]
             for i in ids}
    for sweep in range(10000):
        change = 0
        for i in ids:
            q = sum(float(w)*primitive(l,z[j]) for j,l,w in adj[i])
            for h,(a,b) in enumerate(local[i]):
                zz = (q-b)/a
                if zz <= cuts[h+1]+1e-12:
                    break
            change = max(change,abs(z[i]-zz))
            z[i] = zz
        if change < 2e-13:
            break
    # Infer active bands, then solve in exact rationals and check membership.
    bnd = {i:band(v+1e-9) for i,v in z.items()}
    var = {i:sp.Symbol(i) for i in ids}
    v = dict(var,H=z["H"],D=z["D"])
    def val(l,i):
        a,b = form(l,bnd[i])
        return a*v[i]+b
    eq = [sum(w*(val(l,i)-val(l,j)) for j,l,w in adj[i]) for i in ids]
    M,y = sp.linear_eq_to_matrix(eq,list(var.values()))
    assert M.det() != 0
    v.update(zip(ids,map(F,M.inv()*y)))
    for i,t in v.items():
        assert cuts[bnd[i]] <= t <= cuts[bnd[i]+1]
        assert abs(float(t)-z[i]) < 1e-9
        h = F(data["nodes"][i][r])
        n = min(2,int(h))
        assert t == cuts[n]+(cuts[n+1]-cuts[n])*(h-n)
    q = (-1)**r*sum(w*(primitive(l,v["H"])-primitive(l,v[j])) for j,l,w in adj["H"])
    print("state",r,"sweeps",sweep+1,"physical heat flow",q/21)
    return q


def upper(obj):
    # Reconstruct the differential in a different (oblique) basis:
    # one triangle leg and a diagonal. Compute its symmetric bilinear form
    # by polarization of actual integrated physical current differences.
    src = "grid" in obj
    if src:
        assert "lower-left to upper-right" in obj["triangulation"]
        f,g = [[[F(v) for v in row] for row in obj[k]] for k in ("F","G")]
        z = [21*F(x) for x in obj["grid"]]
    else:
        f,g = obj["fields"]
        m = obj["N"]
        # z in units of 1/m; use integer primitives instead of fractions
        z = [16*j for j in range(m)]+[16*m+j for j in range(m)]+[17*m+4*j for j in range(m+1)]
    n = len(z)-1
    assert z[0]==0 and z[-1]==(21 if src else 21*m)
    count = 0
    for law in laws:
        if src:
            p = [primitive(law,v) for v in z]
        else:
            p = [int(m*primitive(law,F(v,m))) for v in z]

        def cost(A,B):
            i,j = A
            u,v = B
            return (p[i]-p[u])*(f[i][j]-f[u][v])+(p[j]-p[v])*(g[i][j]-g[u][v])

        for i in range(n):
            for j in range(n):
                a,b,c,d = (i,j),(i+1,j),(i+1,j+1),(i,j+1)
                if not src:
                    a,b,c,d = b,c,d,a
                for v in (b,d):
                    x,y,r = cost(a,c),cost(a,v),cost(c,v)
                    assert max(x,y,r)<=0 and (x+y-r)**2<=4*x*y
                    count+=1
    R = F(g[n][0]-g[0][n],f[n][0]-f[0][n])
    assert f[n][0]>f[0][n] and R==(F(8093408603,1246125000) if src else F(9093294719,1999994000))
    print("physical polarization",count,"tests",R)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    obj = json.loads(Path("network.json").read_text())
    ratio = recover(obj,0)/recover(obj,1)
    assert ratio==F(143066860276497990978059928494902,31770988916401966854419269808155)
    print("ratio",ratio)
    upper(json.loads(Path("upper.json").read_text()))
    if len(sys.argv)>1:
        # Optional external comparison only. Read JSON, no archive code.
        with ZipFile(sys.argv[1]) as z:
            upper(json.loads(z.read("certificates/critical.json")))
