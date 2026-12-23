"""Run with Python 3 and SymPy. All matrix and polynomial checks are exact."""
import sympy as S
from math import gcd

U,V,r,s,t,hvar,jvar = S.symbols("U V r s t H J")
h, j, q0 = U-1, U**3-V**2, U-V
f0, f1, f2 = h, U**2-V**2, -V*j
f = f0+t*f1+t**2*f2
g = (1+t*U*V)*h+t*(1+t*U**2)*j
assert S.expand((1+t*U**2)**2*f-(1+t*q0-t**2*U**2*V)*g-t*q0*h**2)==0

def pencil(sign, n):
    # Contracted ends (f,t^3), (f_rev,sigma^3), truncated transversely
    # at the known length n. Bases are powers of the end variable times jets.
    basis = [(i,d-i) for d in range(n) for i in range(d+1)]
    b = len(basis)
    x,y = S.symbols('x y')
    mon = [(U-1)**i*(V-sign)**l for i,l in basis]
    def mul(P):
        p = S.Poly(P.subs({U:1+x,V:sign+y}),x,y).as_dict()
        return S.Matrix(b,b,lambda a,c:p.get((basis[a][0]-basis[c][0],
                                               basis[a][1]-basis[c][1]),0))
    N = S.Matrix([[0,0,0],[1,0,0],[0,1,0]])
    kron = S.kronecker_product
    def end(coeff):
        return sum((kron(N**i,mul(c)) for i,c in enumerate(coeff)), S.zeros(3*b))
    relations = S.diag(end([f0,f1,f2]),end([f2,f1,f0]))
    def quotient(d):
        ev = S.zeros(6,d+1)
        for i in range(3):
            ev[i,i] = ev[3+i,d-i] = 1
        matrix = relations.row_join(kron(ev,S.eye(b)))
        return S.Matrix.hstack(*matrix.T.nullspace()).T
    P,Q,R,T = [quotient(d) for d in range(2,6)]
    dims = [P.rows,Q.rows,R.rows,T.rows]
    assert dims == ([6,3,1,0] if sign==1 else [4,2,1,0])
    # Section of the quotient vector space defining E_2.
    piv = list(P.rref()[1])
    lift = S.eye(6*b)[:,piv]*P[:,piv].inv()
    def annihilator(a,beta):
        # Linear form a*t+beta*s in the two homogeneous coordinates.
        L = kron(S.diag(a*N+beta*S.eye(3),a*S.eye(3)+beta*N),S.eye(b))
        assert (Q*L*(S.eye(6*b)-lift*P)).is_zero_matrix
        K = S.Matrix.hstack(*(Q*L*lift).nullspace())
        assert K.cols==n
        def action(M):
            return (P*kron(S.eye(6),mul(M))*lift*K).reshape(P.rows*n,1)
        A = S.Matrix.hstack(*(action(M) for M in mon))
        assert A.rank()==n
        return [S.factor((S.Matrix([mon])*v)[0]) for v in A.nullspace()]
    for a,beta in [(1,-t),(1,0),(0,1)]:
        ann = annihilator(a,beta)
        lines = S.Matrix([[S.diff(P0,U).subs({U:1,V:sign}),
                           S.diff(P0,V).subs({U:1,V:sign})] for P0 in ann])
        # dh=dU and dj=3dU-2 sign dV. Test the recovered linear ideal.
        l,m = (a,-beta) if sign==1 else (a*(a+beta),-beta*(a-beta))
        assert lines.col_join(S.Matrix([[l+3*m,-2*sign*m]])).rank()==1
        assert lines.rank()==1
        print("mark", sign, "defects", dims, "linear ideal in (h,j)", (l,m))

pencil(1,3)
pencil(-1,2)
# At p_+, recover t from the generic lowest pieces at c=0 and c!=0.
H,J = hvar,jvar
L = H+t*J
fl,gl,ql = (1-t)*L,(1+t)*L,(J-H)/2
def monic(P):
    return S.Poly(P,H,J,domain=S.QQ.frac_field(t,r)).monic()
assert monic(fl**2+r**3*ql*gl).gcd(monic(gl**2))==monic(L)
assert monic(gl)==monic(L)
assert S.det(S.Matrix([[1,t],[-1,1]]))==1+t
assert S.Poly(s**5-r**5,s).gcd(S.Poly(s**3-r**3,s)).monic().as_expr()==s-r
assert gcd(5,3)==1
# Double-mark critical points in the compressed parameter.
assert S.cancel(S.diff(t*(1+t)/(1-t),t)*(1-t)**2)==1+2*t-t**2
# (8,8) pair. Opposite chart at the single mark (1,1), mod (f^2,g).
x = S.symbols('x')
q = 1+x/4 # V=1-x and q^4=1/V
A = S.expand((q*r)**4+(q*r)**5)
a,b = A.coeff(x,0), A.coeff(x,1)
assert S.expand(a-r**4-r**5)==0
assert S.cancel((4*b-4*a)/(5*a-4*b))==r
assert S.factor(S.diff(r**4+r**5,r))==r**3*(5*r+4)
print("Shear, critical points and noncyclic (8,8) checks passed.")

# Direct fiber check with the full ideal at p_+. A length-12 quotient
# is killed by m^12. The rank test keeps every monomial of degree <12.
def check_shear_fiber(value, c):
    X,Y = S.symbols('X Y')
    tau = value**5
    sub = {U:1+X,V:1+Y,t:tau}
    F,G = f.subs(sub),g.subs(sub)
    basis = [(i,d-i) for d in range(12) for i in range(d+1)]
    index = {v:i for i,v in enumerate(basis)}
    def columns(poly, monomials):
        terms = S.Poly(poly,X,Y,domain=S.QQ).as_dict()
        entries = {}
        for col,(a,b) in enumerate(monomials):
            for (i,j),coeff in terms.items():
                if a+b+i+j<12:
                    entries[index[(a+i,b+j)],col] = coeff
        return S.SparseMatrix(len(basis),len(monomials),entries)
    A = S.Rational(c,value)+value**3*(X-Y)
    rel = columns(F**2 + A*G,basis).row_join(columns(G**2,basis))
    obs = S.Matrix.hstack(*(columns(p,[(0,0)]) for p in (G,(X-Y)*G,-F**2)))
    from sympy.polys.matrices import DomainMatrix
    mat = DomainMatrix.from_Matrix(rel.row_join(obs)).to_field()
    reduced,pivots = mat.rref()
    assert len(pivots)==len(basis)-12+2
    assert pivots[-2:]==(rel.cols,rel.cols+1)
    coeff = reduced.to_Matrix()[len(pivots)-2:len(pivots),-1]
    assert coeff == S.Matrix([S.Rational(c,value),value**3])
    print("shear at r =",value,"c =",c,"recovered coefficients",tuple(coeff))
for c in (0,1):
    check_shear_fiber(2,c)
