import sympy as S
from itertools import combinations, permutations, product, combinations_with_replacement
II=range(4)
ed=list(combinations(II,2))
labels=list(combinations_with_replacement(II,2))
xs=S.symbols('a:d0') if False else S.symbols(" ".join("a%d%d"%a for a in labels))
A=S.Matrix(4,4,lambda i,j:xs[labels.index(tuple(sorted((i,j))))])
T= A.col_join(S.ones(1,4))
u,v,w=S.symbols('u v w')
C=S.Matrix([[1,2,u+v,u],[2,4,2+v,1],[u+v,2+v,2*v,w],[u,1,w,0]]).col_join(S.ones(1,4))
def vals(B,i,j,mode):
 f= [B[i,a]*B[j,b]-B[i,b]*B[j,a] for a,b in ed]
 if mode=='global': return f
 # send first row to 1, four normalized, clear denominator by product of entries of row i
 return [d*S.prod(B[i,k] for k in II if k not in e) for d,e in zip(f,ed)]
if __name__=='__main__':
 for mode in ['global','frame']:
  for i,j in (list(combinations(range(5),2)) if mode=='global' else permutations(range(5),2)):
   fn=vals(C,i,j,mode)
   name=lambda a:'H' if a==4 else str(a)
   bad=[]
   for k,l in combinations(range(6),2):
    for sig in [-1,1]:
     if S.expand(fn[k]+sig*fn[l])==0:
      ind=vals(T,i,j,mode)
      m=S.factor(ind[k]+sig*ind[l])
      bad.append((ed[k],ed[l],sig,m))
   if bad:print(mode,name(i),name(j),bad)
