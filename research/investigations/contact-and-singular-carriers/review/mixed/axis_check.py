"""Independent rational test on the opposite axis. Run python3 -B axis_check.py."""
from math import comb
from random import Random
from sympy import Matrix, Poly, QQ, symbols
from independent_mixed import points, cols

def columns(u,v):
    return [(-v)**i*u**j for i,j in cols]

def derivative_matrix(vector):
    # Coefficient matrix for the derivatives of P divided by factorials.
    c=dict(zip(cols,vector))
    return Matrix([[c.get((i+k,j+l),0)*comb(i+k,i)*comb(j+l,j)
                   for i,j in cols] for k,l in cols])

def check():
    for r in range(20,36):
        mat=Matrix([columns(u,v) for u,v in points(r)])
        ker=mat.to_DM().nullspace().to_Matrix()
        print(r,'linear rank',25-ker.rows)
        if r>=22:
            assert ker.rows==0
        if r==21:
            assert mat.col_join(Matrix([columns(21,23)])).to_DM().rank()==25
            assert ker.rows==1 and derivative_matrix(ker.tolist()[0]).to_DM().rank()==15
        if r==20:
            assert ker.rows==2
            H,K=map(derivative_matrix,ker.tolist())
            assert K.to_DM().rank()==15  # the remaining projective point
            x=symbols("x")
            rng=Random(1)
            def projection():
                return Matrix([[rng.randint(-2,2) for ij in cols] for k in range(10)])
            g=Poly(0,x,domain=QQ)
            for _ in range(2):
                # If H+xK had rank <=9 then every projected determinant would vanish.
                m=projection()*(H+x*K)*projection().T
                d=Poly(m.det(method='domain-ge'),x,domain=QQ)
                assert d.degree()==10
                g=g.gcd(d)
            assert g.degree()==0
    print("opposite axis excluded at all weights by characteristic-zero ranks alone")

if __name__=="__main__":
    check()
