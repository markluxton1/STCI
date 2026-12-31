from swap import *
for k in [2399,270671,17071,285506,287584]:
 for nf in (4,):
  col=('x','y','z','w')
  p=Counter()
  for ff,tt in m.exterior(col).items():
   if ff|k!=k:continue
   sign=(-1)**sum(m.odd_crossings(ff,1<<j) for j in range(20) if k>>j&1 and not ff>>j&1)
   for f1,x in tt.items():
    for g1,y in m.exterior(col if k.bit_count()==8 else ('x','y','w')).get(ff^k,{}).items():p[f1,g1]+=sign*x*y
  fkey=min((fg[0] for fg,z in p.items() if z),key=lambda x:sum(fw[i] for i in x))
  print(' '.join(q for j,q in enumerate(m.D) if k>>j&1), 'f',' '.join(A[i] for i in fkey),[(z,' '.join(A[i] for i in G)) for (F,G),z in p.items() if F==fkey and z])
