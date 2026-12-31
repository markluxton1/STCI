import itertools as it
import sympy as s
xs=s.symbols('x0:4')
x,y,z,w=xs; H=sum(xs)
Q=H**2+x*z+3*x*w+3*y*z+y*w+z*w
t=s.Symbol('t')
F=Q+t*y*H-2*t**2*y**2
A=s.hessian(F,xs)
det=[A.extract(i,i).det() for j in range(1,5) for i in it.combinations(range(4),j)]
co=s.Poly(s.expand(F),*xs).coeffs()
mix=[s.hessian(F.subs({xs[j]:0 for j in range(4) if j not in i}).subs(xs[i[0]],-sum(xs[k] for k in i[1:])),[xs[k] for k in i[1:]]).det() for j in (2,3,4) for i in it.combinations(range(4),j)]
E=list(it.combinations(range(4),2))
P=s.symbols("p01 p02 p03 p12 p13 p23")
N=s.zeros(4,6)
for k,(i,j) in enumerate(E):N[i,k]=1;N[j,k]=-1
ch=s.expand(F.subs(dict(zip(xs,N*s.Matrix(P)))))
reduced=s.expand(ch.subs(P[2]*P[3],P[1]*P[4]-P[0]*P[5]))
S=s.Poly(reduced,*P)
a=s.symbols("a0:4");b=s.symbols("b0:4")
pts=[(-1)**k*s.Matrix([[1,1,1,1],a,b])[:,[j for j in range(4) if j!=k]].det() for k in range(4)]
B=s.Poly(F.subs(dict(zip(xs,pts))),*a,*b)
print("det",det,"\nmixed",mix,"\nchow",reduced)
print("counts",list(map(len,(det,co,mix,S.coeffs(),B.coeffs()))))
for name,fam in (('det',det),('co',co),('mix',mix),('chow',S.coeffs()),('Stiefel',B.coeffs())):
 d=set(fam)
 assert not (0 in d)
 print(name,'zeros at 0',[p for p in fam if p.subs(t,0)==0])
 print('other zeros in +/-0.20',[(p,s.Poly(p,t).intervals(inf=-s.Rational(1,5),sup=s.Rational(1,5))) for p in d if s.Poly(p,t).count_roots(-s.Rational(1,5),s.Rational(1,5))>int(p.subs(t,0)==0)])
