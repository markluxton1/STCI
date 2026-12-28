"""Small exact regression tests including an equal-degree pencil, over QQ."""
from section_test import x,y,z,w,reconstruct,sections_from_pair,sp

def verify(a,b,F,G,cycle,ts):
    sample=sections_from_pair(F,G,ts)
    pair=reconstruct(a,b,cycle,sample,verbose=True)
    if pair is None: raise ArithmeticError('Expected a compatible tuple')
    ideal=sp.groebner([F,G],z,x,y,w,order="grlex",domain=sp.QQ)
    if any(ideal.reduce(H)[1] != 0 for H in pair): raise ArithmeticError('Different ideal recovered')
    print(f'({a},{b}) ideal recovered')

if __name__ == "__main__":
    Q=sp.Rational
    verify(3,4,z**2*y-x**3,2*z*w**3-3*x*y*w**2+y**4,
           [(1,1,2),(1,-Q(1,2),1)],[1,2,3,4,5,-Q(4,7)])
    verify(4,4,x**4-Q(5,12)*z**2*x*y-z**3*w,y**4-60*w**2*x*y+144*w**3*z,
           [(q/(1+Q(5,12)*q),1/(1+Q(5,12)*q),1) for q in (3,-3,4,-4)],range(1,6))

    from verify_controls import generators
    verify(4,5,*generators(1),[(1,1,3),(1,-1,2)],range(1,7))
    # Squaring the cubic and quartic gives a singular (6,8) instance.
    from pair_test import verify_pair
    H = z**2*y-x**3
    K = 2*z*w**3-3*x*y*w**2+y**4
    assert verify_pair(H**2,K**2,[(1,1,8),(1,-Q(1,2),4)])
    F=x**4-Q(3,2)*z**2*x*y-z**3*w
    G=y**4-Q(34,25)*w**2*x*y+Q(24,25)*w**3*z
    assert verify_pair(F,G,[(Q(2,5),Q(2,5),2),(Q(3,2),-Q(5,4),1),(4,-5,1)])
    print("Singular and repeated-mark examples on pp. 23-24 verified.")
