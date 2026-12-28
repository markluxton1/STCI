"""Exact two-chart calculation of jets of the three primitive directions through order five."""
import sympy as s
z,f,g,h,r = s.symbols("z f g h r")
def rd(x):
    x=s.cancel(x)
    u,v=x.as_numer_denom()
    if v.has(r):
        u=s.expand(u*s.invert(v,12*r**2+4*r+3,r))
        v=1
    return s.expand(s.rem(u,12*r**2+4*r+3,r)/v)
def add(*arrays):
    return [rd(sum(terms)) for terms in zip(*arrays)]
def mul(a,b):
    return [rd(sum(a[j]*b[i-j] for j in range(i+1))) for i in range(6)]
def scale(a,x):
    return [rd(b*x) for b in a]
def const(x): return [x]+[0]*5
def inverse(a):
    b=const(rd(1/a[0]))
    for i in range(1,6):
        b[i]=rd(-b[0]*sum(a[k]*b[i-k] for k in range(1,i+1)))
    return b
def calc(t):
    a0,a1,b0,b1=[1,1,-2,-8] if t=='p' else [0,r,1,0]
    A=a0+a1*z
    B=b0+b1*z
    d=s.sympify(a0*b1-a1*b0)
    gamma=96+192*z if t=='p' else 0
    m=[0,0,-gamma,f,g,h]
    U=add([0,A,0,0,0,0],scale(m,-a1/d))
    V=add([0,B,0,0,0,0],scale(m,-b1/d))
    X=add(const(z**4),U,scale(V,3*z/2))
    Y=add(const(z**3),V)
    Xinv=inverse(X)
    W=mul(Y,Xinv)
    W2=mul(W,W)
    W3=mul(W2,W)
    up=scale(add(scale(Xinv,z),scale(W3,-1)),s.Rational(1,2))
    vp=add(mul(add(const(2),scale(W,-3*z)),Xinv),mul(W3,W))
    mp=add(mul(add(const(b1),scale(W,b0)),up),scale(mul(add(const(a1),scale(W,a0)),vp),-1))
    yp=scale(add(scale(up,-b0),scale(vp,a0)),1/d)
    corrections=rd(-z**12*mp[2])
    cp=s.expand(corrections).subs(z,1/z)
    assert s.degree(cp,z)<=1
    gp=add(const(cp.coeff(z,0)),scale(W,cp.coeff(z,1)))
    qp=scale(add(mp,mul(gp,mul(yp,yp))),z**8)
    assert qp[:3]==[0,0,0]
    assert yp[1]==z**(-6)
    items=dict(a=W[1], b=W[2], c=rd(z**6*yp[2]), d=rd(z**6*yp[3]),
               i=rd(qp[3]-f), j=rd(qp[4]-g), k=rd(qp[5]-h))
    for key,value in items.items():
        print(key,'=',value)
    assert not items['i'].has(f,g,h)
    assert not items['j'].has(g,h)
    assert not items['k'].has(h)
    return items
if __name__=='__main__':
    for t in ('p','q'):
        items=calc(t)
        with open('jet_'+t+'.txt','w') as out: print(repr(items),file=out)
