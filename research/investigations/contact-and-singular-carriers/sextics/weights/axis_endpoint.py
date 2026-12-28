"""Opposite axis at an extremum. Run python3 -B axis_endpoint.py.
The finite-field rank is a lower bound in characteristic zero.
"""
from mixed_endpoint import forbidden, choose

for rho in range(21,36):
    pts=list(forbidden(10,rho))
    if rho==21:
        pts.append((21,23))  # i=6,j=5, i+j=11
    # At lambda=0, L=-V, M=U.
    rank=len(choose(pts,0))
    assert rank==25
    print(rho,rank)
