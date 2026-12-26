"""Integer verification on a rectangular grid of quadratic Bernstein triangles."""
from fractions import Fraction
import sys,json
def need(v):
    if not v:raise ValueError('invalid certificate')
def check(data):
    need(type(data) is dict and set(data)=={'h','ctrl'})
    h=data['h']
    need(type(h) is list and h and all(type(x) is int and x>0 for x in h))
    n=len(h)
    need(type(data['ctrl']) is list and len(data['ctrl'])==2)
    F,G=data['ctrl']
    for f in (F,G):
        need(type(f) is list and len(f)==6*n+1)
        for row in f:
            need(type(row) is list and len(row)==6*n+1 and all(type(v) is int for v in row))
    gap=F[-1][0]-F[0][-1]
    need(gap>0)
    bound=Fraction(G[-1][0]-G[0][-1],gap)
    minimum=None
    count=0
    for i,dx in enumerate(h*3):
        for j,dy in enumerate(h*3):
            for s in (1,-1):
                x=2*i+1-s; y=2*j+1-s
                verts=[(x,y),(x+2*s,y),(x,y+2*s)]
                def grad(T,m):
                    a,b=verts[m]
                    def ctrl(k):
                        c,d=verts[k]
                        return T[(a+c)//2][(b+d)//2]
                    return s*dy*(ctrl(1)-ctrl(0)),s*dx*(ctrl(2)-ctrl(0))
                for m in range(3):
                    a,b=grad(F,m)
                    c,d=grad(G,m)
                    need(a<=0 and d<=0)
                    for profile in ((16,1,4),(4,16,1),(1,4,16)):
                        p,q=profile[i//n],profile[j//n]
                        slack=4*p*q*a*d-(p*b+q*c)**2
                        if slack<0:raise ValueError((i,j,s,m,p,q,slack))
                        if minimum is None or slack<minimum:minimum=slack
                        count+=1
    return bound,count,minimum
if __name__=='__main__':
    from pathlib import Path
    need(len(sys.argv)<=2)
    f=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).with_name('upper.json')
    a,b,c=check(json.loads(f.read_text()))
    need(a<Fraction(113,25))
    print('ratio at most',a)
    print('strictly less than 113/25')
    print('corner checks',b,'minimum integer determinant slack',c)
