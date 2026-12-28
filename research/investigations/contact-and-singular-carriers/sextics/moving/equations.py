import sympy as s
from functools import lru_cache
U,V=s.symbols('U V')
def forbidden(rho):
    return [(i+3*j,3*i+j) for i in range(41) for j in range(41) if (i-j-rho)%4==0 and (i+3*j<rho or 3*i+j<40-rho)]
@lru_cache(None)
def basis(rho,r=8,v=1):
    mon=[(j,d-j) for d in range(r+1) for j in range(d+1) if not v or d+(j if v>0 else d-j)<=8]
    M=s.Matrix([[u**j*w**k for j,k in mon] for u,w in forbidden(rho)])
    return [sum(a*U**j*V**k for (j,k),a in zip(mon,y)) for y in M.nullspace()]
if __name__=='__main__':
 for rho in range(5,36):
    bb=basis(rho); print(rho,len(bb), [s.Poly(f,U,V).total_degree() for f in bb], 'U',len(basis(rho,8,-1)), 'all',len(basis(rho,8,0)))
    if bb and rho<=20:
        for p in bb[:3]:print('  ',s.factor(p))
