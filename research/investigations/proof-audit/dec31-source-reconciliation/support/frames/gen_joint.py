from verify_resultant_frame import *
def ts(s):
 return [int(S.expand(2*s).coeff(x)) for x in variables]
def mark(r):
 return 'R'+''.join(str(z) for z in (edges[r[0]]+edges[r[1]]))
def make(k,scale):
 L=list(rr.keys())
 R0={r: rr[r]/(2 if scale and r[0]!=r[1] else 1) for r in L}
 hs=[(x,str(x)) for x in variables] + [(x-y,str(x)+'-'+str(y)) for x,y in combinations(variables,2)]+[(R0[r],mark(r)) for r in L]
 if k:hs+=[(R0[r]-R0[s],mark(r)+'-'+mark(s)) for r,s in combinations(L,2)]
 with open(f'js{k}{scale}','w') as f:
  print(len(hs),file=f)
  for s,n in hs:print(n,*ts(s),file=f)
for k in [0,1]:
 for b in [0,1]:make(k,b)
