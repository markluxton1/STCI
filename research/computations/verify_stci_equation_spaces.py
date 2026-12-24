"""Exact weight-window checks for the whole (8,10) homogeneous ideal spaces.

This checks linear subspaces, not sampled or enumerated generator shears.
All ranks are certified uniformly for every nonzero parameter c by a
maximal minor equal to a nonzero rational constant times a power of c.
"""
from collections import defaultdict
import json
from pathlib import Path
import sympy as sp

z, x, y, w, c = sp.symbols('z x y w c')
H = z**2*y-x**3
J = y**3-x*w**2
Q = x*y-z*w
F = Q*(x*y+z*w)+z*H-w*J
G = (x**2+y*w)*H+(y**2+z*x)*J
A = F**2+z*(Q+c*z**2)*G
B = G**2
quadrics = [z*z, z*x, z*y, z*w, x*x, x*y, x*w, y*y, y*w, w*w]

def coefficient_matrices(basis):
    cols = []
    weights = set()
    for form in basis:
        col = defaultdict(dict)
        for exps, coeff in sp.Poly(sp.expand(form), z, x, y, w).terms():
            wt = exps[1]+3*exps[2]+4*exps[3]
            col[wt][(exps[2], exps[3])] = coeff
            weights.add(wt)
        cols.append(col)
    ans = {}
    for wt in sorted(weights):
        mons = sorted(set().union(*(set(col[wt]) for col in cols)))
        mat = sp.Matrix([[col[wt].get(mon, 0) for col in cols] for mon in mons])
        jet = sp.Matrix([[sum(mon[j]*col[wt].get(mon, 0) for mon in mons)
                          for col in cols] for j in range(2)])
        # Every weight coefficient vanishes at the mark p+=(1,1).
        assert all(sp.expand(sum(col[wt].values())) == 0 for col in cols)
        ans[wt] = (mat, jet)
    return ans

def check(basis, label):
    blocks = coefficient_matrices(basis)
    certificates = []
    for gap in (3, 6):
        for wt, (central, jet) in blocks.items():
            nearby = [mat for v, (mat, _) in blocks.items() if 0 < abs(v-wt) < gap]
            window = sp.Matrix.vstack(*nearby) if nearby else sp.zeros(0, len(basis))
            _, pivot_cols = window.rref()
            rank = len(pivot_cols)
            if rank:
                _, pivot_rows = window[:, list(pivot_cols)].T.rref()
                minor = sp.factor(window.extract(list(pivot_rows), list(pivot_cols)).det())
                poly = sp.Poly(minor, c)
                assert len(poly.terms()) == 1, (label, gap, wt, minor)
                (power,), coefficient = poly.terms()[0]
                assert coefficient != 0
            else:
                minor, coefficient, power = sp.Integer(1), sp.Integer(1), 0
                pivot_rows = ()
            target = jet if gap == 3 else central
            # Generic vanishing plus the monomial rank minor proves this at
            # every c != 0; all (rank+1)-minors vanish polynomially.
            for vector in window.nullspace():
                assert all(sp.cancel(v) == 0 for v in target*vector), (label, gap, wt)
            certificates.append({'weight':wt, 'gap':gap, 'rank':rank,
                                 'window_rows':window.rows,
                                 'pivot_rows':list(pivot_rows),
                                 'pivot_columns':list(pivot_cols),
                                 'minor_coefficient':str(coefficient),
                                 'minor_c_power':power})
    return {'space':label, 'dimension':len(basis), 'weights':list(blocks),
            'certificates':certificates}

def main():
    output = [check([A], 'I_8'), check([B]+[q*A for q in quadrics], 'I_10')]
    target = Path(__file__).with_name('STCI-equation-space-rank-certificates.json')
    target.write_text(json.dumps(output, indent=2)+'\n')
    for item in output:
        print(item['space'], 'dimension', item['dimension'],
              'windows', len(item['certificates']),
              'max c exponent', max(v['minor_c_power'] for v in item['certificates']))
    print('Verified for every c != 0: gap >=3 has zero first jet; gap >=6 has zero coefficient.')

if __name__ == '__main__':
    main()
