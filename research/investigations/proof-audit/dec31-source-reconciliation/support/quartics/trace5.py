import sympy as s
r,A,t,p,h=s.symbols('r A t p h')
a,b,c,d=A/2,(1+t)/4,(1-t)/2,1
def trace(a,b,c,d,p,q=1):
 R=a+b*r; S=c+d*r; W=R+r*S/2; L=W+r*S; De=a*d-b*c
 T= -c*(-R*L-3*W**2/2)/r**5+a*(-r*S*L+3*W**2-3*W*r*S)/r**6
 P=((3*W+r*c)*W**2-(3*R+a+r*c/2)*W*r*S)/r**5
 l1,l2,l3=[s.expand(P).coeff(r,-i) for i in [1,2,3]]
 pol=sum(s.expand(P).coeff(r,i)*r**i for i in [0,1])
 eq=[]
 for i in range(3):
  f= (q*r-p)**2*((5*L+(i-2)*W)*De/r**4+3*T)-3*(q*r-p)*(pol*(q*r-p)+q*l1)/r
  e=s.expand(f).coeff(r,-1-i)
  eq.append(s.expand(e*16))
 return [s.expand(8*x) for x in [p*l1-q*l2,p*l2-q*l3]]+eq
eq=trace(a,b,c,d,p)
if __name__=='__main__':
 D=h*h-h+1; E=h*h+2
 for e in eq:
  n,den=s.cancel(e.subs({A:(h+1)**2/D,p:(h+1)*(h+2+t)/E})).as_numer_denom()
  red=s.rem(n,t**2-3*h**2*(h-1)/D,t)
  print(s.factor(red.coeff(t,0)/den),s.factor(red.coeff(t,1)/den))
 print('GB')
 print(s.groebner(eq,t,p,A,order='grevlex'))
