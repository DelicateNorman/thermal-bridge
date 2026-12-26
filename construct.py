"""Recover positive conductances from prescribed temperature pairs, exactly."""

from fractions import Fraction as Q
from pathlib import Path
import json

from verify import primitive


def solve(a):
    n = len(a)
    assert all(len(row) == n+1 for row in a)
    for i in range(n):
        j = next(j for j in range(i,n) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(n):
            if j != i:
                a[j] = [x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]


def make():
    a,x,d,t,y = [Q(i,1000) for i in (747,71,706,108,0)]
    p = 16*(1+4*x-y)
    b = 1+4*y
    c = (p-b*(17-16*a))/(p+4*b)
    T = {"H":(3,0),"D":(0,3),"Q":(a,2+x),"Z":(d,2+t),"J":(2+c,1+y)}
    edges = [("H","J","C"),("J","Q","A"),("Q","Z","A"),("Z","D","A")]
    for name, points, end in [
        ("P",[(226,0),(51,36)],"Q"),
        ("R",[(266,0),(111,37),(3,73)],"Z"),
    ]:
        prev = "H"
        for i,(h,l) in enumerate(points,1):
            v = name+str(i)
            T[v] = (1+Q(h,1000),2+Q(l,1000))
            edges += [(prev,v,"C" if i==1 else "A"),(v,"D","B")]
            prev = v
        edges.append((prev,end,"C"))

    def row(v,r):
        return [Q((int(i==v)-int(j==v))*(primitive(l,T[i][r])-primitive(l,T[j][r])))
                for i,j,l in edges]

    a = [row(v,r)+[Q(0)] for v in T if v not in ("H","D")
         for r in range(2) if (v,r)!=("J",1)]
    w = solve(a+[row("H",1)+[Q(-1)]])
    assert min(w)>0
    return {"nodes": {v:list(map(str,pair)) for v,pair in T.items()},
            "rods":[[i,j,l,str(weight)] for (i,j,l),weight in zip(edges,w)]}


if __name__ == "__main__":
    Path("network.json").write_text(json.dumps(make(),indent=2)+"\n")
