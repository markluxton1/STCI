# Excluding first quotient \(\mathcal O(-7)\) for sextic pairs

**Scope.** Over an algebraically closed field of characteristic zero take
a proper homogeneous \((6,6)\) complete intersection \(X\) with sole
reduced support
\(C=[s^4:s^3t:st^3:t^4]\subset \mathbf P^3_{z,x,y,w}\).
The first saturated quotient of its nilradical cannot be
\(\mathcal O_{\mathbf P^1}(-7)\).
This conclusion is conditional on the indicated exact finite ranks,
verified by the accompanying scripts. It does not use any assumption
on a choice of pencil generators, type of surface singularities or
absence of common singularities.

## 1. Which ribbon remains

Use [the all-pairs sextic reduction](../../../../arguments/carriers/sextic_pair_reduction.md),
including its *constant-direction triple and its actual defects*,
[the triple transition formula](../../../../arguments/normal-geometry/quartic_pair_obstruction.md) §5,
and [the two-triangle criterion](../../../../arguments/torus/singleton_weight_availability.md)
in checkout 1132587e. The generic local algebra is curvilinear of
length nine. The defect divisors satisfy \(D_8=2T\) and \(2D_2\le T\).
When the first quotient is \(\mathcal O(-7)\), \(\deg T=11\) and
the kernel line has constant direction in the balanced frame.
The two separate coordinate directions are impossible by
[the axis argument](axis-endpoint.md), which uses only the elementary
weighted bound in §1 of [the mixed note](mixed-endpoint.md) and
the source extremum bounds. No later mixed calculation is needed
for these two directions.

On \(z=1\) take
\[
 v=y-x^3,\quad b=w-x^4,\quad u=b-\tfrac32 x v.
\]
All remaining kernel lines have the form \(u+\theta v\) with
\(\theta\ne0\). By the actual ambient torus
\((x,y,w)\mapsto(\mu x,\mu^3y,\mu^4w)\), normalize to
\[
 m=u-\tfrac12 v .
\]
This is the kernel with \(f=1,\ g=-1\) in the plane frame of the mixed
note. On the curve write \(x=t\).
Let \(q(t)\) be the affine expression of a homogeneous equation of
the **actual** defect divisor \(D_2\), and write \(d=\deg D_2\).
The cited reduction gives \(3\le d\le5\) in this orbit.

At generic order two the triple is \(m=\beta v^2\).
The pole divisor of the corresponding local coefficient is \(D_2\)
by the contraction calculation in the all-pairs reduction.
The transition on the second chart is explicit. With
\[
 W=y/w,\quad a'=x/w-W^3,\quad b'=1/w-W^4,\quad
 u'=a'/2,\quad v'=-3Wa'+2b',
\]
substitution gives
\[
 v'=t^{-7}v\bmod v^2,\qquad
 u'-v'/2=t^{-7}(\beta+h)v^2\bmod v^3,\qquad
 h=-\frac38\sum_{i=2}^5t^{-i}.
\]
Indeed on the triple \(y=t^3+v,\ w=t^4+(3t+1)v/2+\beta v^2\).
The change of support coordinate in a quadratic coefficient affects
only terms of order three and higher. Hence \(q\beta\) is regular on
the finite chart and \(t^{7-d}q(\beta+h)\) is regular at infinity.
Consequently
\[
 [t^{-j}]\left(q\sum_{i=2}^5t^{-i}\right)=0
 \quad(1\le j\le6-d),\qquad
 q\beta=\frac38\left[q\sum_{i=2}^5t^{-i}\right]_{\ge0}. \tag{6}
\]
Here nonnegative powers are retained on the right. The denominator
\(q\) is permitted to have zeros at either or both endpoints.
For \(d=3,4,5\), the allowed spaces of \(q\)'s have dimensions
\(1,3,5\) respectively. These statements need no enumeration of
the supports of the remaining defect divisors.

## 2. From the triple to constraints on a single global functional

Use \(P_t=\sum_{\rho=5}^{35}t^{-\rho}P_\rho(U,V)\) from the two-triangle
criterion, where \(U=i+3j,\ V=3i+j\). Use \(L,M\) only as polynomial
variables in this note and set
\[
 L=U+tV,\qquad M=V.
\]
The logarithmic coordinates \(\xi=\log(x/t)\), \(\eta=\log(y/t^3)\)
act on \(P_t\) by
\[
 \xi=(1+3t)D+3Q,\qquad \eta=(3+t)D+Q,\quad
 D=\partial_L,\quad Q=\partial_M.
\]
Here \(D,Q\) also denote their images in the apolar algebra.
The first-direction relation puts \(Q\) in the square of the
maximal ideal, and \(D\) is a uniformizer of the length-nine
algebra. Thus \(Q=\sum_{i=2}^{8} c_i(t) D^i\), and
\[
 v=-8t^4D\bmod D^2,\qquad
 m=4t^3\big[Q+t(1+2t)(1+3t)D^2\big]\bmod D^3 .
\]
These follow by expanding \(v=t^3(e^\eta-e^{3\xi})\),
\(b=t^4(1-e^{4\xi})\) and using **\(x=t e^\xi\)** in the definition
of \(u\). In particular (6) implies
\[
 c_2=t\,p/q,\qquad
 p=-(1+5t+6t^2)q+6t^4\left[q\sum_{i=2}^5t^{-i}\right]_{\ge0}.
 \tag{7}
\]
This \(p\) depends linearly on \(q\) and has degree at most \(d+1\).
The top possible degree \(d+2\) cancels in (7).

The weighted bound \(D^iQ^j=0\) for \(i+2j>8\) imposes a linear
condition on the entire tuple \(P_\rho\). Denote the space cut out by
this condition and both endpoint triangles by \(\mathcal W\).
For \(k=0,1\) and \(0\le2j\le8-k\) use the Laurent polynomials
\[
 F_{j,k}=t^{35-j}(8-2j-k)!\,j!\,[L^{8-2j-k}M^j]P_t .
\]
Up to the indicated power of \(t\), these are evaluations on
\(D^{8-2j-k}Q^j\). In the local algebra,
\[
 D^{8-2j}Q^j=c_2^jD^8,\qquad
 D^{7-2j}Q^j=c_2^jD^7+j c_2^{j-1}c_3D^8
\]
with the second term zero for \(j=0\). Therefore
\[
 \begin{aligned}
 F_{j,0}&=(p/q)^jF_{0,0} &&(0\le j\le4),\\
 q^2F_{j+2,1}-2qp F_{j+1,1}+p^2F_{j,1}&=0 &&(j=0,1).
 \end{aligned} \tag{8}
\]
The recurrence is a polynomial identity after clearing the displayed
denominators. It follows by expanding the two terms above, including
when \(c_2=0\).

The coordinate \(v\) projects to a basis for the first quotient on
the finite chart. The top multiplication divisor computed on \(v^8\)
is \(2T\). The adjunction differential of the top functional in this
frame is a nonzero scalar times \(F_{0,0}\,dt\), since
\(v^8=(-8)^8t^{32}D^8\) and \(dw=4t^3dt\) on the branch.
This is exactly the conversion in §2 of the mixed note.
It follows that \(F_{0,0}\) is the affine coefficient of a section
of \(\mathcal O(22)\) with divisor \(2T\).
Since \(2D_2\le T\), the first line of (8) reads
\[
 \boxed{F_{j,0}=q^{4-j}p^j r,\qquad r=\tau^2,\qquad
        \deg\tau\le11-2d,\quad \tau\ne0.} \tag{9}
\]
A nonzero scalar is absorbed in \(\tau\). Thus the whole top row is
determined by the triple and the leftover effective divisor \(T-2D_2\).
Equation (8) then uses the first lower row. No lower-rank description
of a hypothetical specialization is required.

## 3. The finite calculation

The standalone verifier `python3 -B fixed_direction.py` uses standard
Python and Macaulay2 in read-only mode. Assertions must be enabled.
The options `--emit 4` and `--emit 5` output the respective Macaulay2
input. All calculations in this section take place in the prime field
of order 65521. The lift to the characteristic-zero statement is in §4.

1. For each \(\rho=5,\dots,35\) independently, solve on the 45
   ordinary monomials of degree at most eight the vanishing conditions
   (3) of the mixed note. The direct sum has dimension 360.
   Expand \(U^i V^j=(L-tM)^i M^j\) and set all coefficients of weighted
   degree greater than eight to zero. The remaining \(\mathcal W\) has
   dimension 40. In the expansion the term with \(a\) factors of
   \(-tM\) contributes to the shifted coefficient with indices
   \((j+a,8-i-2j-a,35-\rho-j)\), the third index denoting the
   exponent of \(t\) after the indicated scaling.
2. Extract the linear maps \(F_{j,0},F_{j,1}\) on this kernel.
   Their exponents lie between \(0\) and \(22+j+k\) inclusive.
   For the top row the resulting \(125\times40\) matrix has rank 40.
   Row elimination gives a left inverse and 85 compatibility rows.
   Substitute (9) into those rows, writing \(q\) in any basis of (6)
   and treating the \(23-4d\) coefficients of \(r\) as variables.
   The compatibility rows span five independent equations of degree
   four in the \(q\)-parameters, linear in \(r\).
3. Use the left inverse on (9) to recover the 40 coordinates of the
   putative functional. Substitute these into the second line of (8).
   Every coefficient of \(t\) must vanish. These new equations have
   degree six in the \(q\)-parameters and are still linear in \(r\).
   For the verifier’s chosen left inverse, the spans of these rows
   before taking consequences of the degree-four rows have dimensions
   9, 33, 38 for the three choices of \(d\).
   The intermediate left inverse can be chosen arbitrarily since the
   initial compatibility equations are retained.
4. At \(d=3\), normalize the single \(q\)-parameter to one.
   The resulting kernel for \(r\) has basis
   \[
    -t^3+2t^4-2t^6+t^7,\qquad -t+t^9.
   \]
   Each nonzero member has order one or three at zero, inconsistent
   with \(r=\tau^2\).
5. For \(d=4,5\), let \(S\) be the polynomial ring on respectively
   three and five coordinates of \(q\), and \(R=23-4d\).
   Write the coefficients of \(r\) as a column of size \(R\).
   Each row obtained above defines a homogeneous element of \(S^R\).
   Let \(N\) be the quotient of \(S^R\) by the span over \(S\) of all
   these rows. The verifier checks the ordinary gradings explicitly,
   then computes the following finite Hilbert function values.

| \(d\) | \(R\) | degree-four rows | degree-six rows | \(E\) | \(\dim(S^R)_E\) | \(\dim N_E\) |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 7 | 5 | 33 | 17 | 1197 | 0 |
| 5 | 3 | 5 | 38 | 12 | 5460 | 0 |

Thus every monomial of degree \(E\) times every standard basis vector
lies in the row span. At any geometric \(q\ne0\) take a nonvanishing
coordinate raised to the power \(E\). Substitution forces all
coefficients of \(r\) to vanish, a contradiction even with the
square condition omitted.

## 4. Why reduction is sufficient

A hypothetical pair supplies the finite polynomial identities above
in characteristic zero, with \(q,\tau\ne0\). Their coefficients are
rational and all numerical denominators are units at 65521. Existence
would imply existence over a number field by the Nullstellensatz.
At a place over that prime, normalize \(q,\tau\) separately to be
integral and have nonzero reductions. Under \(q\mapsto a q\),
\(\tau\mapsto b\tau\), rescale the dual tuple by \(a^4 b^2\).
The identities are preserved. Its entire top row (9) is now integral
and \(F_{0,0}\) has nonzero reduction.

In fact all coefficients of the dual tuple are integral. Otherwise
a further scalar of positive valuation clears their denominators and
makes the reduced tuple nonzero, still satisfying the homogeneous
linear constraints defining \(\mathcal W\). Its entire top row is
zero, contradicting injectivity in step 2. Reduction of the original
normalized tuple therefore gives an actual solution of (6)–(9) over
the algebraic closure of the residue field. The finite calculation
excludes this. No surjectivity in lifting coefficient spaces, preservation
of exact pole orders or reduction to an actual positive-characteristic
complete intersection has been assumed.

This argument excludes the full \(\mathcal O(-7)\) row when combined
with the two axis exclusions. It does not address
\(\mathcal O(-6)\) or \(\mathcal O(-5)\) by itself. A useful feature is
that it uses the two highest weighted rows of an actual global
functional and the actual triple pole divisor, with no classification
of the rest of the nilpotent multiplication.
