import sympy as s
from sympy.polys.rings import ring
from sympy import QQ
from chart import transition, B,B1,B2,B3,C,C1,C2,D,D1,t as tt
T=tt
pars=[B,B1,B2,B3,C,C1,C2,D,D1]
P=[s.Poly(u,*pars,tt,domain=QQ) for u in transition(1)]
R,t,a,b,c,d,e,j,k,l,n,p,q,r,h,g=ring("t,a,b,c,d,e,j,k,l,n,p,q,r,h,g",QQ)
one=R.one

def slice_ge(P,m):
 return R.from_dict({(u[0]-m,)+u[1:]:v for u,v in P.items() if u[0]>=m})
def obs(delta,fn,H,A=5,hr=0,top=5,firstconst=0):
 # Homogenizing degrees are i-1 for delta and i-2 for H.
 data=[(fn,1,0)]
 defs=[]
 for start,stop in [(0,3),(4,6),(7,8)]:
  for z in range(start,stop):
   n0,i,j=data[z]
   if j:
    n1=delta*H*n0.diff(t)-n0*(i*delta.diff(t)*H+j*delta*H.diff(t))
    data.append((n1,i+1,j+1))
   else:
    data.append((delta*n0.diff(t)-i*delta.diff(t)*n0,i+1,0))
  step=len(defs)+3
  deg=(step-1)*A+(step-2)*(11-2*A+hr)
  exp=7*(step-1)-deg
  cf=R.zero
  for mm,v in P[step-3].terms():
   rem=step-1; add=step-2
   z=R.one
   for h,p in enumerate(mm[:-1]):
    if p:
     f,i,j=data[h]
     z*=f**p
     rem-=i*p
     add-=j*p
   assert min(rem,add)>=0
   cf+=z*delta**rem*H**add*t**mm[-1]*QQ.convert(v)
  gaps=[cf.coeff_wrt(t,k+deg) for k in range(1,exp)]
  X=-slice_ge(cf,deg+max(exp,1))
  if exp<=0:X*=t**(1-exp)
  if exp==0:X+=firstconst
  data.append((X,step-1,step-2))
  defs.append((gaps,X,cf,exp,deg))
  if step==top:return defs

from pathlib import Path
import subprocess
def m2(name,vs,eqs,extra):
    """Generate an exact rational M2 replay of one specified ideal."""
    sv=','.join(map(str,vs))
    sf=',\n'.join(str(f.primitive()[1]).replace('**','^') for f in eqs if f)
    target=Path(name+'.m2')
    target.write_text('S=QQ['+sv+'];\nI=ideal('+sf+');\n'+extra+'\n')
    print(name,flush=True)
    subprocess.run(['M2','--script',str(target)],check=True)
