"""Mixed degree five, one excess. All A in chart A(0)!=0 and P(0)!=0."""
from p1 import *
from bires import integer
def initialize():
    a0=2*y-24+4*(1-4*r)*x
    b0=6-8*r-(1-2*r)**2*x
    P=1+r*z
    A=P**2*(16+a0*z+y*z**2+b0*z**3)
    S=w+t*z
    print('begin',flush=True)
    data=graph(1,A,S*P,R.one,5,2,0)
    assert not any(data[0][2])
    eq=[v[2][0] for v in data[1:]]
    print('graph',[(len(p),len(q),list(map(len,miss))) for p,q,miss in data],flush=True)
    jets=[evaljet(reverse(U,5*(i+1)+2*i-7*(i+1)),-r,3) for i,(F,U,missing) in enumerate(data)]
    F,G,H,J=jets
    alpha=evaljet(reverse(A,5),-r,3)[2]
    def pair(U,V,k):return sum(U[i]*V[k-i] for i in range(k+1))
    def trp(U,V,W,k):return sum(U[i]*pair(V,W,k-i) for i in range(k+1))
    Qa=pair(F,H,0)-pair(G,G,0)
    Qb=pair(F,H,1)-pair(G,G,1)
    D=[trp(F,F,J,k)-3*trp(F,G,H,k)+2*trp(G,G,G,k) for k in range(3)]
    print('open',s.factor(F[0].as_expr()),s.factor(alpha.as_expr()),flush=True)
    print('j',list(map(len,D)),flush=True)
    with open('mixedp1.txt','w') as out:
        for q in [A,F[0],G[0],alpha]+eq+[Qa,Qb]+D:out.write(m2(integer(q) if q else q)+'\n')
if __name__=='__main__':initialize()
