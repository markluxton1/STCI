from thick52 import *
for p,a,X in [(31,10,11),(31,-1,0),(37,4,-7),(7,-1,0),(13,-1,0),(19,-1,0),(31,28,-11)]:
 if X==0:X=next((k for k in range(p) if (16*k*k+27)%p==0),None)
 if X is None:continue
 def tp(f):
  n,d=s.cancel(f.subs({u:a,x:X})).as_numer_denom()
  return (int(n)*pow(int(d),-1,p))%p
 f=[tp(q) for q in t]
 if f[0]==0: print('inf',p,a,X,f);continue
 v=f[1]*pow(f[0],-1,p)%p
 print('p,u,x,y',p,a,X,tp(y),'m',f,'v',v,'Av',tp(A.subs(r,v)),'Ap',tp(A.diff(r).subs(r,v)),'degs',[s.degree(s.Poly(q.subs(u,a),x,modulus=p)) for q in eq])
