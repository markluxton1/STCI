import sympy as s
a,t,c=s.symbols('a t c')
def mod5(v):return s.series(v,t,0,5).removeO().expand()
def tests(u,v,rev=False):
 if rev:u,v=mod5(v**2/u**3),mod5(v**3/u**4)
 return [s.factor(s.det(s.Matrix([[z.expand().coeff(t,i) for z in (u,v,u*u,m)] for i in range(1,5)]))) for m in [u*v,v*v]]
for u,v in [(1+t,1+a*t),(1+c*t**4,1+t),(1+t,1+c*t**4),(1+t,1+t+t**2+t**3+c*t**4)]:
 P,Q=tests(u,v,True)
 print(u,v,tests(u,v),P,Q)
 if v==1+a*t:
  P,Q=s.cancel(P/(a-1)**4),s.cancel(Q/(a-1)**4/2)
  assert s.gcd(P,Q)==s.gcd(P,P.diff(a))==1
  print(P.subs(a,1))
U=1+2*t
V=1+4*t+2*t**2+(6+c)*t**3
q=mod5(U/V);eta=mod5(U**2/V)
assert s.expand(eta-1-(q-1)**2/2-(s.Rational(1,4)+c/8)*(q-1)**3).as_poly(t).rem(s.Poly(t**4,t)).is_zero
print('cyclic moment confirmed')
