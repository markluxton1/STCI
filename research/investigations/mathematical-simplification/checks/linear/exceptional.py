import sympy as s
t,e,m=s.symbols("t e m")
a,b,c,d=s.Rational(1,2),s.Rational(1,4),s.Rational(1,2),s.S.One
g=t-1
delta=a*d-b*c
beta=3*t*(t+1)/(8*g)
u=(a+b*t)*e-b*m/delta
v=(c+d*t)*e-d*m/delta
y=t**3+v
w=t**4+u+3*t*v/2
K=s.expand(v+y**3-t*w**2-2*(y**2-t**2*w)+(1+t-y-w)*(t*y-w))
K2=sum(c*e**i*m**j for (i,j),c in s.Poly(K,e,m).terms() if i+2*j<=2)
assert s.cancel(K2+2*(t**3-1)*g*(m-beta*e**2))==0
w=w.subs(m,beta*e**2)
y=y.subs(m,beta*e**2)
T=y/w;U=(t/w-T**3)/2;V=2/w+T**4-3*t*T/w
E=(-c*U+a*V)/delta
L=w**2*T**3*E/(1-T)
assert s.cancel(L.subs(e,0))==0
assert s.cancel(L.diff(e).subs(e,0)-1/g)==0
r=s.cancel(L.diff(e,2).subs(e,0)*g**2/2)
assert s.expand(r).coeff(t,-1)==-s.Rational(1,2)
print('weighted cubic',s.factor(K2))
print('residue expression',s.factor(r))
