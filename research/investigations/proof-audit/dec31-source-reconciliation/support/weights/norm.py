from itertools import combinations, combinations_with_replacement
from collections import defaultdict,Counter
from fractions import Fraction
from math import prod
F=[0,95822412,24942603,13356886,46913810,42868828,39958838,28728463,23756669,83197857]
G=[73456,19193,0,0,20851,0,0,0,0,0]
q=[''.join(i) for i in combinations_with_replacement('xyzw',2)]
c=[''.join(i) for i in combinations_with_replacement('xyzw',3)]
assert len({sum(F[i] for i in idx) for idx in combinations_with_replacement(range(10),4)})==715
assert all((F[i],G[j])!=(F[j],G[i]) for i,j in combinations(range(10),2))
U=[1]*10+[1,1,2,1,1,Fraction(-4,3),1,1,1,Fraction(1,4)]
names=['f'+i for i in q]+['g'+i for i in q]
def printm(m):
    return ' '.join(k+('' if i==1 else '^'+str(i)) for k,i in zip(names,m) if i)
def analyze(t):
    coeff,e = t.split('*')
    return (int(coeff),tuple(map(int,e)))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
x=tuple([0]*10+[0,0,1,-1,0,0,0,-1,1,0])
y=tuple([0]*10+[0,0,0,0,0,1,-1,-1,1,0])
C=tuple([0]*10+[0,0,0,0,0,0,0,1,-2,1])
Z=tuple([0]*20)
def canonical(p):
    zero=tuple(map(min,zip(*(m for v,m in p))))
    sign=sorted((m,v) for v,m in p)[0][1]
    return tuple(sorted((Fraction(v,sign),sub(m,zero)) for v,m in p))
ref={canonical([(1,add(C,add(x,x))),(-1,x),(1,Z)]):'P',canonical([(1,add(C,y)),(-1,y),(-1,Z)]):'Q',canonical([(3,add(C,y)),(1,Z)]):'R'}
groups=defaultdict(list)
nv=Counter()
for row in open('leads'):
    n,value,fw,gw,idx,*terms=row.strip().split()
    vals=[analyze(t) for t in terms]
    assert sum(v*prod(a**i for a,i in zip(U,m)) for v,m in vals)*12**4==int(value)
    assert {(sum(a*b for a,b in zip(F,m[:10])),sum(a*b for a,b in zip(G,m[10:]))) for v,m in vals}=={(int(fw),int(gw))}
    assert len({m[:10] for v,m in vals})==1
    idx=tuple(map(int,idx.strip(',').split(',')))
    typ=canonical(vals)
    nv[typ]+=1
    if not int(value):
        groups[ref[typ]].append((int(n),idx,vals))
print('Total multisupport classes',len(nv))
for key,lst in groups.items():
    print(key,len(lst))
    k=next(i for i in ref if ref[i]==key)
    print([(str(n),printm(m)) for n,m in k])
    print(*[f'{idx} ' for n,idx,p in lst],sep='\n',file=open(key,'w'))
    for n,idx,terms in sorted(lst)[:3]:
        print(n,idx,' '.join(c[i] for i in idx),[(v,printm(m))for v,m in terms])
