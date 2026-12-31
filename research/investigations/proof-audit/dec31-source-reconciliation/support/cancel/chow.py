from mon import *
import sympy as s
abc='xyzw'
B=[''.join(x) for x in it.combinations('xyzw',2)]
def bracket(i,j):
 if i==j:return 0,0
 if i>j: return B.index(abc[j]+abc[i]),-1
 return B.index(abc[i]+abc[j]),1
def bm(i,j):
 return bracket(abc.index(i),abc.index(j))
def dm(ii,jj):
 i,j=A[ii]; k,l=A[jj]
 p1,a=bm(i,k);p2,b=bm(j,l);p3,c=bm(i,l);p4,d=bm(j,k)
 return [(p1,p2,-a*b),(p3,p4,-c*d)]
def coords(n=2):
 out=defaultdict(Counter)
 for i,j,k,l in it.product(range(10), repeat=4):
  c=(tuple(sorted([i,j])),tuple(sorted([k,l])))
  for a,b,r in dm(i,k):
   for e,f,t in dm(j,l):
    if r*t: out[tuple(sorted([a,b,e,f]))][c]+=r*t
  for a,b,r in dm(i,j):
   for e,f,t in dm(k,l):
    if r*t: out[tuple(sorted([a,b,e,f]))][c]-=r*t
 if n>=0:
  m=[n,5-n]
  for p in list(out):
   if all(i in p for i in m):
    a=list(p);sgn=(-1)**n
    while all(i in a for i in m):
     for i in m:a.remove(i)
    nn=(4-len(a))//2; o=[i for i in range(3) if i!=n]
    for t in range(nn+1):
     b=tuple(sorted(a+[o[0],5-o[0]]*t+[o[1],5-o[1]]*(nn-t)))
     k=math.comb(nn,t)*(-sgn)**nn*(-1)**(o[0]*t+o[1]*(nn-t))
     for term,v in out[p].items():out[b][term]+=v*k
    del out[p]
 return {r:{m:v//4 for m,v in p.items() if v} for r,p in out.items() if any(p.values())}
F=[0,95822412,24942603,13356886,46913810,42868828,39958838,28728463,23756669,83197857]
G=[73456,19193,0,0,20851,0,0,0,0,0]
def evvar(t,P):return math.prod(P[i] for i in t)
def wt(t,P):return sum(P[i] for i in t)
def initialw(d,F=F,G=G):
 val=lambda t:(wt(t[0],F),wt(t[1],G))
 m=min(val(t) for t in d)
 return {t:v for t,v in d.items() if val(t)==m}
def check(CS,fp,gp,fval,gval,details=False):
 bad=[]
 rr=Counter()
 for r,p in CS.items():
  ini=initialw(p,fp,gp); q=clean(tuple((t[1],v) for t,v in ini.items()))
  rr[show(q) if q else "monomial"]+=1
  if sum(evvar(i,fval)*evvar(j,gval)*v for (i,j),v in ini.items())==0:
   bad.append(r)
   if details:print('bad',''.join(B[i] for i in r),ini)
 if details:print(len(CS),rr)
 return bad
def checkall(CS,fp,gp,fval,gval):
 # rank increments, check ANY weight functional
 groups=defaultdict(list)
 for r,p in CS.items():groups[''.join(sorted(''.join(B[i] for i in r)))].append(r)
 bad=[]
 for wt0,group in groups.items():
  ms=set().union(*(set(CS[r]) for r in group))
  chunks=defaultdict(list)
  for t in ms:chunks[(wt(t[0],fp),wt(t[1],gp))].append(t)
  W=s.zeros(len(group),0)
  for k,l in sorted(chunks.items()):
   cols=s.Matrix([[CS[r].get(t,0) for t in l] for r in group])
   h=s.Matrix([evvar(i,fval)*evvar(j,gval) for i,j in l])
   new=W.row_join(cols)
   if W.row_join(cols*h).rank()!=new.rank(): bad.append((wt0,group,k,l,W,cols,h))
   W=new
   if W.rank()==len(group):break
 return bad
if __name__=='__main__':
 for sg in [1,-1]:
  J=[12,12,24*sg,12,12,-16*sg,12,12,12,3*sg]
  for n in [2,1,0,-1]:
   CS=coords(n)
   check(CS,F,G,[1]*10,J,True)
   if n==2:
    bad=checkall(CS,F,G,[1]*10,J)
    print('any',len(bad));print(*bad[:4])
