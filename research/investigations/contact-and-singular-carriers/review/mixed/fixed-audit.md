# Independent audit of the constant-direction exclusion

Reviewed the following files under `../../sextics/weights` against checkout
`1132587e7c8522d30556664d9b88dfd2c5e3aec1`.

| File | SHA-256 |
|---|---|
| fixed-direction.md | `67210ea9dc1bae685e81ce8a09b2348ac4e0fc310af27ba7f50b42f82e3727e6` |
| fixed_direction.py | `8f7a7a6fe9a0fc95963d4f8cfb761ae72bf4d6db7e15621f679fb2ca75bf3717` |

**Conclusion.** I find the exclusion of the entire \(E_1=\mathcal O(-7)\)
case sound for proper homogeneous sextic pairs in characteristic zero with
sole reduced support \([s^4:s^3t:st^3:t^4]\). This is an independent review
of a provisional result. It does not exclude either remaining first quotient.
The [endpoint audit](audit.md) supplies the two coordinate-axis cases,
the curvilinearity and divisor inputs, and the differential conversion.

## Geometry

I checked the constant-direction defect calculation of
`research/arguments/carriers/sextic_pair_reduction.md` and §5 of
`research/arguments/normal-geometry/quartic_pair_obstruction.md`.
In the saturated triple, \(v\) generates the first quotient locally
and \(m=\beta v^2\) generically. Over a discrete valuation ring with
parameter \(a\) the image is spanned by \(1,v,a^{-e}v^2\), with \(e\)
the positive part of the pole order of \(\beta\). This gives exactly
the coefficient of \(D_2\). Purity justifies the generic contraction.

The ambient torus rescales \(u,v\) by weights four and three, giving
the normalization \(m=u-v/2\) for every direction off the axes.
Direct substitution in the opposite chart gives
\[
 v'=t^{-7}v+O(v^2),\qquad
 m'=t^{-7}\left(\beta-\frac38\sum_{i=2}^5t^{-i}\right)v^2+O(v^3).
\]
Thus \(q\beta\) is polynomial and the transition forces (6).
The dimensions for \(d=0,\ldots,5\) are \(0,0,0,1,3,5\).
The upper bound follows from \(2D_2\le T\) and \(\deg T=11\).
In particular affine degree drops at infinity are allowed.

In the generic logarithmic chart, \(D=\partial_L\) generates the
maximal ideal, and \(Q=\partial_M\) belongs to its square. To second
order set \(Q=c_2D^2\). Expanding \(x=t\exp\xi\) in the coefficient
of \(v\) gives
\[
 m-\beta v^2=4t^3\{c_2+t(1+2t)(1+3t)-16t^5\beta\}D^2
              \pmod{D^3}.
\]
Hence \(c_2=tp/q\) with the stated signs. In the next weighted row,
\(D^{7-2j}Q^j\) has two terms, contributing respectively
\(c_2^j\) and \(j c_2^{j-1}c_3\) to the coefficients of \(D^7,D^8\).
The second difference in (8) follows after the shift by \(t^{-j}\).
This calculation avoids dividing by \(c_2\).

On the finite chart \(v\) is a basis of the first quotient.
The socle evaluation of \(v^8\) carries the factor \(t^{32}\) and
\(dw=4t^3dt\), giving the shift 35. The resulting polynomial has
divisor \(2T\) as a section of \(\mathcal O(22)\). From
\(2D_2\le T\) we recover \(F_{0,0}=q^4\tau^2\) up to scalar,
including the vanishing at infinity. This proves (9).

## Finite checks

I examined the code and ran `python3 -B fixed_direction.py`.
At 65521 the 360-dimensional triangle space reduces to dimension 40
after the weight constraint. The top projection has rank 40.
The normalized degree-three residual kernel has orders one or three.
The Macaulay2 checks of the two graded quotients gave zero in degrees
17 and 12. Their prequotient dimensions are respectively 1197 and 5460.

I independently used 1279 and a different set of unknowns. Starting
with the weighted constraint, write
\[
 t^{35}P_t=\sum_{i+2j\le8}F_{j,k}(t)
 \frac{(U+tV)^i(tV)^j}{i!j!},\qquad k=8-i-2j .
\]
An original term \(t^a U^bV^c\), \(0\le a\le30\), contributes
exponent \(a-c\) to a shifted coefficient with \(j\ge c\).
Allowing all exponents from \(-j\) to 30 therefore suffices.
I imposed zero on coefficients outside the weight interval and
both forbidden triangles at every weight within it.
Of the resulting 805 columns, 765 pivoted. The 40 free columns all
belong to the top row. This proves the needed injectivity directly.

I substituted (9) in these reduced equations and used the resolved
\(k=1\) rows to impose both recurrences. The raw degree-six dimensions
can vary with the left inverse because the compatibility equations
can be added. All compatibility equations were retained. At \(d=3\)
I obtained the same two-dimensional span and odd orders. For \(d=4,5\)
I formed a new matrix with target \(S^{23-4d}\) generated in degree zero,
checking homogeneity and the target grading. Macaulay2 gave zero
in the same two graded components. This means every monomial of the
given degree times each standard vector belongs to the generated module,
excluding all geometric points with \(q,r\ne0\).

## Characteristic zero and reproduction

Descend the finite equations and nonvanishing conditions to an algebraic
point. At a place over the test prime normalize \(q,\tau\) independently,
rescaling the tuple by the corresponding product of fourth and second
powers. The top is integral with nonzero reduction. A negative valuation
on any remaining coefficient would allow rescaling the tuple to a
nonzero reduced solution of the homogeneous linear conditions with
zero top. Injectivity forbids this. Thus reduction applies to the whole
normalized tuple without any lift of a chosen modular basis. It also
allows the reduced forms to acquire common zeros or lower affine degree.

I ran the independent scripts with Python 3, SymPy 1.14 for the first
script and Macaulay2 1.26.11 on PATH for the second. I also checked the
large graded components directly with FLINT 3.6.0 modular LU, independently
of Macaulay2. The third script uses the 64-bit Unix ABI and accepts
`FLINT_LIBRARY` to override `/opt/homebrew/lib/libflint.dylib`.

For this last check I reduced degree-six equations modulo all degree-two
multiples of the degree-four equations and kept the independent remainder.
Multiplying these generators to degree 17 or 12 gives explicit matrices
over the field of order 1279.

| Defect degree | Matrix size | Direct rank |
|---|---|---|
| 4 | 1539 by 1197 | 1197 |
| 5 | 6045 by 5460 | 5460 |

```sh
python3 -B fixed_geometry.py
python3 -B constant_check.py
python3 -B fixed_span.py
```
