"""Explore graded Bernstein elements for the three-material thermal network."""
import clarabel as c, numpy as np, scipy.sparse as sp, json,sys,time
def solve(N,grade,offset,eps):
    h=np.array([(min(i+1,N-i)+offset)**grade for i in range(N)])
    x=np.r_[0,np.cumsum(np.tile(h,3))]/sum(h)
    t=np.ravel(np.c_[x[:-1],(x[:-1]+x[1:])/2]).tolist()+[x[-1]]
    n=len(t); a=n*n
    row=[0,1,2]; col=[n*(n-1),n-1,a+n-1]; data=[1.]*3
    cones=[c.ZeroConeT(3)]
    z=3
    def add(k,y,w,c):
        row.extend((k,k));col.extend((y,w));data.extend((c,-c))
    k=np.array([[16,4,1],[1,16,4],[4,1,16]])
    for i,dx in enumerate(np.diff(x)):
        for j,dy in enumerate(np.diff(x)):
            rs=np.unique(np.sqrt(k[i//N]/k[j//N]))
            for b in (1,-1):
                P=2*(i*n+j)+(1-b)*(n+1)
                U=P+b*n; V=P+b; W=U+b
                Q=U+b*n; R=V+b
                X=b*np.sqrt(dy/dx);Y=1/X
                for p,q,u,v in ((U,P,V,P),(Q,U,W,U),(W,V,R,V)):
                    for r in rs:
                        add(z,p,q,X);add(z,u+a,v+a,Y)
                        add(z+1,p,q,X);add(z+1,u+a,v+a,-Y)
                        add(z+2,u,v,Y*r);add(z+2,p+a,q+a,X/r)
                        z+=3;cones.append(c.SecondOrderConeT(3))
    obj=np.zeros(a*2);obj[a+n*(n-1)]=1
    rhs=np.zeros(z);rhs[0]=1
    opt=c.DefaultSettings()
    opt.verbose=False;opt.max_threads=2;opt.direct_solve_method="qdldl";opt.max_iter=120
    t0=time.time()
    A=sp.csc_matrix((data,(row,col)),shape=(z,a*2))
    sol=c.DefaultSolver(sp.csc_matrix((a*2,a*2)),obj,A,rhs,cones,opt).solve()
    vals=np.reshape(sol.x,(2,n,n))
    vals[0]-=eps*np.array(t)[:,None];vals[1]-=eps*np.array(t)[None,:]
    print(N,grade,offset,len(cones),sol.status,sol.obj_val,round(time.time()-t0,2),flush=True)
    return dict(h=h.tolist(),ctrl=np.rint(1e13*vals).astype(np.int64).tolist())
if __name__=='__main__':
    n,g,o=map(int,sys.argv[1:4])
    q=solve(n,g,o,float(sys.argv[4]))
    with open(sys.argv[5],'w') as f:json.dump(q,f,separators=(',',':'))
