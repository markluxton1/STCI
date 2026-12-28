"""Exact (1,1) checks for the note on discriminants of boundary linear systems.

Run with Python 3 and SymPy. All tests are symbolic on the generic center
over Q(u,v,w). Counts refer to formal comparisons, including repetitions.
"""
from itertools import combinations, combinations_with_replacement as multisets, permutations
from collections import Counter
import sympy as S

I = range(4)
edges = list(combinations(I, 2))
indices = list(multisets(I, 2))
entries = S.symbols(' '.join(f'a{i}{j}' for i,j in indices))
A = S.Matrix(4, 4, lambda i,j: entries[indices.index(tuple(sorted((i,j))))])
u,v,w,X = S.symbols('u v w X')
C = S.Matrix([[1,2,u+v,u], [2,4,2+v,1], [u+v,2+v,2*v,w], [u,1,w,0]])
subst = {A[i,j]: C[i,j] for i,j in indices}


def rows(B):
    return B.col_join(S.ones(1,4)).col_join(
        S.Matrix([list(B.row(i)-B.row(j)) for i,j in edges]))


def key(poly):
    """Canonical representative up to nonzero rational scalar."""
    return S.Poly(poly, *entries, domain=S.QQ).monic().as_expr()


def c(i,j):
    return (A[i,i]+A[j,j])/2-A[i,j]


x,y,z = A[0,0], A[0,1], A[1,1]
D = x*z-y*y
p,q = c(1,2), c(0,2)-c(0,3)
h = 2*c(0,1)+c(0,3)+p-c(1,3)-c(0,2)
a,b = A[3,3], A[1,3]-x
xi,L = z-3*y+2*x, z-4*y+4*x
known = {key(f):name for f,name in [(a,"a"),(b,"b"),(p,"p"),(q,"q"),(h,"h"),(D,"D")]}
TA,TC = rows(A), rows(C)


def check_contact():
    assert S.expand(L-a+2*b-2*(h+q-p)) == 0
    assert S.expand(2*c(0,1)*L-xi**2-D) == 0
    assert S.expand((y-2*x+a)-xi+L-a) == 0
    assert all(S.expand(f.subs(subst)) == 0 for f in (a,b,p,q,h,xi,D))
    assert 2*c(0,1).subs(subst)==1
    chart = S.Matrix([2*c(0,1),a,b,p,q,h,xi,c(0,3),c(2,3),A[2,2]])
    assert chart.jacobian(entries).det() != 0
    v0 = S.Matrix([1,2,0,0])
    one = S.ones(4,1)
    moving = C-X*(v0*one.T+one*v0.T)
    change = {A[i,j]: moving[i,j] for i,j in indices}
    assert all(S.expand(f.subs(change))==0 for f in (a,b,p,q,h,xi-X,D+X**2))
    assert all(S.expand(c(i,j).subs(change)-c(i,j).subs(subst)) == 0 for i,j in edges)
    assert S.expand((y-2*x+a).subs(change)) == X
    # Additional three-plane comparison. Divide only by generically nonzero entries.
    planes = rows(moving)
    m = minors(planes,4,5)
    F = planes.row(7)
    assert S.expand(m[0]*F[3] + m[2]*F[1] + X*(u-1)) == 0
    print("Contact identities, full chart and fixed-output motion verified.")


def minors(B,i,j):
    return [B[i,k]*B[j,l]-B[i,l]*B[j,k] for k,l in edges]


def six(B,i,j,frame):
    M = minors(B,i,j)
    if frame is None:
        return M
    # Clear the common denominator product of the four frame entries.
    return [m*S.prod(B[frame,k] for k in I if k not in e) for m,e in zip(M,edges)]


def check_factors(poly):
    """Called only when a polynomial vanishes generically along the center."""
    assert S.expand(poly)!=0, ("Identically zero test",poly)
    answer = []
    for f,power in S.factor_list(poly)[1]:
        if S.expand(f.subs(subst))==0:
            assert key(f) in known, ("Unexpected vanishing prime",f)
            answer.extend([known[key(f)]]*power)
    assert len(answer)==1, (poly,answer)
    return answer[0]


def check_base():
    # Input frame and signed comparisons
    assert {e for e in indices if C[e]==0}=={(3,3)}
    assert {ij for ij in combinations(indices,2) if S.expand(C[ij[0]]-C[ij[1]])==0} == {((0,0),(1,3))}
    assert all(S.expand(C[i]+C[j])!=0 for i,j in combinations(indices,2))
    assert [ij for ij in [(i,j) for i in range(11) for j in I] if S.expand(TC[ij])==0]==[(3,3)]
    K=C.row_join(S.ones(4,1)).col_join(S.Matrix([[1,1,1,1,0]]))
    zero=set()
    count=0
    for n in range(1,6):
        sets=list(combinations(range(5),n))
        for i in sets:
            for j in sets:
                count+=1
                if S.expand(K.extract(i,j).det())==0:
                    zero.add((i,j))
    assert count==251
    assert zero=={((3,),(3,)),((4,),(4,)),((0,1),(0,1)),((1,2,4),(1,2,4))}
    print("Input marks and all 251 bordered minors verified.")


def check_pairs(size, pair_frame):
    pairs = permutations(range(size),2) if pair_frame else combinations(range(size),2)
    n,m = 0,0
    counts=Counter()
    zeros=Counter()
    for i,j in pairs:
        n+=1
        if not pair_frame:
            for k,l in edges:
                assert S.expand(TC[i,k]*TC[j,l]+TC[i,l]*TC[j,k])!=0
        frame = i if pair_frame else None
        center = six(TC,i,j,frame)
        orig = six(TA,i,j,frame)
        for t in range(6):
            if S.expand(center[t])==0:
                zeros[check_factors(orig[t])]+=1
        for k,l in combinations(range(6),2):
            for sign in (1,-1):
                m+=1
                if S.expand(center[k]+sign*center[l])!=0:
                    continue
                counts[check_factors(orig[k]+sign*orig[l])]+=1
    assert n==size*(size-1)//(1 if pair_frame else 2)
    assert m==30*n
    expected = {(5,False):{},(5,True):{'a':36,'D':4},
                (11,False):{'p':2,'q':1,'h':2},
                (11,True):{'a':90,'D':12,'p':4,'q':1,'h':2}}
    assert counts==expected[size,pair_frame], counts
    print(size, "planes,", "pair frame" if pair_frame else "H frame", n,
          "pairs,", m, "comparisons, zeros by factor",dict(counts))
    print("    Six individual marks per pair, zeros by factor",dict(zeros))


if __name__=="__main__":
    check_contact()
    check_base()
    for size in (5,11):
        for pair_frame in (False,True):
            check_pairs(size,pair_frame)
    print("All tests passed.")
