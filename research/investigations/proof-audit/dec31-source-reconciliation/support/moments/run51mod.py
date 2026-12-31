from sympy.polys.polyconfig import setup; setup("USE_HEU_GCD",False)
import sys; from modtail import quint
import sys
import stci_m4 as m
import sympy as s
r=m.r
for c in [4,16]:
 p=1+r;h=c+r
 ph=s.expand(-(r*p+h)*(3*(r*r*p*p+h*h)+2*r*r*(p*h.diff(r)-h*p.diff(r)))/(2*r**5))
 t=ph.coeff(r,-2)/ph.coeff(r,-1)
 A=r-t
 k=s.cancel(-sum(s.expand(A*ph).coeff(r,i)*r**i for i in range(0,6))/A)
 a=m.classify(p,h,k)
 print('data',p,h,k,t,a['psi'],a['splitting'],a['rank'])
 s1=[a['psi'].coeff(r,-i) for i in range(1,8)]
 i=a['rank']
 print([s.factor(sum(r**l*z for l,z in enumerate(b))) for b in s.Matrix(7-i,i+1,lambda j,l:s1[j+l]).nullspace()])
 D=[s.factor(sum(r**l*z for l,z in enumerate(b))) for b in s.Matrix(7-i,i+1,lambda j,l:s1[j+l]).nullspace()][0];C=-sum(s.expand(D*a["psi"]).coeff(r,j)*r**j for j in range(12));print("theta",C/D);quint(p,h,k,C/D)
