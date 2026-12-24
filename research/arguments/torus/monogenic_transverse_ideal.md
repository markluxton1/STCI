# Recovering a pure orbit arrangement from a monogenic transverse ideal

**Scope.** Let \(k\) be algebraically closed of characteristic zero and
\(Z\subset\mathbf P^3_{[z:x:y:w]}\) a pure curve (no zero-dimensional
associated points) with entire fundamental cycle
\(\sum_i n_i[C_{U_i,V_i}]\), where the distinct supports are
\(C_{U,V}=[1:r:Ur^3:Vr^4]\), \(U_iV_i\ne0\), and
\(m=\sum n_i\). We recover the homogeneous ideal from its *actual*
transverse algebra, not from the cycle alone. The further spectral
monogenic hypothesis below is essential.

## The shape lemma and homogeneous contraction

On \(zxyw\ne0\) set
\[
 r=x/z,\qquad q=xy/(zw)=U/V,\qquad
 \eta=zy^2/(x^2w)=U^2/V.
\]
Thus \((U,V)=(\eta/q,\eta/q^2)\); these are unimodular torus
coordinates. Reversal fixes \(q\) and inverts \(\eta\). The three cubic
character graphs \(z^2y-x^3=0,zy^2-x^2w=0,y^3-xw^2=0\)
are respectively \(\eta=q,1,q^{-1}\); the two outer graphs meet at
\((1,1),(-1,-1)\).

Over \(K=k(r)\), let \(J_Z\subset K[q^{\pm1},\eta^{\pm1}]\) be the
transverse ideal. Assume that the spectral values \(q_i\) are pairwise
distinct and that \(q-q_i\) generates the maximal ideal of each local
Artin algebra (allow the reduced length-one case). Each local algebra
is then \(K[q]/(q-q_i)^{n_i}\): the powers from 0 through \(n_i-1\)
give the successive nonzero one-dimensional quotients. By the Chinese
remainder theorem, with
\[
 P(T)=\prod_i(T-q_i)^{n_i},
\]
there is a unique \(L_r\in K[T]\), \(\deg L_r<m\), such that
\[
 J_Z=(P(q),\eta-L_r(q)).
\]
The inverses of \(q,\eta\) exist in this quotient since all
\(q_i,\eta_i\ne0\). This is the shape lemma under a separating projection
and full local lengths (cf. [Cox--D'Andrea, Lemma 2.2](https://arxiv.org/pdf/2112.10306));
the CRT proof here works directly over \(K\) because the support points
are rational. See the stronger existing
[single-full-block theorem](minimal_spectral_annihilator_layers.md#a-single-full-block-on-each-used-quadric-in-smaller-degree-at-most-five)
and the [generic spectral algebra cyclicity criterion](chow_endpoint_spectral_module_and_cores.md#5-transfer-to-the-actual-endpoint-lattices-and-isolate-the-missing-information).

The coefficient of \(T^{m-1}\) in \(P\) is \(-M_1=-\sum n_iq_i\).
The values \(L_r(q_i)=\eta_i\) locate the paired marks; the further
Taylor coefficients determine their actual local structures. In the
reduced distinct-spectrum case \(L=\sum_i\eta_i\prod_{j\ne i}
(T-q_j)/(q_i-q_j)\). With repeated spectral values, a general linear
projection of \((q,\eta)\) may instead separate the support and induce a
generator on each local algebra, provided each has embedding dimension
at most one; finite point separation and nonzero tangent maps impose
finitely many open conditions. A local algebra of embedding dimension
two cannot be monogenic. Retain its full primary ideal instead.

For \(S=k[z,x,y,w]\), the actual homogeneous ideal is recovered degree
by degree by
\[
 I(Z)_d=\ker_k\left(S_d\longrightarrow K[T]/(P),\quad
 D\longmapsto D(1,r,r^3L_r(T)/T,r^4L_r(T)/T^2)\right).
\]
Indeed a form in the kernel vanishes on the full generic local
structures, so its image in \(\mathcal O_Z(d)\) would generate a sheaf
supported in dimension zero if not identically zero. Purity excludes
such a subsheaf. This recovers both endpoints as part of the closure;
the same proof uses the full generic transverse algebra when
monogenicity fails. This is the coordinate version of pure primary
contraction in the [pure-fiber classification](full_chow_scheme_fibers.md#exact-classification-by-generic-ideals-and-finite-quotients).

For reduced distinct-spectrum marks the formula with constant \(L\) is
\[
 I(Z)=\big((zw)^m P(q),\ (zw)^{m-1}(zy^2-x^2wL(q))\big)
                  :(zxyw)^\infty .
\]
Both arguments of the ideal are homogeneous polynomials with
denominators cleared. Their torus ideal is exactly the interpolated
point ideal pulled back along \(r\). The saturation is essential:
the unsaturated projective pair can contain coordinate-boundary curves.
For general reduced marks, the intrinsic weight blocks and their
maximum ranks give the sharper finite homogeneous generation result
from the [sharp arrangement-generators analysis](sharp_arrangement_generator_degrees.md). They are not the
same as the kernel for a moving \(L_r\).

## Spectral cyclicity and the quartic-quintic extension test

For an *actual* proper \((4,5)\) CI with entire support as above,
the hypotheses of the shape lemma follow from its degree and divisor
class. The quartic \(F\) is irreducible: if \(H\mid F\) is a proper
factor of degree \(j\), then its intersection with the quintic is
proper, supported on the same translated quartics, and has degree
\(5j\), divisible by 4, impossible for \(1\le j\le3\).
Each \(Q_i=xy-q_i zw\) is the unique containing smooth quadric, and
\(F|_{Q_i}\) has class \((4,4)\). It cannot contain two different
quartic graphs of class \((3,1)\) in the common ruling convention,
or one with multiplicity at least two. The values \(q_i\) are therefore
distinct. Locally at the generic point of each curve the restriction
to \(Q_i\) has order one, so \(F\) and \(Q_i\) are transverse and
\(F\) is smooth there. Consequently \(q-q_i\) generates the transverse
maximal ideal on \(F\), hence also on the CI. This recovers a special
case of the already established single-full-block theorem cited above,
not a new general spectral cyclicity result.

Normalize a hypothetical singleton to \((q,\eta)=(1,1)\), put
\(u=q-1\), and write \(L^{[j]}=1+\sum_{i=1}^j c_i(r)u^i\).
The successive ideals of a monogenic transverse graph are
\((u^n,\eta-L^{[n-1]})\). For a homogeneous equation \(D\), put
\(\widehat D(q,\eta)=D(1,r,r^3\eta/q,r^4\eta/q^2)\).
If \(D\) vanishes modulo \(u^j\), the next extension condition is exactly
\[
 [u^j]\widehat D(1+u,L^{[j-1]})
       + c_j(r)\,\partial_\eta\widehat D(1,1)=0.
\]
Taylor expansion modulo \(u^{j+1}\) proves it also when the indicated
derivative of the equation is zero. Because \(\widehat F_\eta\)
is nonzero by the transverse hypothesis, the quartic determines the
coefficient, and the quintic must accept that same value at each step
\(j=1,\ldots,4\). In coordinates \(h=U-1\), \(j'=U^3-V^2\)
the first coefficients are \(c_1-1,c_1+1\); writing the tangent
ratio as \([h:j']=[rA:B]\) gives \(c_1=(B+rA)/(B-rA)\) wherever defined.

A quintic outside \(FS_1\) satisfying all five length conditions
(counting the initial reduced containment) would meet the integral
quartic properly and contain \(5[C]\), exhausting degree twenty.
Conversely such a singleton CI would pass them. This reformulates
the already established [quartic carrier exclusion R-0001](../../results/quartic_carrier_exclusion.md),
not an independent proof of it or an existence assertion.

## A fourth-layer graph with no fifth-layer quintic

For a genuine control with a coordinate-boundary residual curve take
\[
 \begin{aligned}
 F&=x^4-2z^2xy+z^3w,\\
 G&=zy^4-2x^2y^2w+2xyzw^2-z^2w^3 .
 \end{aligned}
\]
With \(Q=xy-zw\), \(H=z^2y-x^3\), \(K_0=zy^2-x^2w\),
direct multiplication yields
\[
 F=-xH-z^2Q,\qquad z^3K_0=H^2-x^2F,\qquad
 zG=K_0^2-w^2F .
\]
In \(z=1\), \(F\) is the smooth affine graph
\(w=2xy-x^4\), where \(G=(y-x^3)^4\).
The quartic is irreducible (the chart is a graph and no component lies
in \(z=0\)), and the quintic does not vanish identically on it.
At \(z=0\) their common support is \(\Lambda=V(z,x)\).
The generic affine length and the proper intersection degree give
the entire cycle \(4[C]+4[\Lambda]\). In particular it is not
an entire translated arrangement.

Here \(F/r^4=1-2U+V\), and the restriction of \(\widehat G\) to
\(F=0\) is \(r^{12}(U-1)^4\).
The formal graph has \(\eta=q^2/(2q-1)
=1+u^2-2u^3+4u^4+O(u^5)\). Its coefficients extend indefinitely,
but the given quintic fails at length five: \(U-1=u+O(u^2)\), so the
order-four coefficient is \(r^{12}\ne0\).

The source calculation for every truncation of this *fixed* graph,
and verified over the rationals, is
\[
\begin{array}{c|rrrrr}
 n&1&2&3&4&5\\\hline
 \dim (I_n)_4&18&7&1&1&1\\
 \dim (I_n)_5&35&20&9&5&4\\
 \dim ((I_n)_5/FS_1)&31&16&5&1&0
\end{array}
\]
where \(I_n\) is the homogeneous contraction of the length-\(n\)
jet on this graph. To reproduce the exact rank computation, for each
\(d\in\{4,5\}\), \(\ell=0,\ldots,4d\), enumerate
\((i,j)\ge0\) with \(3i+4j\le\ell\),
\(2i+3j\ge\ell-d\), giving the monomials
\(z^{d-\ell+2i+3j}x^{\ell-3i-4j}y^iw^j\).
Put \(h=U-1\); then \(V=1+2h\), and \(h\) is a uniformizer.
The rank of the block is the rank of the \(n\)-row matrix
\[
 a_{b,(i,j)}=\sum_{t=0}^b2^t\binom{i}{b-t}\binom jt,
 \qquad 0\le b<n
\]
(with binomial coefficients outside the range zero). Summed ranks
are \((17,28,34,34,34)\) and \((21,36,47,51,52)\),
respectively; subtract them from \(\binom{d+3}{3}\).
Distinct intrinsic weights are independent powers of \(r\)
with constant jet coefficients on this graph. Thus no mixed-weight
cancellation is omitted. Multiples \(FS_1\) have dimension 4.
These small rational matrices reproduce the numerical table; the
critical last entry has a separate geometric proof:

If a quintic \(D\) vanishes to order five on the graph, its restriction
has degree at most five in \(y\) and must be
\[
 D(1,x,y,2xy-x^4)=a(x)(y-x^3)^5,\qquad a(x)\in k[x].
\]
Here the leading \(y\)-coefficient on the left is polynomial,
so divisibility over \(k(x)\) already gives polynomial \(a(x)\).
Set \(y=x^3/2\), hence \(w=0\): the left side has degree at most
15 in \(x\), the right side is \(-a(x)x^{15}/32\). Thus \(a\) is
constant. Set \(y=0\), hence \(w=-x^4\). No surviving monomial
can have \(x\)-degree 15, since \(b+4j=15\), \(b+j\le5\),
\(b,j\ge0\) has no integer solution. Thus \(a=0\).
The integral quartic then divides \(D\), as claimed.

This exhibits an actual fourth layer with exactly one nonmultiple
quintic class and failure to extend any quintic to the fifth layer.
Its residual line illustrates why a failed local extension only leaves
unallocated projective degree in an arbitrary proper CI. It forces
further translated marks only under the additional entire-orbit-support
hypothesis.
