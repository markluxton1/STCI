# Total contact and multiplicity recovery from weighted endpoint curves

Use the actual entire translated arrangement and weighted coordinate convention \((X_1,Y_3,W_4)\) of the [weighted endpoint cutoff](weighted_endpoint_conductor_cutoffs.md), over an algebraically closed field of characteristic zero. These are the fixed-curve contact and explicit example portions of *STCI-pure-powers-and-endpoint-contact.md*, §§4–5. Write \(S_* = k[X_1,Y_3,W_4]\) with the indicated weights and \(P(q)\) for the finite graded Hilbert polynomial in the [regular-weighted-initial calculation](weighted_endpoint_conductor_cutoffs.md#regular-weighted-initial-pair-and-the-exact-cutoff).

## Total contact on a fixed endpoint curve

Suppose now just one end has irreducible lowest form \(H\)
of weight \(\alpha\) and hence, by the [regular weighted initial calculation (7)](weighted_endpoint_conductor_cutoffs.md#regular-weighted-initial-pair-and-the-exact-cutoff), mate initial weight
\(\gamma=12m/\alpha\). The weighted curve
\(\Gamma=V(H)\subset\mathbf P(1,3,4)\) is determined by that
one row. The second coprime initial form cuts the actual entire
weighted configuration on \(\Gamma\). At a smooth torus mark,
the multiplicity \(n_p\) is exactly the order of its nonzero
restriction in the linear series
\[
 V_\gamma=(S_*)_\gamma/H(S_*)_{\gamma-\alpha}.
\]
Indeed the scheme of the coprime pair in the chart \(X_1=1\)
is the separated fiber. In particular a singleton requires
a section in the kernel of evaluation into the \(m\)-jet
algebra at that smooth point, vanishing to order \(m\);
a nonzero section of this series that vanishes to that order
uses up the whole length whenever it is the mate initial
form.

When \(\gamma\ge\alpha\), put
\(g_H=\dim (S_*)_{\alpha-8}\), negative degrees understood
as zero. Then
\[
 \dim V_\gamma=m+1-g_H.
\]
To compute this dimension, the weight-\(\gamma\) coefficient
of \(P(q)/(1-q)\) is \(\dim V_\gamma-1\), since the only
relation removed from \(S_*/(H)\) at that degree is the
one-dimensional span of \(J\). The tail of \(P\) strictly
above \(\gamma\) is by symmetry its sum through
\(\alpha-8\). At those weights the complete intersection
quotient has the same dimensions as the weighted polynomial
ring modulo \(X_1\). The sum is \(\dim(S_*)_{\alpha-8}\),
since multiplying by powers of \(X_1\) fills each missing
weight. The total sum of \(P\) is \(m\), proving the count.

Apply the characteristic-zero Wronskian criterion
(Laksov, [Wronskians and Plücker formulas for linear systems
on curves](https://www.numdam.org/article/ASENS_1984_4_17_1_45_0.pdf),
pp. 45–66) to this fixed linear series pulled to the normalization
of the integral curve. More explicitly, the independent
sections can be expressed after a local trivialization as
functions with distinct leading orders in an adapted basis;
the leading coefficient of their full Wronskian contains
the nonzero Vandermonde in those orders. Thus the Wronskian
does not vanish identically and the sequence of vanishing
orders at a general smooth torus point is
\(0,\ldots,\dim V_\gamma-1\). At such points every
nonzero restricted section has order at most \(m-g_H\).
Consequently the actual intersection satisfies
\[
 \boxed{m-n_p\ge g_H\quad
 \text{outside a finite exceptional set for the fixed curve and series}.}
 \tag{9}
\]
For \(\alpha\ge8\) under the dimension-count hypothesis
\(\gamma\ge\alpha\), the right side is positive. This leaves
ramification or total-contact points, or singular points,
untested. The curve and the mark vary together in the original
problem; genericity of a point on a fixed curve cannot on its
own give an unrestricted exclusion.

### A cusp with missing first two coefficients at every torus point

If the lowest form at one end is \(Y_3^4-W_4^3\), of weight
\(12\), (7) gives \(\gamma=m\). In \(X_1=1\) its
torus part is parametrized by \(u=r^3,\ v=r^4\); on this
torus the parametrization is an isomorphism, with \(r=v/u\).
The restriction \(J(1,r^3,r^4)\) has degree at most \(m\)
and is nonzero by coprimality. All of its \(m\) zeros counted
with multiplicity at the actual torus marks are prescribed
by the [regular initial calculation (7)](weighted_endpoint_conductor_cutoffs.md#regular-weighted-initial-pair-and-the-exact-cutoff); hence it has degree \(m\) and is proportional to
\(\prod_i(r-r_i)^{n_i}\) with all \(r_i\ne0\).
Its coefficients of powers one and two vanish, since the
allowed exponents belong to the semigroup \(\langle3,4\rangle\).
Comparing these coefficients after normalizing the constant
term to one (or using Newton's identities on the inverse
roots) gives
\[
 \sum_i n_i/r_i=0,\qquad \sum_i n_i/r_i^2=0 .
\]
One distinct value cannot satisfy the first identity. For two
distinct values \(a,b\) of \(1/r_i\) with positive
multiplicities \(j,k\), the first would give \(b=-ja/k\),
and substitution into the second gives \(j(j+k)a^2/k=0\),
also impossible in characteristic zero. Thus there are at
least three distinct **spectral** marks \(q_i=u_i/v_i=1/r_i\)
in that chart (the spectral ratio is the same under the
reversed frame), and at least two ordinary logarithmic zeros
on the main component over \(S=0\). This applies the
[fixed-carrier missing-coefficient argument](fixed_carrier_chow_arrangements.md)
to the forced *lowest local form* only; the higher terms
of the original carrier and the original mate degree are not
assumed fixed.

## Recovering the quartic–quintic multiplicities without their values as input

For the known actual entire arrangement of the
[quartic and quintic](orbit_endpoint_examples.md#the-quartic-and-quintic),
use the established entire-support hypothesis but not its
individual multiplicities. The two lowest forms of the
quartic are \(Y_3-X_1^3\) in their respective charts, so
\(\alpha_0=\alpha_\infty=3\). The [regular initial calculation (7)](weighted_endpoint_conductor_cutoffs.md#regular-weighted-initial-pair-and-the-exact-cutoff) gives
\(\gamma_0=\gamma_\infty=20\), \(\omega_\epsilon=16\),
and \(D=10\). On each occupied mark the augmentation and unit split off \(\mathcal O\), so the [regular-end symmetry (8)](weighted_endpoint_conductor_cutoffs.md#exact-conductor-and-splitting-symmetry-at-regular-ends) makes 10 the actual largest splitting degree, not merely an upper bound. The two extreme conditions in the fixed pair
of quotient coordinates are \(u=1,\ v^2/u^3=1\).
Only \(p_\pm=(1,\pm1)\) can occur.

Set \(\tau=t^5\) and use the actual normalized quartic row
\[
 f=(u-1)+\tau(u^2-v^2)+\tau^2 v(v^2-u^3).
\]
Differentiating in \(u,v\), its row at \(p_+\) is
\((1-\tau)(1+3\tau,-2\tau)\), and at \(p_-\) is
\((1+2\tau+3\tau^2,2\tau(1+\tau))\).
After cancellation the primitive degrees in the actual
parameter \(t\) are \(5,10\), respectively. Both rows are
nonzero generically at their respective candidates. If a candidate
occurs and is repeated, the [mark length estimate (3)](weighted_endpoint_conductor_cutoffs.md#multiplicity-and-stable-log-zero-cutoffs) gives \(n_+\le3,\ n_-\le2\).
These same upper bounds hold for a simple or absent candidate.
Since their sum must be \(m=5\), both bounds are attained.
This yields \(3C_{p_+}+2C_{p_-}\) and
\(\mathcal P(S,T)=(T-1-S)^3(T+1+S)^2\).
The individual multiplicities have been recovered from a
conductor cutoff and the normal rows rather than a separate
factorization of the moving resultant. This is an actual
two-mark check only; nothing here proves that a general
defining pair has regular weighted initial pairs or sufficient
normal order-one rows at its candidates.

## Scope of the comparison

The weighted cutoff bounds the movement permitted by the two
actual endpoint fibers. It bounds repeated-mark length when
there is a moving tangent, and also applies to coefficient-ideal
powers without assuming normal order one. The regular initial
pair case supplies an exact conductor and a simultaneous degree
symmetry. The one-end contact test is only generic on a fixed
curve and linear series except in specified examples such as
the cusp. These restrictions on actual source pairs do not
establish a universal nonexistence result.

The [moving resultant quartic–quintic check](moving_orbit_resultant.md#quarticquintic-check) recovers the same two lengths by a different factorization. It does not replace the weighted conductor proof.
