import sympy as S
from stci_moment_minima import r,pencil
from itertools import combinations
for c in [0,S.Rational(1,10)]:
 W = pencil(c)
 M=S.Matrix([[row.get(key,0) for key in W[-1]] for row in W])
 print('plucker',c,[max(S.degree(M[:i,cols].det(),r) for cols in combinations(range(M.cols),i)) for i in range(1,5)])
U,V,t,h,j,x,y=S.symbols("U V t h j x y")
q=U-V
f=(U-1)+t*(U**2-V**2)-t**2*V*(U**3-V**2)
g=(1+t*U*V)*(U-1)+t*(1+t*U**2)*(U**3-V**2)
assert S.expand((1+t*U**2)**2*f-(1+t*q-t**2*U**2*V)*g-t*q*(U-1)**2)==0
f,g=[i.subs(t,r**5) for i in (f,g)]
for c in [0,1]:
 for sign in [1,-1]:
  tor=[r**6*f**2+(c*r**5+r**9*q)*g,r**10*g**2]
  coeffs=[p for d in tor for p in S.Poly(d,r).all_coeffs()]
  z=S.Matrix([[p.diff(U,i).diff(V,k).subs({U:1,V:sign}) for i,k in [(1,0),(0,1),(2,0),(1,1),(0,2)]] for p in coeffs])
  print('shear',c,sign,'linear & through quadratic',z[:,:2].rank(),z.rank())
  for d in tor:
   l=[S.expand(d.diff(w).subs({U:1,V:sign})) for w in (U,V)]
   if any(l):
    v=S.gcd(*l)
    print([S.cancel(w/v) for w in l])
# triples at U=V=1, A=U^12-V^9, g=1-V, M=w^7 times y or x
for delta in [1,3]:
 a=-r**(-delta)
 b=-r**(-28)-r**(-delta)*(-7+((a-9)/12 if delta==1 else 0))
 p=S.Matrix([[1,a,0,0,0],[0,b,1,a,a*a]])
 print('triple',delta,'deg det',max(S.degree(S.expand(p[:,cols].det()).subs(r,1/r),r) for cols in combinations(range(5),2)))
 # test polynomial kernel relations for inverse-system vectors order d
 for d in [0,1,2,3,24,25,26,27,28]:
  w=S.Matrix([sum(S.Symbol('z%d_%d'%(i,k))*r**k for k in range(d+1)) for i in range(5)])
  v=(w.T-S.Matrix([[w[0],w[2]]])*p)
  eq=[q for u in v for q in S.Poly(S.expand(u*r**28),r).all_coeffs() if q!=0]
  mat=S.linear_eq_to_matrix(eq,sorted(w.free_symbols-{r},key=str))[0]
  assert mat.cols-mat.rank()==max(0,d+1-delta)+max(0,d+1-(28-delta))
 print('tested kernel nullities')
