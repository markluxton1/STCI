# Intrinsic eigen-equations determine spectral jets through order \(3\ell-1\)

The general cut by \((zw)^\ell\) determines the first \(\ell\)
weighted power sums. In the intrinsic eigen-equation sector it
determines the first \(3\ell-1\). The gain comes from the order
three of the second transverse coordinate after passing to a
monic spectral norm. There are actual reduced sources with the
same thick cut and different moments in order \(3\ell\).

## A monic algebra for the spectrum

Work over an algebraically closed field of characteristic zero.
Suppose a proper pair with entire translated-quartic cycle has
homogeneous eigen-generators for weights \((0,1,3,4)\) on
\((z,x,y,w)\). Orient the labels so that the normalized binary
restrictions at \(z=w=0\) are \(x^a,y^b\), respectively. Here
\(a,b\) refer to these orientations.
Let \(B=zw\) and use the transverse characters
\(u=z^2y/x^3,\ v=z^3w/x^4\), with \(t=v/u=1/q\).
The normalized restrictions on the ambient torus are
\[
 P(u,v)=F/x^a,\qquad Q(h,\eta)=G/y^b,\qquad
 h=v^2/u^3,\quad \eta=v^3/u^4.
\]
These are polynomials with constant term one. In the first row
\(u^jv^k\) comes from \(z^{2j+3k}x^{a-3j-4k}y^jw^k\), of
\(B\)-order \(k\). Reversing the coordinates gives the analogous
statement for \(h^j\eta^k\) in the second row.

Write \(P_t(U)=P(U,tU)\) and \(Q_t(W)=Q(W,tW)\). Over the
spectral parameter \(t\), the torus equations become
\(P_t(U)=Q_t(t^2/U)=0\). Put \(e=\deg_W Q_t\) and
\[
 S_Q(U)=U^e Q_t(t^2/U),\qquad
 H_D(t)=\det_{k[t,U]/(S_Q)}(P_t(U)).
\]
Here the determinant is that of multiplication on the free
\(k[t]\)-algebra defined by the monic polynomial \(S_Q\).
At \(t=0\), \(S_Q=U^e\), so \(H_D(0)=1\). On \(t\ne0\) the
cokernel is precisely the finite transverse quotient. Indeed
\(P_t=1\) at \(U=0\), so \(U\) is a unit in the cokernel
algebra. The ambient torus is the product of the intrinsic
one-parameter torus with the transverse torus. The eigenforms
cut out the pullback of this finite quotient, whose local
lengths are the actual weights \(n_i\). The order of the
determinant over the discrete valuation ring at \(t=1/q_i\)
is the length of its cokernel there. Thus
\[
 H_D(t)=\prod_i(1-q_i t)^{n_i}.
\]

## Comparing matched cuts

Suppose two such sources of the same degrees have the same
embedded cut by \(B^\ell\). The common binary ideal
\((x^a,y^b)\) fixes the orientation of the two degree labels.
Apply the
[thick-cut row comparison](two_endpoint_cut_frames.md#thicker-cuts-determine-higher-jets)
in the normalized binary frames. The row moves can preserve
the weights: project each row identity modulo \(B^\ell\) onto
its own weight and retain the corresponding weight component
of any cofactor. Then the two rows differ by \(B^\ell\) in
the original weight spaces. The changes in \(P,Q\) therefore
use terms with \(k\ge\ell\).

First fix \(Q\) and use the monic polynomial
\(\Lambda^e Q_t(1/\Lambda)\) in place of \(S_Q\).
Over \(k(t)\) the change \(U=t^2\Lambda\) identifies the two
algebras and sends \(P_t\) to \(P(t^2\Lambda,t^3\Lambda)\).
Their determinants agree as polynomials. A changed term in
\(P\) enters with the factor \(t^{2j+3k}\), so the norm is
unchanged modulo \(t^{3\ell}\).

The norm is symmetric in \(P_t,Q_t\) over \(k(t)\). Indeed,
writing their roots with multiplicities as \(\{a_i\},\{b_j\}\),
their constant terms one give the norm
\(\prod_{i,j}(1-t^2/(a_i b_j))\). This gives the same comparison
for changes in \(Q\), including changes in its degree. The two
steps are polynomial identities, so no hypothesis about the
support of an intermediate pair is needed. Taking the normalized
logarithm yields
\[
 \log H_D(t)=-\sum_{j\ge1}p_j\,t^j/j.
\]
Thus the two actual sources have the same first \(3\ell-1\)
power sums.

## Sharpness on actual sources

For \(\ell\ge1\) and nonzero \(\lambda,\mu\), take
\[
 F=x^{4\ell}-\lambda z^{3\ell}w^\ell,\qquad
 G=y^{3\ell}-\mu x^\ell w^{2\ell}.
\]
This is a proper pair, since a common surface would meet
the binary line. The torus equations are
\(v^\ell=1/\lambda\) and \(h^\ell=1/\mu\), or equivalently
\(v^\ell=1/\lambda\) and \(q^{3\ell}=\lambda\mu\).
They give \(3\ell^2\) distinct translates of degree four
and exhaust Bézout. The same embedded cut by \(B^\ell\)
persists as \(\lambda\) varies with \(\mu\) fixed, while
\(p_{3\ell}=3\ell^2\lambda\mu\) varies.
All the earlier logarithmic coefficients vanish in this family.
The product of the marks, with multiplicities, is a fixed sign
times \((\lambda\mu)^\ell\), so the multiplicative two-point
class still varies. This gives a direct comparison of the
two kinds of boundary class on one actual family.

Independent review checked the monic norm and transverse
lengths, the symmetric congruence and the sharpness example.


Varying both constants of the opposite eigen-polynomials gives a
[finite flat graph with a trace-zero rectangle](full_finite_fiber_descent.md#scope-and-the-two-opposite-equation-systems).
The monic spectral norm here does not imply cyclicity in the quadric
coordinate; [actual noncyclic controls](last_power_projection_control.md)
give a complete fiber in the graph but lose every balanced divisor in
the quadric scheme image.
