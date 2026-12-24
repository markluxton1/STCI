# Independent audit of endpoint exclusions

Reviewed against checkout `1132587e7c8522d30556664d9b88dfd2c5e3aec1`.
This is a provisional proof review. The sources checked in
`../../sextics/weights` were

| File | SHA-256 |
|---|---|
| mixed-endpoint.md | `d53f30a58d53fb2b5b88159afc967e8e9ed6926a77dbd0d4c4de03dfd8dc1c1d` |
| mixed_endpoint.py | `63952be6ef68e813c86030f47afd1290744c51f7d768b5239d9be7f89993b8d2` |
| mixed_rigidity.py | `1023f0efdaa4cbdec342b34e747483db9b529674cad0aaa5cd3130ff26b4127d` |
| axis-endpoint.md | `bdda307faa9e3f8181c1ebf47d051731e65d551198826c8decc962274619c66a` |
| axis_endpoint.py | `65cbbf44778426dcf2865f2d71de415660673d07fe6b4d2c260345414e9f08d0` |

I checked the proofs and ran each producer script with `python3 -B`.
The original axis note identified the wrong end of the last row. Its corrected
text uses the first entry, \(b_5\). I find the endpoint conclusions sound.

## Hypotheses and geometric input

The question concerns proper pairs of homogeneous sextics over an algebraically
closed field of characteristic zero with sole reduced support
\(C=[s^4:s^3t:st^3:t^4]\). Write \(J\) for the nilradical on the intersection.
The input from `research/arguments/carriers/sextic_pair_reduction.md`
is needed for **every** such pair. I checked its normal-order argument
and the referenced blowup and saturated-layer proofs. The quadric restriction
bounds each order by two. The exceptional intersection formula gives
\(4u=-20\) at zero residual degree if both are two, impossible by nefness.
Order one and Bézout give generic algebra \(k(C)[v]/v^9\).
The first saturated quotient \(E_1=\mathcal O(-\ell)\) has
\(5\le\ell\le7\). The last layer is \(E_8=\omega_C(-8)\).
Perfect multiplication \(E_4^2\simeq E_8\) gives
\(D_8=2D_4\) pointwise, where \(D_i\) measures \(E_1^i\to E_i\).

The kernel line of \(N_C^*\to E_1\) in the two displayed cubic columns
has coordinates \((f,g)\) of degree \(7-\ell\), with no base point.
On \(z=1\), its class is \(fa+g(2b-3ta)\) with \(a=y-x^3,b=w-x^4\).
The logarithmic first symbols of these two frame vectors are
\(-8t^3\partial_V,-8t^4\partial_U\). Membership in \(J^2\) generically
therefore forces the weighted bound in §1. For a generically curvilinear
pure curve of length \(m\ge2\), a kernel parameter has weight two and
a complementary one weight one. Monomials of weight at least \(m\)
give precisely the ribbon-ideal bounds stated there, by purity.

I checked the projection formula and central test against
`research/arguments/torus/{marked_apolar_realization,singleton_weight_availability,singleton_extremal_rank_bounds}.md`.
Homogeneity over \(k[z,w]\) forces the union of both forbidden triangles.
The fixed-branch functional is \(P_t/4\), up to a constant.
Its derivative rank nine gives rank at most nine on its largest coefficient
by minors. No limit is assumed to be a CI. The center must have rank six,
hence the largest weight lies between 20 and 35.

## Mixed slope

Suppose \(f\) has a simple zero at zero. Put
\(\lambda=f'(0)/g(0)\), \(L=\lambda U-V\), \(M=U\).
Only the 25 columns \(L^iM^j\) with \(i+2j\le8\) are possible.
I checked the producer's degree-40 wedge bound, integer interpolation,
discard of exact powers at zero and unit tests at 65521. The two outer
unit coefficients force each nonzero algebraic root to reduce to a unit.
One can descend the finite conditions to an algebraic point, normalize
a vector at a prime above 65521, then reduce. Splitting nonunit pivots
on the squarefree quotient covers all residue roots. Nonzero kernels
are lines with nonzero \(a_{80}\). The rank bound forces
\(\partial_M P=\sum_{d=2}^8 c_d\partial_L^d P\). Comparing
\(L^6,L^4M\) yields \(112a_{42}a_{80}=30a_{61}^2\).

The independent script `independent_mixed.py` works directly in characteristic
zero. It takes 24 integer sums of rows and interpolates their full signed
cofactor vector \(v\) using the crude degree bound 70. The gcd of evaluations
of \(v\) on all rows contains all candidate roots. The check that no such
root annihilates all coordinates of \(v\) ensures a line kernel there.
The resulting counts for weights 20 through 35 are
\((32,32,28,24,20,14,8,8,0,\ldots,0)\).
The quadratic leaves eight roots each at 26 and 27, all with derivative
rank exactly nine. The polynomial at 27 is \(h=h_2h_6\) of §4 and has
no common root with its reciprocal. This last fact already excludes the
mixed torus-invariant direction \([f:g]=[\lambda t:s]\) by reversal.
Arbitrary mixed slopes at the two ends need not be reciprocal.

At zero, \(a\) generates \(E_1\). The order of its eighth power in \(E_8\)
is the order of \(t^{24}\partial_V^8P_t\,dw\) up to a constant.
For clarity, the trace pairing for \(w=t^4\) identifies \(dt\) with
\(q\mapsto\operatorname{Tr}(q/(4t^3))\), exactly extraction of the
\(t^3\) coefficient on the basis \(1,t,t^2,t^3\).
Thus the conversion is regular duality at the ramified point.
The order is \(27-\rho\) by \(a_{80}\ne0\), excluding 26 by parity.

## Forced continuation and central rank

At 27 the nine successive \(L\)-derivatives stay a basis over the Laurent
series field and remain independent upon restriction to \(M=0\).
Solving for \(\partial_M\) is triangular over the power series ring.
The exponential in §3 is the unique solution of this linear equation
with the given initial polynomial at \(M=0\). Its 17 tangent directions
are equally spanned by the nine derivatives and \(M\) times their eight
positive orders. Over both exact fields the independent ranks are 16
at orders 1 to 3 and 17 at orders 4 through 22.

I checked the rational coefficient algebra, unit inverses, divided powers,
residual equations and central indexing in `mixed_rigidity.py`. At orders
1 to 3 the columns other than the new coefficient of \(c_1\) are independent.
The reserved variables \(X,Y,Z\) have weights 1,2,3. Orders through eight
yield 18 independent constraints on the 19 monomials at weight 12.
This forces a unique normalized point or the origin. The origin gives
zero center. Changing \(X\ne0\) to one rescales rows and columns by units.

Two additional scripts independently test this deduction.

* `obstruction_check.py` uses the split prime 1279 and integrates the
  differential equation in \(M\) using ordinary monomial coefficients.
  It evaluates residual products at 19 points in \(X=1\), checking the
  full evaluation matrix is invertible on the weight-12 space. For all
  eight roots the weight-12 rank is 18 and the null line is nonzero
  at \(X^{12}\). Invertible pivot minors lift, giving rank lower bounds
  in characteristic zero for these chosen equations.
* `reconstruct_hankel.py` recovers a candidate through order 17 at eight
  further splitting primes without using the producer's coordinates.
  Rational reconstruction supplies a trial only. Integer arithmetic in
  \(\mathbf Z[x]/h\) then verifies the recurrence, normalization and every
  forbidden evaluation through order 17. If \(D\) clears the denominators,
  each central moment \(b_j\) is scaled by \(8! D^{26-2j}\), preserving
  rank. All 36 five-by-five minors vanish exactly. This proves rank at
  most four, independently of any inference from a small modular rank.
  The producer's exact elimination gives equality on both factors.

## Opposite axis and scope

If \(f\) vanishes to order at least two or identically, the limit is
\(L=-V, M=U\). The verified ranks 25 for weights 22 to 35, and 25
after adding \((21,23)\) at 21, imply the claimed exclusions via (8)
and (9) of the extremal rank source. At 21 the first nonzero row has
degree 11, giving \(144\ge160\). At 20 the forced \(b_5\ne0\) gives
\(k=u=0\). Independently, `axis_check.py` gives the rank-15 derivative
span on the sole kernel line at 21. At 20 the kernel has dimension two.
Two ten-by-ten determinants of constant row and column projections of
its derivative matrix pencil are coprime, and the remaining projective
point has rank 15. Thus every point has rank above nine.

Reversal exchanges the two ends. **Any such sextic pair would have
\(f(0)g(\infty)\ne0\)**. This does not exclude all sextic pairs or settle
any other degree. All calculations treat necessary conditions.

## Independent replay

Use Python 3 with SymPy 1.14 and assertions enabled in this directory.
The independent scripts do not import the producer's code.

```sh
python3 -B independent_mixed.py
python3 -B obstruction_check.py
python3 -B reconstruct_hankel.py
python3 -B axis_check.py
```
