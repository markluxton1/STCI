from large import *
import itertools
def minor(M):
    n=len(M)
    if n==1:return M[0][0]
    out=R.zero
    for i,c in enumerate(M[0]):
        if c: out+=(-1)**i*c*minor([r[:i]+r[i+1:] for r in M[1:]])
    return out
def subst(p,spec):
    gens=R.gens
    out=R.zero
    for powers,co in p.items():
        v=R.one*co
        for a,b in zip(powers,gens):
            if a: v*=spec.get(b,b)**a
        out+=v
    return out
