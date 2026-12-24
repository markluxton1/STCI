from large import *
from rank43 import subst
def divlin(p,L,a):
    # L monic in a.
    assert L.diff(a)==R.one
    i=R.gens.index(a)
    m=max([k[i] for k in p] or [0])
    q=R.zero
    for d in range(m,0,-1):
        u=R.from_dict({k[:i]+(k[i]-1,)+k[i+1:]:v for k,v in p.items() if k[i]==d})
        p-=u*L
        q+=u
    assert not p, len(p)
    return q
def determinant(A,B,aa,bb,data):
    F,G,H,J=[v[0] for v in data]
    U,V,W,X=[v[1] for v in data]
    D=W**2-V*X-H**2+G*J
    print('D',len(D),flush=True)
    delta=A*divlin(D,B,w)
    gaps=[coeff(delta,-i) for i in range(1,42-7*aa-3*bb)]
    print('gaps',list(map(len,gaps)),flush=True)
    return gaps
def calc(theta,aa):
    A,used,res=choices(theta,aa)
    bb=11-2*aa
    B=bform([w,t,m,n][:bb+1])
    data=graph(theta,A,B,R.one,aa,bb,0)
    gaps=determinant(A,B,aa,bb,data)
    name=prefix(theta,aa,bb)
    with open(name+'_det.txt','w') as out: out.write('D=ideal('+','.join(m2(q) for q in gaps)+')\n')
