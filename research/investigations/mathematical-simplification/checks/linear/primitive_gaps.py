"""Primitive length-nine obstruction over a residue field. Python 3.10+, no imports outside stdlib."""
from functools import lru_cache
from math import comb

p = 1009
r = 486
assert (12*r*r + 4*r + 3) % p == 0


class Jet:
    """Laurent monomials t^z e^a X^b, modulo e^9. Use n=X e^3."""
    def __init__(self, terms):
        self.terms = {i:c%p for i,c in terms.items() if c%p}

    def __add__(self, other):
        out = dict(self.terms)
        for i,c in jet(other).terms.items():
            out[i] = out.get(i,0)+c
        return Jet(out)

    def __neg__(self):
        return Jet({i:-c for i,c in self.terms.items()})

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        out = {}
        for (z,a,b),c in self.terms.items():
            for (y,u,v),d in jet(other).terms.items():
                if a+u <= 8:
                    i = z+y,a+u,b+v
                    out[i] = out.get(i,0)+c*d
        return Jet(out)

    def __pow__(self, n):
        if n < 0:
            # W=t^4*(1+R) with R nilpotent
            assert n == -1
            R = self*Jet({(-4,0,0):1})-1
            assert all(a>0 for z,a,b in R.terms)
            return Jet({(-4,0,0):1})*sum((-R)**i for i in range(9))
        return jet(1) if n==0 else self*self**(n-1)

    def __truediv__(self, d):
        return self*pow(d,-1,p)

    __rmul__ = __mul__
    __radd__ = __add__


def jet(x):
    return x if isinstance(x,Jet) else Jet({(0,0,0):x})


t = Jet({(1,0,0):1})
e = Jet({(0,1,0):1})
n = Jet({(0,3,1):1})


def transition(principal):
    if principal:
        m = n-96*(1+2*t)*e**2
        u = (1+t)*e + m/6
        v = (-2-8*t)*e - 4*m/3
    else:
        u, v = n+r*t*e, e
    Y = t**3+v
    W = t**4+u+3*t*v/2
    T = Y*W**(-1)
    U = (t*W**(-1)-T**3)/2
    V = 2*W**(-1)+T**4-3*t*W**(-1)*T
    if principal:
        E = -U/3-V/6
        N = (-8-2*T)*U-(1+T)*V+(3*T+6)*E**2
    else:
        E = U/r
        N = T*U-r*V
    return T,W,E,N


indices = [(a,b) for a in range(6,9) for b in [2,1,0]]


def diagonal(a,b):
    return 32-6*a+10*b


def gap_data(principal):
    T,W,E,N = transition(principal)
    first = {(a,b):W**8*E**(a-3*b)*N**b for a,b in indices}
    for a,b in indices:
        lead = {(z,u,v):c for (z,u,v),c in first[a,b].terms.items()
                if (u,-v)<=(a,-b)}
        assert lead == {(diagonal(a,b),a,b):1},lead
    gaps = [(z,a,b) for a,b in indices for z in range(diagonal(a,b)+1,0)]
    free = [(k,a,b) for a,b in indices for k in range(diagonal(a,b)+1)]
    assert (len(free),len(gaps)) == (41,32)

    @lru_cache(None)
    def column(k,a,b):
        return first[a,b] if k==0 else column(k-1,a,b)*T

    def reduce_jet(P):
        for a,b in indices:
            d = diagonal(a,b)
            for (z,u,v),c in list(P.terms.items()):
                if (u,v)==(a,b) and z<0 and z<=d:
                    P = P-c*column(d-z,a,b)
        assert all(i in gaps for i in P.terms if i[0]<0)
        return [P.terms.get(i,0) for i in gaps]

    rows = [reduce_jet(column(*f)) for f in free]
    probes = [[reduce_jet(Jet({(-k,8,b):1})) for k in range(1,6)] for b in range(3)]
    return rows,probes


def check(principal):
    rows, probes = gap_data(principal)
    piv = {}
    selected = []
    det = 1
    for j,row in enumerate(rows):
        for i,r0 in piv.items():
            row = [(a-row[i]*c)%p for a,c in zip(row,r0)]
        if not any(row):
            continue
        i = next(k for k,c in enumerate(row) if c)
        det = (det*row[i])%p
        piv[i] = [v*pow(row[i],-1,p)%p for v in row]
        selected.append(j)
    print('principal',principal,'rank',len(piv),'pivots',list(piv),'rows',selected,'product',det)
    if principal:
        assert len(piv)==32
    else:
        assert len(piv)==31
        free, = set(range(32))-set(piv)
        v = [int(i==free) for i in range(32)]
        def dot(row):
            return sum(a*b for a,b in zip(v,row))%p
        for i in reversed(piv):
            v[i] = -dot(piv[i])%p
        assert all(dot(row)==0 for row in rows)
        A,B,C = [[dot(r0) for r0 in row] for row in probes]
        det4 = sum(A[i]*C[4-i]-B[i]*B[4-i] for i in range(5))%p
        print('trace through t^4',A,B,C,'determinant coefficient',det4)
        assert det4 != 0


if __name__=='__main__':
    check(False)
    check(True)
