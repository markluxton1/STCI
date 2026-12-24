"""Algebraic controls for double_attachment.md. Run with Python -B and SymPy."""
import sympy as sy

def match(x,y):
    assert sy.cancel(x-y)==0,sy.factor(x-y)

def positive(x,*variables):
    p=sy.Poly(sy.expand(x),*variables)
    assert all(c>=0 for c in p.coeffs()) and p.eval(dict.fromkeys(variables,0))>0

T,y,z,Q,Y,C,eps=sy.symbols("T y z Q Y C eps")
f=z*T*T+Y*T+z*C+eps
delta=Y*Y-4*z*(z*C+eps)
infty=z+Y*Q+(z*C+eps)*Q**2
match(Q**2*f.subs(T,1/Q),infty)
match((2*z*T+Y)**2-delta,4*z*f)
match((-Y-2*(z*C+eps)*Q)**2-delta,4*(z*C+eps)*infty)
match(2*z/Q+Y-(-Y-2*(z*C+eps)*Q),2*infty/Q)
print("Finite and infinite charts, gluing and perturbation formulas verified.")

J,alpha,k,N,w,rho,n,a,e,u,v,j,i,s=sy.symbols("J alpha k N w rho n a e u v j i s")
b0=(J+alpha*k)/alpha
match(b0*alpha**2/(alpha*k)-2*alpha,J/k-alpha)
local=J*(3-k)/2-alpha
match(b0*(3*alpha-alpha*k)/2-2*alpha,local+alpha*(k-1)*(2-k)/2)
match(J/k-alpha-local,J*(k-1)*(k-2)/(2*k))
smooth=sy.factor(-local.subs({J:alpha*N,k:N}))
match(smooth,alpha*(N-1)*(N-2)/2)
match(smooth-(3*alpha*N/2-alpha),alpha*(N**2-6*N+4)/2)
positive((N*N-6*N+4).subs(N,sy.Rational(21,4)+i),i)
strong=e*(N-1)-N*w/2
match((alpha*N*(3*e-(e+w))/2-alpha*e),alpha*strong)
weak=2*strong-(w-rho)**2
weakN=2*e*(N-1)-(n-rho)**2+(n-2*rho)*N
match(weak.subs(w,n-N),weakN)
t=sy.Rational(21,4)
for lower,E,comparison in [(16*e/9,7,43*e/3-169*e**2/81),(3*e,3,83*e/4-64*e**2/9)]:
    positive((2*e+n-2*rho).subs({n:lower,rho:e/3}).subs(e,E+i),i)
    positive((2*(n-rho)-N).subs({n:lower,rho:e/3,N:t}).subs(e,E+i),i)
    positive((n-rho-N).subs({n:lower,rho:e/3,N:t}).subs(e,E+i),i)
    match(weakN.subs({n:lower,rho:e/3,N:t}),comparison)
    positive(-comparison.subs(e,E+i),i)
assert all(x==4*E for E in range(3,7) for x in range(3*E,4*E+1)
           if x**2%(4*E)==0 and 7*x**2+28*E*E>=32*x*E)
match((n-w)*w+(w-rho)**2,(n-2*rho)*w+rho**2)
match(((n-2*rho)*v+a*rho**2).subs(rho,v/a),v*(n-v/a))
match(strong.subs({N:6-w,e:2})-(10-4*w),w*(w-2)/2)
match((alpha-1)-alpha*w*(2-w)/2,(alpha-2)/2+alpha*(w-1)**2/2)
match(3*(alpha-1)-2*alpha,alpha-3)
print("Both local bounds and all repeated-fiber inequalities verified, including e=2,3,7.")

# Explicit weighted homogeneous examples with isolated critical points.
# For f=z*T²+y^alpha*T+z^(c+1) take weights alpha*c,2*c+1,2*alpha.
# For f=z*T²+y^alpha*T+z*y^c take weights c,2,2*alpha-c.
# Compute both Milnor numbers directly via standard monomials in the Jacobian algebra.
def milnor(poly,vars):
    G=sy.groebner([sy.diff(poly,X) for X in vars],*vars,order="grevlex")
    assert G.is_zero_dimensional
    leaders=[tuple(g.LM(order=G.order).exponents) for g in G.polys]
    def ok(v):
        return not any(all(x>=y for x,y in zip(v,m)) for m in leaders)
    seen={tuple(0 for _ in vars)}
    frontier=list(seen)
    while frontier:
        x=frontier.pop()
        for j in range(len(vars)):
            v=list(x)
            v[j]+=1
            v=tuple(v)
            if v not in seen and ok(v):
                seen.add(v)
                frontier.append(v)
    return len(seen)
for A,c,Z in [(2,1,z),(2,3,z),(3,2,z),(4,4,z),(2,1,y),(2,3,y),(3,2,y),(4,5,y)]:
    if Z==y:
        assert c<2*A
    F=z*T*T+y**A*T+z*Z**c
    Delta=y**(2*A)-4*z*z*Z**c
    # When Z=y and c>=2 the branch is nonreduced and the original critical
    # locus is a curve. Such examples violate the isolated singularity hypothesis.
    if Z==y and c>=2:
        assert all(sy.diff(F,x).subs({y:0,T:0})==0 for x in (T,y,z))
        assert sy.rem(Delta,y**2,y)==0
        print("Excluded nonisolated control",A,str(Z)+"^"+str(c))
        continue
    mf,mx=milnor(F,(T,y,z)),milnor(Delta,(y,z))
    assert mx==mf+1
    if Z==z:
        assert mx==(2*A-1)*(c+1)
    print("alpha",A,"C =",Z**c,"mu_f =",mf,"mu_X =",mx)
