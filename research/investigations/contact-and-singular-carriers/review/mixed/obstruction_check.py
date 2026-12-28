"""Independent scalar interpolation of the Taylor obstructions over a split prime."""
from math import factorial, isqrt

p = 1279
assert all(p%i for i in range(2,isqrt(p)+1))
indices = [(i,j) for i in range(9) for j in range(9-i)]
weighted = [a for a in indices if a[0]+2*a[1]<=8]
fall = {(i,d):factorial(i)//factorial(i-d) for i in range(9) for d in range(i+1)}

def points(r):
    return [(a+3*b,3*a+b) for b in range(36) for a in range(36)
            if (a-b-r)%4==0 and (a+3*b<r or 3*a+b<40-r)]

def eliminate(rows,width):
    rows=[r[:] for r in rows]
    pivots=[]
    for j in range(width):
        k=len(pivots)
        i=next((i for i in range(k,len(rows)) if rows[i][j]%p),None)
        if i is None:continue
        rows[i],rows[k]=rows[k],rows[i]
        c=pow(rows[k][j],-1,p)
        row=rows[k]=[c*x%p for x in rows[k]]
        for l in range(len(rows)):
            a=rows[l][j]%p
            if l!=k and a:
                rows[l]=[(x-a*y)%p for x,y in zip(rows[l],row)]
        pivots.append(j)
    return rows[:len(pivots)],pivots

def null(rows,n):
    m,b=eliminate(rows,n)
    assert len(b)==n-1
    j=next(i for i in range(n) if i not in b)
    z=[0]*n
    z[j]=1
    for i,r in zip(b,m):z[i]=-r[j]%p
    return z

def unit_slope(x):
    return (x**8 - 6*x**7 + 18*x**6 - 30*x**5 + 36*x**4 - 18*x**3 + 30*x**2 + 54*x + 171)%p==0

def evaluate(P,L,M):
    return sum(L**i*M**j*c for (i,j),c in P.items())%p

def rows(x,n):
    return [((x*u-v)%p,u) for u,v in points(27-n)]

def derivative(P,k):
    return {(i-k,j):c*fall[i,k]%p for (i,j),c in P.items() if i>=k}

def lift(P,C,n):
    # Integrate d_M P_n = sum_{r,d} c_{r,d} d_L^d P_{n-r}, with P_n(L,0)=0.
    f={}
    for j in range(8):
        for i in range(8-j):
            num=0
            for r in range(n+1):
                A=f if r==0 else P[n-r]
                num+=sum(fall[i+d,d]*C[r][d]*A.get((i+d,j),0) for d in range(1,9-i-j))
            f[i,j+1]=num*pow(j+1,-1,p)%p
    return f

def prepare(x,N):
    v=null([[L**i*M**j%p for i,j in weighted] for L,M in rows(x,0)],len(weighted))
    P={ij:a*pow(v[weighted.index((8,0))],-1,p)%p for ij,a in zip(weighted,v)}
    D=[derivative(P,k) for k in range(9)]
    c=[0]*9
    for k in range(1,9):
        key=8-k,0
        z=P.get((8-k,1),0)-sum(c[j]*D[j].get(key,0) for j in range(1,k))
        c[k]=z*pow(D[k][key],-1,p)%p
    assert not c[1]
    for i in range(9):
        for j in range(8-i):
            assert ((j+1)*P.get((i,j+1),0)-sum(c[k]*D[k].get((i,j),0) for k in range(1,9)))%p==0
    T=D+[{(i,j+1):z for (i,j),z in D[k].items()} for k in reversed(range(1,9))]
    systems={}
    for n in range(1,N+1):
        pts=rows(x,n)
        r=16 if n<=3 else 17
        M=[[evaluate(F,L,b) for F in T[:r]]+[int(i==j) for j in range(len(pts))]
           for i,(L,b) in enumerate(pts)]
        R,piv=eliminate(M,r)
        assert len(piv)==r
        systems[n]=pts,[a[r:] for a in R]
    return P,c,T,systems

def extend(data,y,z,N):
    initial,co,T,systems=data
    P=[initial]
    C=[co]
    conditions={}
    for n in range(1,N+1):
        cn=[0]*9
        if n<=3:cn[1]=[0,1,y,z][n]
        C.append(cn)
        F=lift(P,C,n)
        pts,inv=systems[n]
        b=[-evaluate(F,L,M) for L,M in pts]
        a=[sum(u*v for u,v in zip(row,b))%p for row in inv]
        for r,S in zip(a,T):
            for key,q in S.items():
                F[key]=(F.get(key,0)+q*r)%p
        for d in range(9,len(a)):cn[17-d]=a[d]
        P.append(F)
        conditions[n]=[evaluate(F,L,M) for L,M in pts]
    return P,C,conditions

def samples(d):
    return [(i,j) for i in range(d//2+1) for j in range(d//3+1) if 2*i+3*j<=d]

def verify(x,verbose=True):
    data=prepare(x,17)
    grid=samples(12)
    mult={(i,j):[pow(y,i,p)*pow(z,j,p)%p for y,z in grid] for i,j in grid}
    assert len(eliminate(list(mult.values()),19)[1])==19
    ob=[extend(data,y,z,8)[2] for y,z in grid]
    products=[]
    for n in range(1,9):
        tests=list(zip(*(a[n] for a in ob)))
        for values in eliminate([list(v) for v in tests],19)[0]:
            for b in samples(12-n):
                products.append([a*c%p for a,c in zip(values,mult[b])])
    f=null(products,19)
    vect={ij:sum(a*b for a,b in zip(f,V))%p for ij,V in mult.items()}
    assert vect[0,0]
    y=vect[1,0]*pow(vect[0,0],-1,p)%p
    z=vect[0,1]*pow(vect[0,0],-1,p)%p
    assert all((v-vect[0,0]*y**i*z**j)%p==0 for (i,j),v in vect.items())
    P,C,errors=extend(data,y,z,17)
    assert not any(any(r) for r in errors.values())
    m=[evaluate(P[17-2*j],(x*(10+2*j)-(30-2*j))%p,10+2*j) for j in range(9)]+[0,0]
    rank=len(eliminate([m[i:i+6] for i in range(6)],6)[1])
    if verbose:
        print('lambda',x,'rank at weight 12',18,'y,z',y,z,'central modular rank',rank,flush=True)
    assert rank==4
    return P,C

if __name__=='__main__':
    roots=[x for x in range(p) if unit_slope(x)]
    assert len(roots)==8
    for x in roots:verify(x)
