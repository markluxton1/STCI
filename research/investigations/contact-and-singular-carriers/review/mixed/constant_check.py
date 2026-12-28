"""Independent test of the open orbit at ell=7, in shifted weighted coordinates."""
from functools import lru_cache
from math import comb, factorial as fac, isqrt
from collections import defaultdict


p=1279
assert all(p % i for i in range(2,isqrt(p)+1))
def add(row,col,val):
    n=(row.get(col,0)+val)%p
    if n:row[col]=n
    elif col in row:del row[col]

def rref(rows):
    pivots={}
    for src in rows:
        w=dict(src)
        while w:
            j=min(w)
            if j not in pivots:
                c=pow(w[j],-1,p)
                pivots[j]={k:v*c%p for k,v in w.items()}
                break
            c=-w[j]
            for k,v in pivots[j].items():add(w,k,c*v)
    for j in sorted(pivots,reverse=True):
        w=pivots[j]
        for k in list(w):
            if k>j and k in pivots:
                c=-w[k]
                for l,v in pivots[k].items():add(w,l,c*v)
    return pivots

@lru_cache(None)
def points(deg):
    r=35-deg
    return [(a+3*b,3*a+b) for b in range(36) for a in range(36)
            if (a-b-r)%4==0 and (a+3*b<r or 3*a+b<40-r)]

def ansatz():
    # t^35 P_t = sum F[j,k](t) (U+tV)^i (tV)^j / i! j!, i=8-2j-k
    # An original monomial t^a U^b V^c contributes powers a-c of t to F,
    # so -j <= a-c <= 30. Impose weight 5..35 and both endpoint triangles.
    constraints=defaultdict(dict)
    coeffs=set()
    for j in range(5):
        for k in range(9-2*j):
            i=8-2*j-k
            for n in range(-j,31):
                col=(-k,j,n)
                coeffs.add(col)
                for r in range(i+1):
                    b,c=i-r,j+r
                    f=pow(fac(b)*fac(r)*fac(j),-1,p)
                    a=n+c
                    if a<0 or a>30:
                        add(constraints[a,b,c],col,f)
                        continue
                    for u,v in points(a):
                        add(constraints[a,u,v],col,f*u**b*v**c)
    piv=rref(constraints.values())
    free=coeffs.difference(piv)
    assert all(k==0 and 0<=n<=22+j for k,j,n in free)
    print('columns, pivots, free',len(coeffs),len(piv),len(free),flush=True)
    assert len(free)==40
    return piv



def section_space(d):
    # Basis of all degree-d q annihilating h, with q4 = -q1-q2-q3.
    basis={
        3:[{1:1,2:-1}],
        4:[{0:1,4:1,1:-1},{2:1,1:-1},{3:1,1:-1}],
        5:[{0:1},{1:1,4:-1},{2:1,4:-1},{3:1,4:-1},{5:1}],
    }[d]
    A=[{j:1 for j in range(d+1) if 2<=k+j<=5} for k in range(1,7-d)]
    assert d+1-len(rref(A))==len(basis)
    assert len(rref([{i:v%p for i,v in row.items()} for row in basis]))==len(basis)
    q={}
    b={}
    for h,row in enumerate(basis):
        assert all(sum(row.get(i,0) for i in a)%p==0 for a in A)
        for n,v in row.items():
            add(q,(n,(h,)),v)
            for i,a in enumerate([-1,-5,-6]):add(b,(n+i,(h,)),v*a)
            for j in range(2,min(n,5)+1):add(b,(n-j+4,(h,)),6*v)
    assert max(n for n,_ in b)<=d+1
    return len(basis),q,b

def mul(q,b):
    z={}
    for (i,e),a in q.items():
        for (j,f),c in b.items():
            add(z,(i+j,tuple(sorted(e+f))),a*c)
    return z

def arrange(piv,d):
    dim,q,b=section_space(d)
    R=23-4*d
    # T_{j,0}=q^{4-j} b^j r, represented separately for each r monomial.
    top=defaultdict(dict)
    for j in range(5):
        z={(0,()):1}
        for k in range(4):z=mul(z,b if k<j else q)
        for (n,e),u in z.items():
            for l in range(R):add(top[0,j,n+l],(e,l),u)
    rels=[]
    nextrow=defaultdict(dict)
    for (k,j,n),row in piv.items():
        if k not in (0,-1):continue
        pred={}
        for ijk,a in row.items():
            if ijk[0]:continue
            for z,u in top[ijk].items():add(pred,z,a*u)
        if k==0:
            if pred:rels.append(pred)
        elif pred:
            nextrow[j,n]=pred  # minus the actual value, common to all four rows
    for j in (0,1):
        higher=defaultdict(dict)
        for off,poly,sgn in [(2,mul(q,q),1),(1,mul(q,b),-2),(0,mul(b,b),1)]:
            for (l,n),v in nextrow.items():
                if l!=j+off:continue
                for (s,f),a in poly.items():
                    for (e,r),c in v.items():
                        add(higher[n+s],(tuple(sorted(e+f)),r),sgn*c*a)
        rels.extend(row for row in higher.values() if row)
    basis=list(rref(rels).values())
    print(d,'variables',dim,'r size',R,'rows',len(rels),'independent',len(basis),flush=True)
    if d==3:
        # All monomials have a single q variable, which we may set equal to one.
        A=rref([{j:v for (e,j),v in row.items()} for row in basis])
        assert len(A)==R-2
        span=[]
        for l in range(R):
            if l in A:continue
            vec=[int(l==j) if j not in A else -A[j].get(l,0)%p for j in range(R)]
            span.append(vec)
        print('d=3 r space',span,flush=True)
        orders=sorted(next(i for i,v in enumerate(row) if v) for row in span)
        assert orders==[1,3]  # No nonzero element is a square.
    return dim,R,basis

def module_test(piv,d):
    import subprocess
    dim,R,basis=arrange(piv,d)
    if d==3:return
    def column(row):
        polys=[[] for _ in range(R)]
        for (e,j),a in row.items():
            polys[j].append(str(a)+'*'+'*'.join('y_'+str(k) for k in e))
        return ['+'.join(q) or '0' for q in polys]
    rows=['{'+','.join(seq)+'}' for seq in zip(*(column(r) for r in basis))]
    lines=['S=ZZ/'+str(p)+'[y_0..y_'+str(dim-1)+'];',
           'M=matrix{'+',\n'.join(rows)+'};',
           'assert(numRows M == '+str(R)+');',
           'assert(degrees target M == toList('+str(R)+':{0}));',
           'assert(isHomogeneous M);',
           'N=coker M;',
           'assert(hilbertFunction('+str({4:17,5:12}[d])+',N)==0);',
           'print "GRADED_COMPONENT_VANISHED";','exit 0;']
    process=subprocess.run(['M2','-q','--silent','--read-only-files','--stop',
                            '--no-prompts','--no-tty','--no-readline'],
                           input='\n'.join(lines)+'\n',text=True,capture_output=True)
    assert process.returncode==0 and 'GRADED_COMPONENT_VANISHED' in process.stdout.splitlines(),(process.stdout[:300],process.stderr[:300])
    print('d',d,'graded component vanished',flush=True)

if __name__=="__main__":
    topmap=ansatz()
    for d in (3,4,5):module_test(topmap,d)
