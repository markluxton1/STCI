# Exact spectral realization on invariant quartic carriers

The opposite endpoint plane of an invariant quartic carrier identifies the
spectral cusp with a smooth branch along an intersection of length two.
The [relative conductor and mate chart](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#2-one-conductor-algebra-over-the-whole-parameter-line)
records exactly when a mate descends through that identification, including
when the branches coalesce. Eliminating the carrier parameter from those
equations gives the exact spectral image and its normalization. The same
parameter recovers the paired marks, up to a common scale and ambient reversal.

## Scope and exact inverse

Work over an algebraically closed field of characteristic zero. In ambient
coordinates \([z:x:y:w]\), write the intrinsic torus weights as \((0,1,3,4)\).
The translated quartic with paired Chow mark \([1:u:v]\) is
\(C_{u,v}=[s^4:s^3t:u st^3:v t^4]\), with \(uv\ne0\). We first consider
proper \((4,b)\) pairs with invariant ideal, \(b\ge6\), whose entire
fundamental cycle consists of these curves. This includes all reduced
such pairs. Use the monic spectral projection of the full Chow form,
\[
 P(Q)=Q^b+c_1Q^{b-1}+\cdots+c_b,\qquad c_b\ne0.
\]

**Exact criterion.** The spectrum is realized by an invariant pair if and
only if \(c_1=0\) and there is a \(\lambda\in k\) satisfying
\[
 \begin{aligned}
 D_c(\lambda)&=\sum_{j=2}^b c_j\lambda^{j-2}=0,\\
 E_c(\lambda)&=\sum_{j=5}^b (j-4)c_j\lambda^{j-5}=0.
 \end{aligned} \tag{1}
\]
In the orientation in which the quartic has weight four, the full paired
marks above this spectrum are exactly
\[
 [\rho(1-\lambda q):q:1],\qquad \rho\in k^\times,
 \tag{2}
\]
with \(q\) running over the roots of \(P\) with their multiplicities and with
one common \(\rho,\lambda\) for the arrangement. The other orientation is
obtained by ambient reversal \([z:x:y:w]\mapsto[w:y:x:z]\), which preserves
\(q=u/v\) and sends \((u,v)\) to \((v^2/u^3,v^3/u^4)\). For each admissible
choice of oriented carrier the construction gives a unique invariant CI ideal.

**Actual image with at least three distinct marks.** With at least three
distinct spectral roots, (1) and (2) describe the entire actual spectral
and paired Chow images of proper \((4,b)\) pairs, including noninvariant
sources with repeated components. By [STCI-R-0087](../../results/quartic_three_support_vanishing.md#statement),
any such source has a proper invariant full-ideal limit of the same
bidegree with the same entire cycle. Conversely every arrangement supplied
by the inverse is realized by an invariant pair. This determines the
possible full Chow cycles in this range while allowing different embedded
schemes above a cycle.

## The conductor equations in spectral coefficients

For the weight-four orientation the quartic is
\[
 F=x^4+\rho\lambda z^2xy-\rho z^3w. \tag{3}
\]
In the quotient torus put \(q=xy/(zw)\), \(r=x^4/(z^3w)\), and
\(\xi=1/q\). On a paired mark these characters have values \(u/v,1/v\),
respectively. On (3) they satisfy \(r=\rho(1-\lambda q)\). Dividing the
opposite endpoint coordinates \((v^2/u^3,v^3/u^4)=(r/q^3,r/q^4)\) by
\(\rho\) gives the parametrization
\[
 S=\xi^2(\xi-\lambda),\qquad T=\xi^3(\xi-\lambda),\qquad
 T^3=S^4+\lambda ST^2.
\]
This is the \(\Gamma_\lambda\) family of the
[relative conductor account](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#3-the-relative-picard-interpretation).
It also appears geometrically as a plane section on the
[reversed quartic carrier](elliptic_line_carrier_restriction.md#restricting-an-actual-mate-to-the-spectral-cusp).
For \(\lambda\ne0\), the cuspidal branch at \(\xi=0\) and smooth branch at
\(\xi=\lambda\) have respective tangents \(T=0\) and \(T=\lambda S\).
Their intersection has length two. The descent of
\(p(\xi)=\xi^bP(1/\xi)=1+\sum_{j=1}^b c_j\xi^j\) consequently imposes
\[
 c_1=0,\qquad p(\lambda)=p(0),\qquad
 p'(\lambda)=-2\lambda c_2-\lambda^2c_3. \tag{4}
\]
The latter two equations are the agreement of values and linear terms
along the intersection. At \(\lambda=0\), the coalesced branch has
semigroup \(\langle3,4\rangle\) and the missing coefficients are
\(c_1,c_2,c_5\).

To eliminate \(\lambda\) without losing the coalesced fiber, apply the
relative remainder test (RC2). Reduce \(p\) modulo \(\xi^4(\xi-\lambda)^2\)
and call the remainder coefficients \(r_0,\ldots,r_5\). For \(j\ge5\),
Taylor division of \(\xi^{j-4}\) at \(\lambda\) gives
\[
 \xi^j\equiv(j-4)\lambda^{j-5}\xi^5-(j-5)\lambda^{j-4}\xi^4
 \pmod{\xi^4(\xi-\lambda)^2}.
\]
It follows that \(r_1=c_1\), \(r_5=E_c\), and
\(r_2+\lambda r_3+\lambda^2r_4=D_c-\lambda^3E_c\). Thus (1) with
\(c_1=0\) gives the same ideal as RC2 over the whole carrier-parameter
line, including over nonreduced bases. The ordinary spectral cusp sees
the first equation. The others come from this carrier family.

## Recovering equations and the full Chow marks

The [eigenform reduction](spectral_closure_degree_tests.md#a-uniform-spectral-resultant-for-4b)
gives, after reversal if necessary, a weight-four quartic and a
weight-\(3b\) mate normalized by the coefficient of \(y^b\). The
quartic has nonzero \(z^3w\) coefficient, because otherwise it has a plane
factor, so it has form (3). Dividing an available mate monomial
\(y^{b-3i-4j}w^{2i+3j}x^iz^j\) by \(y^b\) gives
\(\rho^{i+j}S^iT^j\) on (3), where \(i,j\ge0\) and \(3i+4j\le b\).
The normalized restriction is a polynomial in \(\xi\) of degree at most
\(b\) and constant term one. At each translated support its zero order
is the generic CI length. Indeed on \(z=1\) the torus is a product in
coordinates \((x,q,r)\), with \(w=x^4/r\) and \(y=qw/x\). Its two
equations are the carrier graph and this one polynomial in \(\xi\).
The root multiplicities sum to \(b\), so the normalized restriction
is exactly \(p\) and satisfies (1).

Conversely RC3 in the [actual mate chart](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
expresses a polynomial \(p\) from (1) as a sum of the \(S^iT^j\) in the
same weight bound. To lift each monomial, multiply the corresponding
available mate monomial by \(\rho^{-(i+j)}\). The carrier (3) is integral
as a primitive linear polynomial in \(w\), and the lifted mate has
nonzero restriction \(p\), so the pair is proper. All roots of \(p\) are
finite and nonzero, as its leading coefficient is \(c_b\ne0\) and its
constant is one. Also \(p(\lambda)=1\) by (1), so \(r\ne0\) at every mark.
The local quotient calculation gives the prescribed lengths at the marks
in (2). These curves exhaust the degree \(4b\). Finally, two normalized
lifts for the same \(p\) agree on the dense torus of (3), so they differ
by a multiple of \(F\). This proves uniqueness for the oriented carrier.

## Image, normalization and comparisons

In the centered coefficient space with \(c_b\ne0\), the image in (1) is
set-theoretically the hypersurface \(\operatorname{Res}_\lambda(D_c,E_c)=0\).
Both leading coefficients are units on this open. The incidence over
\(\mathbf A^1_\lambda\) is an open part of a vector bundle of rank \(b-3\),
since the coefficient matrix on \((c_2,c_5)\) has determinant one. The
incidence is smooth and irreducible, and its map to coefficient space is
finite by \(D_c\). At the spectrum with only \(c_3,c_b\) nonzero, the fiber
is the single reduced point \(\lambda=0\), since
\(E_c=(b-4)c_b\lambda^{b-5}\) and \(D'_c(0)=c_3\). The generic degree of
the finite map is bounded by that fiber length, so the incidence is the
normalization of the reduced image. In particular the spectrum generically
recovers \(\lambda\), and then the admissible paired marks are given by
(2) with the common scale and the two orientations. The spectrum
\(P=Q^b+c_b\) is squarefree and is realized at \(\lambda=0\). Hence the
same hypersurface is the closure of reduced translated CI spectra inside
the open \(c_b\ne0\).

The [earlier homogeneous resultant](spectral_closure_degree_tests.md#a-uniform-spectral-resultant-for-4b)
has an extraneous component of the test at its infinite-root chart.
For example \(P=Q^b+c_5Q^{b-5}+c_b\) with both displayed coefficients
nonzero is centered and satisfies that resultant because \(c_2=0\).
In (1), \(E_c(0)=c_5\), and at a nonzero root of \(D_c\),
\(E_c=(5-b)c_5\ne0\). Generically in \(c_5\) this spectrum is squarefree.
It descends on the cusp and is excluded from the actual spectral image.

Paired information matters even for a realized spectrum. For the
squarefree \(P=Q^b+c_b\), (1) forces \(\lambda=0\). The realized marks have
constant \(v\) in one orientation and constant \(v^3/u^4\) in the other.
The arrangement \((u,v)=(q^2,q)\) at the same roots has neither property,
so it has the same entire spectral polynomial as a realized arrangement
and admits no \((4,b)\) realization of its reduced cycle.

## Equal weights at opposite spectral marks

For \(b=2n\ge6\) and \(a\ne0\), consider \(P(Q)=(Q^2-a^2)^n\). Its
first moment vanishes. It has an invariant realization exactly when
\(n\) is even. In fact \(p(\xi)=(1-a^2\xi^2)^n\) has \(c_2=-na^2\), so
\(\lambda=0\) is excluded. At a nonzero \(\lambda\), put
\(d=1-a^2\lambda^2\). The two gluing conditions in (4) give
\(d^n=1\) and \(d^{n-1}=-1\). Thus \(d=-1\), requiring even \(n\) and
\(\lambda^2=2/a^2\). Conversely those carrier values satisfy (4).
This recovers the invariant spectra used in the
[powered exceptional comparison](spectral_closure_degree_tests.md#powered-exceptional-cycles-full-nonclosure-and-spectral-closure).

In particular a \((4,6)\) cycle of two opposite marks with weights
\((3,3)\) cannot have an invariant realization or a proper invariant
limit of the same cycle. The [two-support carrier calculation](two_support_quartic_source_reduction.md#setup-and-the-all-degree-reduction)
then confines any such actual pair to its common-character loci, since
outside them an irreducible extreme coefficient gives that limit.
For opposite \(q\), common \(u\) and common \(v^2/u^3\) are equivalent,
and common \(u^2/v\) means the two \(u\)-coordinates are opposite.
The criterion leaves open actual two-support pairs on these loci and
\((3,3)\) profiles with spectral marks that are not opposite. The
[quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
also lies outside the invariant chart. The unrestricted singleton question
remains open.
