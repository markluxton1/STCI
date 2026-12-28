"""One excess root, checked by exact univariate determinants and rational GBs."""
from core import *
import itertools

def equations(same,H):
    delta=(t-p)**2*(t**3+k*t**2+l*t+n) if same else (t-p)**3*(t**2+k*t+l)
    G=delta.div(t*(t+2))[0]
    f=3*G/8
    vals=obs(delta,f,H*(t-p),hr=1)
    X,Y,Z=[v[1] for v in vals]
    def jets(u,size):
        out=[]
        for i in range(size):
            out.append(u.compose(t,p))
            u=u.diff(t)
        return out
    g0=delta.subs(t,-2)-delta.subs(t,0)+32
    eqs=[g0]+[v[0][0] for v in vals]+jets(f*Y-X**2,1)+jets(f**2*Z-3*f*X*Y+2*X**3,3)
    return [u.primitive()[1] for u in eqs],X.compose(t,p)

def matrix(same,eqs):
    # Eliminate l or k using the linear relation; p=-2 is tested separately.
    eliminate=l if same else k
    numerator=-eqs[0].subs(eliminate,0)
    denominator=eqs[0].coeff_wrt(eliminate,1)
    assert denominator in [(p+2)**3,-(p+2)**2]
    vs=[k,n] if same else [l,e]
    vsid=[R.gens.index(u) for u in vs]
    pid=R.gens.index(p)
    def monom(x,y):
        for i in range(x+1):
            for j in range(x-i+1 if same else y+1):
                yield (i,j)
    cols=list(monom(6,3))
    ids={q:j for j,q in enumerate(cols)}
    rows=[]
    for f in eqs[1:]:
        ndeg=f.degree(eliminate)
        F=sum(f.coeff_wrt(eliminate,z)*numerator**z*denominator**(ndeg-z)
              for z in range(ndeg+1))
        poly={}
        for mon,c0 in F.items():
            assert sum(mon)==mon[pid]+sum(mon[i] for i in vsid)
            nn=tuple(mon[i] for i in vsid)
            poly[nn]=poly.get(nn,0)+p**mon[pid]*c0
        d0=max(sum(q) if same else q[0] for q in poly)
        d1=max(q[1] for q in poly)
        for add in monom(6-d0,3-d1):
            rows.append({ids[(q[0]+add[0],q[1]+add[1])]:co for q,co in poly.items()})
    assert len(rows)==(40 if same else 35) and len(cols)==28
    return rows

def output(M,name):
    with open(name,'w') as stream:
        print(28,file=stream)
        for row in M:
            for j in range(28):
                if j not in row:
                    print('0',file=stream)
                    continue
                co=row[j]
                print(co.degree(p)+1,' '.join(str(co.coeff_wrt(p,i).coeff(1))
                      for i in range(co.degree(p)+1)),file=stream)

def determinants(same,eqs):
    rows=matrix(same,eqs)
    indices=([
        list(range(22))+[25,26,27,28,29,31],
        [23,2,11,1,37,32,5,9,17,29,34,20,38,21,27,22,10,33,18,35,39,14,26,19,13,12,0,15]
    ] if same else [
        list(range(20))+[21,23,24,25,26,27,28,29],
        [33,22,2,29,19,26,23,17,32,10,11,18,5,1,9,31,34,28,21,13,25,0,27,3,6,12,20,30]
    ])
    names=[]
    for j,sub in enumerate(indices):
        file=('same' if same else 'diff')+str(j)+'.mat'
        output([rows[i] for i in sub],file)
        names.append(file)
    out=subprocess.check_output(['./det']+names,text=True)
    print(out,flush=True)
    answers=set(out.strip().splitlines()[2:])
    if same:
        assert answers=={'p exp 25','p-2 exp 16','p^2+2*p+4 exp 26','p+2 exp 108'}
    else:
        assert answers=={'p exp 55','p+1 exp 3','p+4 exp 3','p-2 exp 11',
                         'p^2+2*p+4 exp 22','p+2 exp 121'}

def run():
    for name,same,H,vs in [
        ('same',True,t-p,[n,k,l,p,h]),
        ('variable',False,1+e*t,[e,k,l,p,h]),
        ('boundary',False,t,[k,l,p,h])
    ]:
        eqs,Xp=equations(same,H)
        if name!='boundary':
            determinants(same,eqs)
        if name=="boundary":
            m2(name,vs,eqs+[h*Xp-1],"assert(I==ideal(1_S));")
            continue
        first=('assert(I+ideal(p)==ideal(6*h-1,p,l+2,k+1,2*e+1));'
               if name=='variable' else 'assert(I+ideal(p)==ideal(1_S));')
        m2(name,vs,eqs+[h*Xp-1],first+'''
for pol in {p+1,p+2,p+4,p-2,p^2+2*p+4} do (
 A=ideal pol;
 assert(A+ideal (gens I % gb A)==ideal(1_S));
);
''')
    print("r = 1 passed")
if __name__=='__main__':run()
