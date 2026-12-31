from scan import *
from chow import *
J=[12,12,24,12,12,-16,12,12,12,3]
def coord_m(P):
 return [(a,listrows(a),[A[i] for i in t],show(p)) for a,t,p in P]
def report(fp,gp,ls=0):
 r=candidates(fp)
 p=red2(r,gp)
 print('ties',len(p))
 z={q:a for q,a in p.items() if not sum(evvar(k,J)*d for k,d in q)}
 print([show(k) for k in z])
 if ls:
  for q,a in z.items():print(show(q),coord_m([a]))
  if ls>1:
   CS=coords()
   print('Chow',[t[0] for t in checkall(CS,fp,gp,[1]*10,J)])
   check(CS,fp,gp,[1]*10,J,True)
 return z
def red2(rs,gs):
 return test2(rs,gs)
def lex(ascending):
 return [5**ascending.index(i) for i in range(10)]
if __name__=='__main__':
 ascending=sorted(range(10),key=F.__getitem__)
 print(ascending)
 for fp in [lex(ascending),[-i for i in lex(ascending[::-1])]]:
  print(fp)
  report(fp,[25,1,0,0,5,0,0,0,0,0],2)
