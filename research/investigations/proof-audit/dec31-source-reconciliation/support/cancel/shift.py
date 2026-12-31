from study93 import *
def fw0(ford):
 return [-5**(12-ford.index(r)) for r in A]
def incps(fw):
 R={}
 for k in [2399,270671,17071,285506]:
  p=Counter()
  for ff,tt in m.exterior(tuple('xyzw')).items():
   if ff|k!=k:continue
   sign=(-1)**sum(m.odd_crossings(ff,1<<j) for j in range(20) if k>>j&1 and not ff>>j&1)
   for f1,x in tt.items():
    for g1,y in m.exterior(tuple('xyzw')).get(ff^k,{}).items():p[f1,g1]+=sign*x*y
  r=initp(p,fw);R[r]=k
 return lead({r:k for r,k in R.items() if r},gs)
def sh(ford):
 fw=fw0(ford)
 print(' '.join(ford),[show(r) for r in incps(fw)])
if __name__=='__main__':
 sh(m.F_ORDER)
 for i in range(1,9):
  f=m.F_ORDER.copy();f.remove('yz');f.insert(i,'yz');sh(f)
