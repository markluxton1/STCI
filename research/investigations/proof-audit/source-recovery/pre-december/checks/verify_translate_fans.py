import sympy as S,itertools,math
R={'u':(1,0,0,0,0),'v':(0,1,0,0,0),'h':(-1,-1,-1,-1,-3),'d':(0,0,1,0,0),'q':(0,0,0,1,0),'c':(0,0,0,0,1),'p':(0,0,1,1,1),'o1':(1,1,0,1,2),'o2':(1,2,0,1,3),'o3':(2,3,0,2,6),'a1':(0,-1,0,-1,-2),'a2':(-1,-2,-1,-2,-4),'a3':(-2,-3,-2,-3,-6)}
E=[('o1','u'),('o1','q'),('o1','o3'),('o2','v'),('o2','o3'),('o3','c'),('a1','u'),('a1','d'),('a1','a2'),('a2','a3'),('a3','h'),('a3','c'),('p','d'),('p','q'),('p','c'),('v','h'),('v','d'),('h','q'),('d','c')]
def intersection(a,b):
  vs=[S.Matrix(R[x]) for x in (*a,*b)]; M=S.Matrix.hstack(vs[0],vs[1],-vs[2],-vs[3]); out=[]
  for n in range(2,5):
    for ids in itertools.combinations(range(4),n):
      N=M[:,list(ids)]; ker=N.nullspace()
      if len(ker)!=1:continue
      z=ker[0]
      if all(x>=0 for x in z) or all(x<=0 for x in z):
        z=z if all(x>=0 for x in z) else -z
        vec=vs[0]* (z[list(ids).index(0)] if 0 in ids else 0)+vs[1]*(z[list(ids).index(1)] if 1 in ids else 0)
        if vec!=S.zeros(5,1):
          den=S.ilcm(*[x.q for x in vec]); nums=[int(x*den) for x in vec]; g=math.gcd(*nums); tup=tuple(x//g for x in nums)
          if tup not in out:out.append(tup)
  return out
bad=[]; nontrivial=[]
for i,j in itertools.combinations(range(len(E)),2):
 a,b=E[i],E[j]; inter=intersection(a,b); shared=set(a)&set(b)
 if inter:nontrivial.append((a,b,inter))
 if shared:
  if any(t!=R[s] for t in inter for s in shared):bad.append((a,b,inter))
 elif inter:bad.append((a,b,inter))
print('pairs',171,'nonzero',len(nontrivial),'bad',len(bad));print(*bad,sep='\n')
print('nontrivial',*nontrivial,sep='\n')
F=[e for e in E if not any(x in e for x in ['u','o2','a2'])]+[('o1','a1'),('v','o3'),('a1','a3')]
errors=[]
for a,b in itertools.combinations(F,2):
 inter=intersection(a,b); shared=set(a)&set(b)
 if (not shared and inter) or (shared and any(t not in [R[s] for s in shared] for t in inter)):errors.append((a,b,inter))
print('coarsened',len(F),'bad',len(errors),errors)
