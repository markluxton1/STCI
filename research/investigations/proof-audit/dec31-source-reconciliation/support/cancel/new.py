import sys
import check_cubic_minors as m
from scan import *
from chow import coords, initialw, checkall
def ccat(fw=m.WF,maximal=False):
 m.WF=list(fw)
 m.f_groups.cache_clear()
 tmp={}
 m.classify=lambda p: clean(p) if any(k for t,k in p) else None
 for size in range(8,7 if maximal else 0,-1):
  for nf in range(max(size-4,0),min(4,size)+1):
   for fs in it.combinations('xyzw',nf):
    for gs in it.combinations('xyzw',size-nf):
     for k,p in m.nonzero_minors(fs,gs):
      if p and p not in tmp:tmp[p]=(k,fs,gs)
 return tmp
def initp(s,fw):
 ma=min((sum(fw[i] for i in f) for (f,g),c in s.items() if c),default=None)
 if ma==None:return None
 return clean(tuple((g,c) for (f,g),c in s.items() if c and sum(fw[i] for i in f)==ma))
def calcCH(fw=m.WF):
 return {initp(s,fw):pa for n in range(3) for pa,s in coords(n).items() if initp(s,fw)}
def der(i,j):
 return A.index(''.join(sorted('xyzw'[i]+'xyzw'[j],key='xyzw'.index))),1+(i==j)
def prodij(R,C):
 p=Counter()
 for J in it.permutations(C):
  a=(-1)**sum(j>k for j,k in it.combinations(J,2))
  z=[]
  for (r,i),j in zip(R,J):
   q,b=der(i,j)
   if r==q:break
   z.append((r,q));a*=b
  else:
   for e in it.product(range(2),repeat=len(z)):
    f=tuple(sorted(t[i] for (t,i) in zip(z,e)))
    g=tuple(sorted(t[1-i] for (t,i) in zip(z,e)))
    p[f,g]+=a*(-1)**sum(e)
 return p
def calcP(fw=m.WF,level=0):
 # 0=H_xx,... vertices. 1=H_m all 10. 2=also mixed 2 rows. 3,4 =mixed up to 3,4
 ret={}
 for n in range(2,5):
  for C in it.combinations(range(4),n):
   if level>=n:R=it.combinations(it.product(range(10),range(4)),n)
   else:R=[tuple((k,i) for i in z) for k in (range(10) if level else (0,4,7,9)) for z in it.combinations(range(4),n)]
   for row in R:
    p=initp(prodij(row,C),fw)
    if p:ret.setdefault(p,(row,C))
 return ret
def lead(rs,gs):
 pp={}
 for p,v in rs.items():
  arr=[sum(gs[i] for i in m) for m,c in p]
  if arr.count(min(arr))<=1: continue
  q=clean(tuple(k for i,k in enumerate(p) if arr[i]==min(arr)))
  if q:pp.setdefault(q,(v,p))
 return pp
def fixed(q):
 return ''.join(A[i] for i in q)
def disp(rs):
 for p,vp in rs.items():
  print(show(p),vp[0])
if __name__=='__main__':
 g=m.WG
 p=calcP(level=2); print('p',len(p),len(lead(p,g)),flush=True)
 t=ccat()
 print('t',len(t),len(lead(t,g)))
 ch=calcCH()
 print('ch',len(ch),len(lead(ch,g)))
 pickle.dump((t,p,ch),open('init0.pkl','wb'))
