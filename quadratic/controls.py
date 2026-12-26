from verify import check,Fraction,need,json
from pathlib import Path
from copy import deepcopy

data=json.loads(Path(__file__).with_name("upper.json").read_text())
def reject(a):
    try:
        bound,_,_=check(a)
        need(bound<Fraction(113,25))
    except ValueError:
        return
    raise ArithmeticError("accepted a deliberately insufficient input")

bad=[None,{},[],{"h":[],"ctrl":[]}]
for v in [False,1.0,-1,0,None]:
    a=deepcopy(data);a['h'][0]=v;bad.append(a)
for field in (0,1):
    for i,j in [(1,1),(0,1),(2,0),(79,81),(80,80),(163,169),(240,239)]:
        for sg in (-1,1):
            a=deepcopy(data)
            a['ctrl'][field][i][j]+=sg*10**16
            bad.append(a)
    for v in (True,3.0,'5',None):
        a=deepcopy(data)
        a['ctrl'][field][0][0]=v
        bad.append(a)
a=deepcopy(data);a['ctrl'].reverse();bad.append(a)
for a in bad:reject(a)
print(len(bad),'bad records rejected')
