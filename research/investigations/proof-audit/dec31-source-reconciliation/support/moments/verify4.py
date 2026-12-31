# Direct linear algebra over F_101 as a diagnostic check of the full quartic jets.
import sympy as s
from sympy.polys.matrices import DomainMatrix
from itertools import combinations_with_replacement
r,u,v,a=s.symbols('r u v a')
def check(p,h,i,j,kap,tau,n):
    y=r**3+2*u; w=r**4+3*r*u+v
    f=kap*a**2+tau*a**3
    Q=[r,y.subs(u,p*a-j*f),w.subs({u:p*a-j*f,v:h*a+i*f})]
    jets=[[s.cancel(q.coeff(a,k)) if q.is_polynomial(a) and False else s.cancel(q.diff(a,k).subs(a,0)/s.factorial(k)) for k in range(4)] for q in Q]
    jets=[[s.expand(z) for z in q] for q in jets]
    # all denominators divide lcm, at most three non-leading entries in a term
    common=s.lcm([s.denom(s.cancel(z)) for q in jets for z in q])
    rows=[]
    def mul(i,j):
        return [s.cancel(sum(i[m]*j[l-m] for m in range(l+1))) for l in range(4)]
    for l in range(n+1):
        for ids in combinations_with_replacement(range(3),l):
            q=[s.S.One,0,0,0]
            for ix in ids:
                q=mul(q,jets[ix])
            rows.append([s.Poly(s.cancel(z*common**3),r).as_dict() for z in q])
    cols=list(set((k,m) for row in rows for k,z in enumerate(row) for m in z))
    M=[[row[k].get(m,0) for k,m in cols] for row in rows]
    print('rank',DomainMatrix.from_list_sympy(len(M),len(cols),M).rank())
