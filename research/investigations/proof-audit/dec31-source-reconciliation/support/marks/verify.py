from sympy import *
from itertools import product,combinations
z,x,y,w,s,t,u,v,S,T=symbols('z x y w s t u v S T')
point={z:s**4,x:s**3*t,y:u*s*t**3,w:v*t**4}
q=u/v
hp=1/v
hm=u**4/v**3
H=z*z*(w-y)-S*x**3
assert expand(H.subs(point)-s**8*t**3*(v*t-(u+S)*s))==0
assert expand(z**2*(T*z*w-x*y)-S*x**4-z**3*w*(T-x/z)-x*H)==0
K=w*w*(z-x)-S*y**3
assert cancel(K.subs(point).subs(s,1).subs(t,q/(q+S*hm)))==0
assert cancel(hp*hm-q**4)==0
a,b,c,d=[cancel(e.subs(point).subs(s,1)) for e in (x/z,w/y,z*y/x**2,y**2/(x*w))]
assert cancel(a*c-b*d)==0 and cancel(b/d-v**2/u**3)==0
assert cancel(a**2/(b*c)-hp)==0
Q=symbols('Q')
for n in [2,3,4,6]:
 values=list(range(1,n+1))
 weights=[Rational(i**2,sum(j**2 for j in values)) for i in values]
 m1=sum(a*b for a,b in zip(values,weights))
 var=sum(b*(a-m1)**2 for a,b in zip(values,weights))
 zz=Poly(cancel(prod(T-a for a in values)*sum(b/(T-a) for a,b in zip(values,weights))),T)
 s1=-zz.nth(n-2)
 s2=s1**2-2*zz.nth(n-3) if n>2 else s1**2
 assert sum(values)-s1==m1 and sum((a-m1)**2 for a in values)-(s2-2*m1*s1+(n-1)*m1**2)==2*var
print('Pencil identities, pair recovery, moment balances verified')
