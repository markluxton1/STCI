"""Constant-direction chart expansion for rows two through four, theta=0,1."""
from transitions import *
def chart(theta):
    a=theta
    U=[0,-a,f,g,h,s.Symbol('J')]
    V=[0,1,0,0,0,0]
    X=add(const(z**4),U,scale(V,3*z/2))
    Y=add(const(z**3),V)
    Xinv=inverse(X)
    W=mul(Y,Xinv)
    W2=mul(W,W)
    W3=mul(W2,W)
    up=scale(add(scale(Xinv,z),scale(W3,-1)),s.Rational(1,2))
    vp=add(mul(add(const(2),scale(W,-3*z)),Xinv),mul(W3,W))
    mp=scale(add(up,scale(vp,theta)),z**7)
    yp=scale(vp,z**7)
    assert yp[1]==1
    items=dict(a=W[1], b=W[2], c=yp[2], d=yp[3],i=rd(mp[2]-f),j=rd(mp[3]-g),k=rd(mp[4]-h), l=rd(mp[5]-s.Symbol('J')), b3=W[3], e=yp[4])
    for key,value in items.items():
        print(key,'=',value)
    return items
if __name__=='__main__':
    for i in [0,1]:
        items=chart(i)
        with open('constant_'+str(i)+'.txt','w') as out: print(repr(items),file=out)
