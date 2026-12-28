# The trace test for a defective triple

Use the same singleton sextic and first line
\(L=\mathcal O_{\mathbf P^1}(-6)\) as in [the primitive argument](primitive.md).
Let \(a=\deg D_2\in\{1,2,3\}\). This account gives a short test that
excludes a dense open in each of the three families and all endpoint
defects of degree one. Exceptional members require further checks.
These are restrictions on supported sextics of arbitrary pencil orders.

## Coordinates, weights and the trace

Use the same \(t,u,v,T,U,V\) and opposite homogeneous frame as in
[the primitive proof](primitive.md). A moving direction has
\(A=a_0+bt,\ B=c+dt,\ \Delta=a_0d-bc\ne0\).
Put
\[
 m=B u-A v,\quad e=(du-bv)/\Delta,\qquad
 M=(d+cT)U-(b+a_0T)V,\quad E=(-cU+a_0V)/\Delta.
\]
On the pure triple, \(m=\beta e^2\). Write \(g\) for the binary
form of degree \(a\) defining its pole divisor and \(f=g\beta\).
The [two-chart gluing calculation](../../../../arguments/normal-geometry/mf6_and_nonnormal_structures.md)
gives
\[
 P=-\frac{(2A+tB)(12A^2+3t^2B^2-4\Delta t^2)}{8t^5},\qquad
 f=-(gP)_{\ge0},\qquad g'(1/t)=t^{-a}g(t),\qquad
 f'(1/t)=t^{4-a}(f+gP).
\]
Here prime indicates the opposite expression, not differentiation.
The condition is that \(f'\) be a polynomial and the pairs
\((g,f),(g',f')\) both be coprime. Indeed the two corrections glue
when \(\beta'(1/t)=t^4(\beta+P)\), and the negative degree of
\(\mathcal O(a-4)\) makes the correction unique. This convention for
\(m\) is the negative of the one in R-0198.

Choose affine Bézout coefficients \(\alpha g+\kappa f=1\), similarly
in the opposite chart. Put
\[
 h=\alpha e^2+\kappa m,\qquad j=g m-f e^2,
 \qquad e^2=g h-\kappa j,\qquad m=f h+\alpha j.
\]
Use their opposite analogues \(H,N\). The three functions \(e,h,j\)
have generic orders at least \(1,2,3\) on \(Z\), respectively.
Use those weights and reduce \(e^2\) by the displayed identity so each
monomial contains at most one copy of \(e\). This computation is exact
through weight eight, since the substitution never lowers weight and
all terms of weight at least nine vanish on \(Z\).

The overlap has triangular leading terms
\[
 E=t^{-6}e+\cdots,\qquad H=t^{a-12}h+\cdots,\qquad
 N=t^{-8-a}j+C(t)e h+\cdots,
\]
with omitted terms of strictly higher respective weights. Indeed in the
ordinary double filtration \(M=t^{-8}(m+P e^2)\) modulo weight three,
where the initial weights of \(e,m\) are one and two. Thus the coefficient
of \(h\) in \(H\) is \(t^{a-12}\). For \(N\) the entire weight-two
combination reduces to \(t^{-8-a}j\), and the remaining terms of weight
three are multiples of \(eh\). Neither an invariant \(Z\) nor a change
by an arbitrary automorphism of the conormal bundle is assumed.

Use the functional of the primitive proof on
\(e^i h^q j^b\) of weight \(k=i+2q+3b\) from a chosen starting weight
through 8, with \(i=0,1\). Order by increasing \(k\), then decreasing
\(b\). The leading exponent for the opposite section
\(w^8 T^s E^i H^q N^b\) is \(D-s\), where
\[
 D=32-6i-(12-a)q-(8+a)b.
\]
Thus the identical triangular reduction keeps only negative exponents
strictly greater than \(D\), and produces one equation per
\(0\le s\le D\). If the matrix has full column rank, the trace must
vanish. This is impossible because \(e^8\) generates the socle generically
and its polynomial coefficient in units of \(dt\) is nonzero. It suffices
to use the monomials in the indicated weights. Even if the chosen
generators satisfy extra relations on the actual curve, any actual trace
still annihilates the displayed rows.

## Dense-open exclusions

The [checker](defects.py) uses \(p=1009\), Laurent arithmetic with
\(e^2=g h-\kappa j\), and the preceding triangular reduction. Run
`python3 defects.py`. The following specializations all give full column
rank. The nonzero pivot products certify characteristic-zero rank for
these rational specializations. The tuples list \((a_0,b,c,d)\).

| Degree | Tuple | \(g\) | First weight | Equations | Gaps | Product mod 1009 |
|---:|---|---|---:|---:|---:|---:|
| 1 | \((3/2,-1/4,3/2,1)\) | \(t-1\) | 6 | 37 | 21 | 464 |
| 2 | \((2,1,3,4)\) | \(1+t-1203t^2/508\) | 6 | 36 | 13 | 135 |
| 3 | \((2,1,3,4)\) | \(3+5t+2t^2+2t^3\) | 6 | 35 | 5 | 47 |

For degree three even weight seven through eight gives 11 rows, five
gaps and pivot product 867. All displayed pairs are coprime in both
charts. One may use the Euclidean algorithm locally where its leading
coefficients remain units. The chosen Bézout identity also follows by
solving a linear system, with the coprime resultant invertible.
Thus the same nonzero-minor argument works in an open neighborhood
of each specialization.

For degree three all moving directions and projective binary cubics
are allowed before the open coprimality conditions. For degree two
there is one linear condition on \(g\), the vanishing of
\([t^{-1}]gP\). If the functional is identically zero we have a
primitive correction, incompatible with an actual degree-two defect.
The remaining family is an open in a projective line bundle over an
open of the irreducible direction space. For degree one and an interior
pole, [R-0198, equation (11)](../../../../arguments/residuals/triple_quartic_interpolation.md#linear-direction)
identifies the family modulo the parameter torus with an open of
\(t_*^2=3\rho^2(\rho-1)/(\rho^2-\rho+1)\).
The rational function is nonsquare by the simple zero at one. The
first row uses \(\rho=2,t_*=-2\), on that irreducible curve. Therefore
the possible interior degree-one triples are confined to finitely many
torus orbits. The degree-two and degree-three conclusions are proper
closed restrictions in their respective families.

## Degree-one endpoint orbits

By the same classification, after reversal one has \(g=t\) and
one of the following choices. Run `python3 end1.py` for the reductions.
Here \(d=1\), \(2b+c=1\) in the first two rows, and
\(x=2b-c\). Only one residue embedding of each quadratic field
is needed.

| Parameters | Reduction mod 1009 | First weight | Gaps | Pivot product |
|---|---|---:|---:|---:|
| \(2a_0=1+x,\ x^2+4x+6=0\) | \((27,518,983,1)\) | 6 | 21 | 132 |
| \(a_0=0,\ x^2=-2\) | \((0,14,982,1)\) | 5 | 21 | 939 |
| \((a_0,b,c,d)=(0,1,-2,1)\) | same | 3 | 21 | 928 |

Thus every endpoint orbit is excluded independently of its later layers.
