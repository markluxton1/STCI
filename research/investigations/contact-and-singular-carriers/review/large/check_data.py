"""Check bidegrees, serialized FLINT inputs and outputs, and the 15 divided minors."""
from pathlib import Path
from itertools import permutations,combinations
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

R,r,x,y,w,t=ring('r,x,y,w,t',QQ)
src=Path('replay')
def parse(p):
    out={}
    for v in p.replace('-','+-').split('+'):
        if not v:continue
        e=[0]*5
        c=QQ(-1 if v.startswith('-') else 1)
        for a in v.lstrip('-').split('*'):
            if a[0].isalpha():
                sym,_,i=a.partition('^')
                e['rxywt'.index(sym)]+=int(i or 1)
            else:
                num,_,den=a.partition('/')
                c*=QQ(int(num),int(den or 1))
        out[tuple(e)]=out.get(tuple(e),0)+c
    return R.from_dict(out)
def prop(a,b):
    assert a and b and a*b.LC==b*a.LC
def check_univar(fname,var,b):
    n,*c=map(int,(src/fname).read_text().split())
    assert len(c)==n
    prop(sum(v*var**i for i,v in enumerate(c)),b)
    print("factorization checked",fname,"degree",n-1)
def det(M):
    val=R.zero
    for perm in permutations(range(4)):
        shifts=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        term=(-1)**shifts*R.one
        for i,j in enumerate(perm):term*=M[i][j]
        val+=term
    return val

# The 7 equations must be homogeneous in w,t with the indicated degrees.
ps=[parse(a) for a in (src/'triple5.txt').read_text().splitlines()[2:]]
assert len(ps)==7
data=(src/'triple5.dat').read_text().splitlines()
assert data[0]=='35 28'
offset=1
for p,(d,e) in zip(ps,[(2,1),(3,2),(4,2),(4,3),(6,3),(6,3),(6,3)]):
    assert max(term[1] for term in p)==d
    assert all(i<=d and j==0 and m+n==e for k,i,j,m,n in p)
    for u in range(7-d):
        for v in range(4-e):
            q=R.zero
            for i in range(7):
                for j in range(4):
                    degree,*cks=map(int,data[offset].split())
                    assert len(cks)==degree
                    offset+=1
                    q+=sum(c*r**k for k,c in enumerate(cks))*x**i*w**(3-j)*t**j
            assert q==p*x**u*w**(3-e-v)*t**v
assert offset==981 and len(data)==offset+9 and int(data[offset])==8
for a in data[offset+1:]:
    rows=list(map(int,a.split()))
    assert len(rows)==len(set(rows))==28 and min(rows)>=0 and max(rows)<35
print("980 entries of 35x28 coefficient matrix, 8 row lists verified")
check_univar('triple5.gcd',r,r**46*(r-1)**3*(2*r-1)**15*(2*r+1)**11*(4*r-1)**3*(4*r*r-2*r+1)**22)
check_univar('bires.out',y,(y-12)*(y-4)**191*(y+4)*(2*y+1)**18*(y*y+y+7)**44*(2*y**4+31*y**3+120*y**2+496*y+512))
for fn,q in enumerate([(2*y+1)**4*(y*y+y+7)**4*(2*y*y+2*y-67)**4,
                       (y-4)**62*(y*y+y+7)**4*(25*y*y-110*y+148)**4]):
    prop(parse((src/('curve%d.txt'%fn)).read_text().strip()),q)
print("both curve gcd factorizations verified")
lines=(src/'rank43clean_12.m2').read_text().splitlines()
pivot=parse(lines[1].partition('=')[2])
rows=[[parse(q) for q in a.split(',')] for a in lines[2].partition('matrix{{')[2][:-2].split('},{')]
assert len(rows)==6 and all(len(a)==4 for a in rows)
E=[parse(q) for q in lines[3].partition('ideal(')[2][:-1].split(',')]
assert len(E)==15
for inds,out in zip(combinations(range(6),4),E):
    j=len({i//2 for i in inds if i<4})
    assert det([rows[i] for i in inds])==pivot**(6-j)*out
print("all 15 determinants reproduced by direct Leibniz expansion with stated pivot powers")
phi=(x+2*y+6)*(x*x-2*x*y+4*y*y-24*y+48)
inputs=(src/'bires.dat').read_text().splitlines()
assert len(inputs)==9
for i,p in zip((0,1,2,3,4,5,7,9,12),inputs):
    prop(parse(p)*phi,E[i])
print("all 9 serialized bivariate resultant inputs agree up to constants")
