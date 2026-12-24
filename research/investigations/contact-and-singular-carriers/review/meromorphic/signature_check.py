"""Algebra in the collar signature bound. Finite orbit and Seifert tests supplement the proof."""
from arithmetic import a,b,e,n,c,dd,s,K,R,vanishes,M0
from math import gcd
from fractions import Fraction as Fr

# Direct minimal-resolution adjunction and subsequent plane genus inequality.
two_g=2+a+(n+e)/b*(e*c-9*e+dd)
vanishes(two_g-2-a*(c-5)/4-a*dd/(4*e))
Amax=(a-1)*(a-2)-4*e*(e-1)-two_g
vanishes(Amax-M0-e*(e-1)*c/b)
vanishes(K(a,e)-Amax-(a-3*e)*(a-4*e)-7*a/2+8*e-e*(e-1)*c/b)
vanishes(6*K(a,e)-5*(a*a-4*e*e)-a*a+21*a*e-44*e*e)
vanishes(e*c*(n-1)-R(a,e)-(b-a)*K(a,e)-(a*K(a,e)-e*c-R(a,e)))
print('adjunction, genus, and signature transfer identities hold')

def tri(k):
    return s.eye(k-1)-s.Matrix(k-1,k-1,lambda i,j: int(i==j+1))
def inertia(M):
    # Exact congruence diagonalization, retaining zero and isotropic pivots.
    M=s.Matrix(M)
    plus=minus=0
    while M.rows:
        i=next((i for i in range(M.rows) if M[i,i]),None)
        if i is None:
            pos=next(((i,j) for i in range(M.rows) for j in range(i) if M[i,j]),None)
            if not pos: break
            i,j=pos
            M[i,:]=M[i,:]+M[j,:]
            M[:,i]=M[:,i]+M[:,j]
        M.row_swap(0,i)
        M.col_swap(0,i)
        p=M[0,0]
        if p>0: plus+=1
        else: minus+=1
        M=M[1:,1:]-(M[1:,0]*M[0,1:])/p
    return plus,minus,M.rows

for q in range(2,513):
    vals=[Fr(min(i,q-i),q) for i in range(1,q) if gcd(i,q)==1]
    mob=sum(int(s.mobius(h))*h for h in s.divisors(q) if (q//h)%2)
    assert sum(vals)==Fr(len(vals),4)-Fr(mob,4*q)
    assert sum(vals)>=Fr(len(vals),6)
print('Möbius identity and mean-distance floor for q=2..512 checked')
# The node, a cusp, ordinary triple point, and other isolated Brieskorn plane germs.
for p,q in [(2,2),(2,3),(3,3),(2,5),(3,4)]:
    S=s.kronecker_product(tri(p),tri(q))
    m=(p-1)*(q-1)-gcd(p,q)+1
    distances=[]
    for i in range(1,p):
        for j in range(1,q):
            theta=(Fr(i,p)+Fr(j,q))%1
            if theta: distances.append(min(theta,1-theta))
    assert len(distances)==m
    for k in range(2,15):
        U=s.kronecker_product(S,tri(k))
        pos,neg,null=inertia(U+U.T)
        bound=sum((k*theta.numerator-1)//theta.denominator for theta in distances)
        assert min(pos,neg)>=bound>=(Fr(k,6)-1)*m
        assert pos+neg+null==S.rows*(k-1)
        if p==2 and q==3 and k in (6,7,12):
            print('cusp k, two signs, zero, lower bound',k,pos,neg,null,bound)
print('exact inertias and strict angular lower bound for 65 controls checked')
