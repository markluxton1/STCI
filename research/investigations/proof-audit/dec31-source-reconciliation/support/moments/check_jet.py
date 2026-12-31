# Direct evaluation on generic length-four subschemes over QQ(r), independent of the chart at infinity.
import sys
import stci_m4 as m
from stci_m4 import r,sp
from sympy.polys.matrices import DomainMatrix
def check(p,h,kap,theta,n):
    o=m.classify(p,h,kap,theta)
    i,j=o['bezout'];A,B=o['A'],o['B']
    ta=sp.cancel(theta).as_numer_denom()[1]
    S=sp.Poly
    # epsilon replaced by A*ta*epsilon
    g=[0,A*ta,0,0];f=[0,0,B*A*ta**2,sp.cancel(A*theta*ta**3)]
    M=[p+0*r for x in range(4)]
    y=[S(2*(p*g[t]-j*f[t])+(r**3 if not t else 0),r) for t in range(4)]
    w=[S((3*r*p+h)*g[t]+(i-3*r*j)*f[t]+(r**4 if not t else 0),r) for t in range(4)]
    def mul(q,j):
        return [sum(q[k]*j[t-k] for k in range(t+1)) for t in range(4)]
    v=[S(1,r),S(0,r),S(0,r),S(0,r)]
    out=[]
    for a in range(n+1):
        u=v
        for b in range(n+1-a):
            for c in range(n+1-a-b):
                out.append({(j,deg[0]+c):k for j,L in enumerate(u) for deg,k in L.as_dict().items()})
            u=mul(u,w)
        v=mul(v,y)
    cols=list(set().union(*out)); mat=[[row.get(k,0) for k in cols] for row in out]
    rk=DomainMatrix.from_list_sympy(len(mat),len(cols),mat).rank()
    print('p,h,kap',p,h,kap,'n',n,'jet rank',rk,'expected',16*n+o["chi"])
    assert rk==16*n+o['chi']
for p,h,k,th in [(0,1,0,0),(1,-r,0,0),(1,1,3/(2*r*(r-1)),0),(1,1,3*(r**2-r+2)/(2*(r**2-r+1)**2),-(r**3-3*r**2+6*r-8)/2),(1,0,0,0),(1+r,-4-r,3*r/2+3,0),(1+r**2,1+r**4,1,0)]:
    check(p,h,k,th,12)
