"""Independent check in the two outgoing edge directions at each vertex."""
import json
from pathlib import Path

def must(b):
    if not b:raise ArithmeticError("edge check failed")

def audit(d):
    # This test pins the exact mesh and bound of the accompanying addendum.
    must(d['h']==list(range(1,21))+list(range(20,0,-1)))
    F,G=d['ctrl']
    for M in [F,G]:
        must(len(M)==241)
        must(all(len(r)==241 and all(type(x) is int for x in r) for r in M))
    a=F[240][0]-F[0][240]
    b=G[240][0]-G[0][240]
    must(0<a and 526300000000*b==2376764509277*a and 25*b<113*a)
    # Physical temperature scaled by 21*420. Each row holds the three
    # physical conductivities, before the material-dependent rescaling.
    K=[(1,1,1),(1,64,64),(1,1,64)]
    dist=[0]
    for i in range(120):
        dist.append(dist[-1]+(16,1,4)[i//40]*min(i%40+1,40-i%40))
    must([dist[i] for i in range(0,121,40)]==[0,6720,7140,8820])
    checks=0
    for i in range(120):
        for j in range(120):
            A,B,C,D=(i,j),(i+1,j),(i,j+1),(i+1,j+1)
            for tri in [(A,B,C),(D,C,B)]:
                for k,(x,y) in enumerate(tri):
                    F0,G0=F[2*x][2*y],G[2*x][2*y]
                    def inc(a,b):
                        return (dist[a]-dist[x],dist[b]-dist[y],
                                F[x+a][y+b]-F0,G[x+a][y+b]-G0)
                    u,v,f,g=inc(*tri[(k+1)%3])
                    U,V,h,l=inc(*tri[(k+2)%3])
                    must(u*V-v*U!=0)
                    for p,q in zip(K[i//40],K[j//40]):
                        L=p*u*f+q*v*g
                        R=p*U*h+q*V*l
                        M=p*(u*h+U*f)+q*(v*l+V*g)
                        must(L<0 and R<0 and 4*L*R>M*M)
                        checks+=1
    print(checks,"strict matrix tests in physical coordinates passed")

if __name__=='__main__':
    audit(json.loads(Path(__file__).with_name("upper.json").read_text()))
