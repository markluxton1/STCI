import sympy as s
u,x,r=s.symbols('u x r')
y=2*((u*u-u+1)**2+x*(u**3-u))/(u*(u-1)**2)
A=(r*r-r+1)**2+x*(r**3-r)-(y/2)*r*(r-1)**2
B=s.Rational(3,2)*(r*r+(x-1-y/2)*r+x+2+y/2)
seq=[2*x**2-2*x*y-y**2/2-4*y,4*x**2+9*x-y/2,4*x**2+2*y,4*x**2-9*x-y/2,2*x**2+2*x*y-y**2/2-4*y]
t=[s.cancel((seq[i+1]-u*seq[i])*(u*(u-1)**2)**2) for i in range(4)]
eq=[s.expand(t[i]*t[j+1]-t[i+1]*t[j]) for i,j in [(0,1),(0,2),(1,2)]]
eq=[s.primitive(f,x)[1] for f in eq]
g=s.factor(s.gcd(s.resultant(eq[0],eq[1],x),s.resultant(eq[0],eq[2],x)))
f28=s.factor_list(g)[1][-1][0]
if __name__=='__main__':
 print('g',s.factor_list(g))
 for f in [u+1,u**2-u+1]:
  def mod(g): return s.rem(g,f,u)
  print('f',f,'eq', [s.factor(mod(j)) for j in eq], 'ys',mod(y.as_numer_denom()[0]))
  print('groebner',s.groebner([f]+[mod(j) for j in eq],x,u))
 print('roots')
 irred=s.polys.polytools.factor_list(f28)
 for p in list(s.primerange(7,80)):
  roots=[k for k in range(2,p-1) if int(f28.subs(u,k))%p==0 and (k*k-k+1)%p]
  for k in roots:
   vals=[s.Poly(g.subs(u,k),x,modulus=p) for g in eq]
   print(p,k,vals[0].gcd(vals[1]).gcd(vals[2]))
