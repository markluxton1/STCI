from red import *
def tans(L):
 for i,f in enumerate(L):
  for j,h in enumerate(L[:i]):
   a1,b1=f.coeff(w),f.subs(w,0)
   a2,b2=h.coeff(w),h.subs(w,0)
   res=s.expand(a1*b2-b1*a2)
   if res==0:continue
   aa,bb,cc=[res.coeff(v,l) for l in (2,1,0)]
   if aa*cc!=0 and bb**2-4*aa*cc==0:
    z=-bb/(2*aa)
    a=a1.subs(v,z);b=b1.subs(v,z)
    if a*b==0:continue
    point={v:z,w:-b/a}
    print(point,f,h,'+ ',[str(l) for l in L if not l.subs(point) and l!=f and l!=h])
if __name__=='__main__':
 random.seed(107)
 gs=gen({'xw':1,'yw':1,'zw':1,'ww':1})
 ps=red(gs)
 L=[s.expand(ss(p)) for p in ps if len(ss(p).as_ordered_terms())<=3]+[1+2*v*w]
 tans(L)
