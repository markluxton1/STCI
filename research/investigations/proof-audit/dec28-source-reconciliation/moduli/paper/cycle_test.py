"""Existence over the algebraic closure of QQ for a prescribed rational cycle.

Standalone, requires SymPy. No equations or plane samples are input. A triple
(u,v,n) means n copies of C=[1:r:u*r**3:v*r**4]. Run 'python cycle_test.py'.

    from cycle_test import exists, decision_system
    from sympy import Rational
    marks = [(1,1,2), (1,-Rational(1,2),1)]
    print(exists(3,4,marks))    # True
    F,G,variables,stream = decision_system(3,4,marks)
    for equation in stream:    # each is to be set to zero
        print(equation)

The general test constructs a Sylvester determinant inequation via an auxiliary
inverse variable and coefficient equations for transverse rank minors. It then
tests the unit ideal over QQ. An affirmative answer need not give rational
equations. The stream lets you inspect or export equations without computing
a Groebner basis. WARNING: even generating the minors can be unmanageable at
larger multiplicities. This is a finite procedure, not a practical bound.

By default a reduced cycle or the small-deletion range a>=4 and
7*(sum(n)-number of marks) <= 4*a-8 (a<=b) uses linear reconstruction.
The latter shortcut uses the reconstruction theorem in the accompanying note.
Set use_shortcut=False to use the direct polynomial test independently.
"""
from fractions import Fraction
from itertools import combinations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

z, x, y, w, r, U, V = sp.symbols("z x y w r U V")


def _number(c, positive=False):
    if isinstance(c, bool) or not isinstance(c, (int, Fraction, sp.Rational)):
        raise ValueError("Use exact rational inputs.")
    c = sp.Rational(c)
    if positive:
        if c.q != 1 or c <= 0:
            raise ValueError("Use positive integral degrees and multiplicities.")
        return int(c)
    if not c:
        raise ValueError("Use nonzero coordinates.")
    return c


def _inputs(a,b,cycle):
    a,b = sorted((_number(a,True), _number(b,True)))
    marks = [(_number(u), _number(v), _number(n,True)) for u,v,n in cycle]
    if len({(u,v) for u,v,n in marks}) != len(marks):
        raise ValueError("Combine repeated marks before calling this test.")
    if a*b != 4*sum(n for u,v,n in marks):
        raise ValueError("Degree mismatch: require a*b = 4*sum(n_i).")
    return a,b,marks


def _basis(d,marks):
    # The restriction of a monomial has a single power of r. Its weight
    # block has at most one monomial on the line L : z=w=0.
    blocks = {}
    for i in range(d+1):
        for j in range(d-i+1):
            for k in range(d-i-j+1):
                blocks.setdefault(i+3*j+4*k, []).append((i,j,k))
    result = []
    for block in blocks.values():
        A = sp.Matrix([[u**j*v**k for i,j,k in block] for u,v,n in marks])
        mons = [z**(d-i-j-k)*x**i*y**j*w**k for i,j,k in block]
        for vcol in A.nullspace():
            result.append(sum(c*M for c,M in zip(vcol,mons) if c))
    return result


def _binary_pair(A,B):
    # A weight basis restricts to scalar monomials. Basepoint-freeness of
    # B on L is equivalent to both pure powers occurring in this basis.
    F = next((f for f in A if f.subs({z:0,w:0}) != 0), None)
    Gx = next((g for g in B if g.subs({z:0,w:0,y:0}) != 0), None)
    Gy = next((g for g in B if g.subs({z:0,w:0,x:0}) != 0), None)
    if F is None or Gx is None or Gy is None:
        return None
    return F,Gx+Gy


def _rows(F,G,u,v,n,domain):
    # Nonzero rows of the transpose of [mult_F mult_G] in the truncated
    # quotient. The constant column vanishes since both forms contain C.
    mon = {(i,d-i): d*(d+1)//2+i-1 for d in range(1,n) for i in range(d+1)}
    rows = []
    for H in (F,G):
        h = H.subs({z:1, x:r, y:u*r**3+U, w:v*r**4+V})
        coeff = sp.Poly(h, U,V,domain=domain).rep.to_dict()
        if (0,0) in coeff:
            raise ArithmeticError("The input linear system missed a mark.")
        for i in range(n-1):
            for j in range(n-1-i):
                row = {mon[p+i,q+j]: c for (p,q),c in coeff.items() if p+q+i+j<n}
                if row:
                    rows.append(row)
    return rows,len(mon)


def recover_support(a,b,support):
    """Reconstruct from *unweighted* distinct positions in the uniqueness range.

    Returns (weighted_marks, F, G) or None over QQ for rational positions.
    The proof of uniqueness and completeness uses pages 9 and 23.
    """
    a,b=sorted((_number(a, True),_number(b, True)))
    if (a*b)%4:
        return None
    positions=[(_number(u),_number(v)) for u,v in support]
    if not positions or len(set(positions))!=len(positions):
        raise ValueError("Use distinct nonempty positions.")
    k=(a*b)//4-len(positions)
    if k<0:
        return None
    if k and (a<4 or 7*k>4*a-8):
        raise ValueError("Beyond guaranteed uniqueness range.")
    marks=[(u,v,1) for u,v in positions]
    A=_basis(a,marks)
    B=A if a==b else _basis(b,marks)
    pair=_binary_pair(A,B)
    if pair is None:
        return None
    F,G=pair
    weighted=[]
    P=sp.QQ.poly_ring(r)
    for u,v in positions:
        rows,width=_rows(F,G,u,v,k+1,P)
        rank=0
        if rows:
            M=DomainMatrix(dict(enumerate(rows)),(len(rows),width),P)
            rank=len(M.rref_den(method="FF")[2])
        weighted.append((u,v,width+1-rank))
    if 4*sum(n for u,v,n in weighted)!=a*b:
        return None
    return weighted,F,G


def _rank_check(F,G,marks):
    # Same exact local test as pair_test.py, using a fraction-free rank.
    P = sp.QQ.poly_ring(r)
    for u,v,n in marks:
        if n == 1:
            continue
        rows,width = _rows(F,G,u,v,n,P)
        if rows:
            A = DomainMatrix(dict(enumerate(rows)), (len(rows),width), P)
            rank = len(A.rref_den(method="FF")[2])
            if width+1-rank < n:
                return False
    return True


def _resultant(F,G,a,b):
    # Homogeneous binary resultant. Keep the full degrees, including zeros.
    rows = []
    for form,d,count in [(F,a,b), (G,b,a)]:
        p = sp.Poly(form.subs({z:0,w:0}), x,y)
        coeff = [p.coeff_monomial((i,d-i)) for i in range(d+1)]
        for j in range(count):
            rows.append([0]*j + coeff + [0]*(count-1-j))
    return sp.Matrix(rows).det(method="domain-ge")


def _equations(F,G,a,b,marks,params,inverse):
    yield inverse*_resultant(F,G,a,b)-1
    P = sp.QQ.poly_ring(r,*params)
    for u,v,n in marks:
        if n == 1:
            continue
        rows,width = _rows(F,G,u,v,n,P)
        size = (width+1)-n+1  # one above maximal allowed rank
        if len(rows) < size:
            continue
        # Stream rather than retaining all minors at once. Each determinant
        # must vanish identically in r, so take all its coefficients over QQ.
        M = sp.SparseMatrix(len(rows), width,
                            {(i,j): P.to_sympy(c) for i,row in enumerate(rows)
                             for j,c in row.items()})
        for I in combinations(range(len(rows)),size):
            cols = sorted(set().union(*(rows[i] for i in I)))
            for J in combinations(cols,size):
                if any(rows[i].keys().isdisjoint(J) for i in I):
                    continue
                minor = M.extract(I,J).det(method="domain-ge")
                if minor != 0:
                    yield from sp.Poly(minor,r).coeffs()


def _system(a,b,marks,A,B):
    fa,gb = sp.symbols(f"f0:{len(A)}"), sp.symbols(f"g0:{len(B)}")
    inverse = sp.Symbol("inverse")
    F = sum((c*p for c,p in zip(fa,A)),sp.S.Zero)
    G = sum((c*p for c,p in zip(gb,B)),sp.S.Zero)
    params = fa+gb
    # Report a single inconsistent equation in an empty linear-system case.
    if _binary_pair(A,B) is None:
        equations = iter([sp.S.One])
    else:
        equations = _equations(F,G,a,b,marks,params,inverse)
    return F,G,params+(inverse,),equations


def decision_system(a,b,cycle):
    """Return generic forms (lower degree first), unknowns, one-pass equations."""
    a,b,marks = _inputs(a,b,cycle)
    A = _basis(a,marks)
    B = A if a == b else _basis(b,marks)
    return _system(a,b,marks,A,B)


def exists(a,b,cycle,*,use_shortcut=True,verbose=False):
    """True iff a CI of this type exists over the algebraic closure of QQ."""
    a,b,marks = _inputs(a,b,cycle)
    A = _basis(a,marks)
    B = A if a == b else _basis(b,marks)
    pair = _binary_pair(A,B)
    if verbose:
        print(f"({a},{b}) reduced-support dimensions: {len(A)}, {len(B)}")
    if pair is None:
        if verbose:
            print("Failed binary restriction test.")
        return False
    k = sum(n-1 for u,v,n in marks)
    if use_shortcut and (not k or (a>=4 and 7*k<=4*a-8)):
        if verbose:
            print(f"Linear reconstruction, {k} omitted copies.")
        return _rank_check(*pair,marks)
    F,G,params,stream = _system(a,b,marks,A,B)
    equations = list(stream)
    if verbose:
        print(f"Polynomial test: {len(params)} variables, {len(equations)} equations.")
    gb = sp.groebner(equations,*params,domain=sp.QQ,order="grevlex")
    return gb.reduce(sp.S.One)[1] != 0


def _self_test():
    h = sp.Rational(5,12)
    four = [(q/(1+h*q),1/(1+h*q),1) for q in (3,-3,4,-4)]
    half = sp.Rational(1,2)
    Q = sp.Rational
    positions = [(Q(2,5),Q(2,5)), (Q(3,2),-Q(5,4)), (4,-5)]
    heavy_first = [(*p, n) for p,n in zip(positions, (2,1,1))]
    heavy_second = [(*p, n) for p,n in zip(positions, (1,2,1))]
    answer = recover_support(4,4,positions)
    assert answer is not None and answer[0] == heavy_first
    print("Recovered from unweighted positions:", answer)
    assert recover_support(4,4,[p[:2] for p in four])[0] == four
    assert not _basis(2,heavy_first)
    tests = [(4,4,four,True), (4,4,heavy_first,True), (4,4,heavy_second,False),
             (3,4,[(1,1,1),(1,2,1),(1,-Q(2,3),1)],True),
             (3,4,[(1,1,2),(1,-half,1)],True),
             (3,4,[(1,1,2),(1,-1,1)],False)]
    tests.append((4,4,[(*p,n) for p,n in zip(positions,(1,1,2))],False))
    for a,b,marks,expected in tests:
        ok = exists(a,b,marks,verbose=True,use_shortcut=(a == 4))
        if a == 4 and ok != exists(a,b,marks,use_shortcut=False):
            raise ArithmeticError("Shortcut disagrees with direct test.")
        if ok != expected:
            raise ArithmeticError(f"Unexpected result on {marks}")
        print("exists" if ok else "no CI")


if __name__ == "__main__":
    _self_test()
