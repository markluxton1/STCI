from p1 import *
def m4A():
    d=r*(2*r-1)
    beta0=1-8*r**3+16*r**4
    dx=-d*(24*r**2-64*r**3)+beta0*(1-4*r)
    dy=-beta0*d+r*dx
    A=(z**4+8*z+16)*d**2+z*(z+2)*(dx+dy*z)
    assert not any(evaljet(reverse(A,4),-r,2))
    return A
def strip(q,pl):
    if not q: return q
    for p in pl:
        while q:
            b,rem=q.div(p)
            if rem: break
            q=b
    return q
def m4():
    aa,bb=4,3
    A=m4A()
    S=bform([w,t,m,n])
    P=1+r*z
    data=graph(1,A,S*P,R.one,aa,bb+1,0,free={3:[R.zero]})
    alpha=evaljet(reverse(A,4),-r,3)[2]
    gaps=[q for item in data for q in item[2] if q]
    jets=[evaljet(reverse(U,aa*(i+1)+(bb+1)*i-7*(i+1)),-r,3) for i,(F,U,missing) in enumerate(data)]
    F,G,H,J=jets
    print('orders', list(map(len,F)),list(map(len,G)),list(map(len,H)),list(map(len,J)),flush=True)
    print('F0,alpha',s.factor(F[0].as_expr()),s.factor(alpha.as_expr()),flush=True)
    def pair(U,V,k):return sum(U[i]*V[k-i] for i in range(k+1))
    def trp(U,V,W,k):return sum(U[i]*pair(V,W,k-i) for i in range(k+1))
    Qa=pair(F,H,0)-pair(G,G,0)
    Qb=pair(F,H,1)-pair(G,G,1)
    D=[trp(F,F,J,k)-3*trp(F,G,H,k)+2*trp(G,G,G,k) for k in range(3)]
    # constant free term of J has no first or second derivative in upper chart
    C=[F[0]**2*D[k]-pair(F,F,k)*D[0] for k in range(1,3)]
    pl=gaps+[Qa]+C
    with open('excess4.m2','w') as out:
        out.write('R=QQ[w,t,m,n,r]\n')
        out.write('L=ideal('+m2(alpha)+')\n')
        out.write('I='+ideal(pl)+'\n')
        out.write('D='+m2(G[0]*F[0])+'\n')
        out.write('I=L+ideal((gens I)%L)\n')
        out.write('print(dim saturate(I,D%L))\n')
if __name__=='__main__':m4()
