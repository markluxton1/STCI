from pairsGP import *
from collections import Counter,defaultdict
def vect(V):
 return V.col_join(S.Matrix([list(V.row(i)-V.row(j)) for i,j in ed]))
C2=vect(C)
T2=vect(T)
def extract(data,mode,two=True):
 F=defaultdict(list)
 ts=range(data.rows)
 for i,j in (list(combinations(ts,2)) if mode=='global' else permutations(ts,2)):
  cfn=vals(data,i,j,mode)
  for k in range(6):
   if S.expand(cfn[k])==0: F['z'].append((i,j,k,k,0))
  if not two: continue
  for k,l in combinations(range(6),2):
   for sig in [-1,1]:
    if S.expand(cfn[k]+sig*cfn[l])==0: F['c'].append((i,j,k,l,sig))
 return F
def checks(mode):
 F=extract(C2,mode)
 new=defaultdict(list)
 subs={A[k]: C[k] for k in labels}
 for kind in F:
  for i,j,k,l,sig in F[kind]:
   if i<5 and j<5:continue
   fn=vals(T2,i,j,mode)
   P=fn[k]+sig*fn[l]
   if S.expand(P)==0: print("ident",i,j,k,l,sig);continue
   for fac,e in S.factor_list(P)[1]:
    if S.expand(fac.subs(subs))!=0:continue
    new[fac].append((kind,i,j,k,l,sig))
 for f in new:
  print(len(new[f]),new[f][0],f)
if __name__=='__main__':
 for mode in ('global','frame'):
  print(mode);checks(mode)
