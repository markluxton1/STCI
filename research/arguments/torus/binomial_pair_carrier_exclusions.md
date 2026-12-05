# Carrier exclusions for opposite U-marks at common V

Reviewed opposite-U pair exclusions (R-0119 and R-0120), reconstructed from the
[frontier argument](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/low-degree-cycles.md#no-quartic-carrier-for-the-balanced-binomial-pairs).
The scope is the entire weighted pair, not the sole-support theorem
[R-0001](../../results/quartic_carrier_exclusion.md), and not the
different opposite-V pair realized by R-0089.

Work over an algebraically closed field of characteristic zero. In
coordinates \([z:x:y:w]\), simultaneously scale the marks so the pair
is \(C_\pm=C_{\pm1,1}\), where
\(C_{U,V}=[s^4:s^3t:Ust^3:Vt^4]\).
This normalization applies to the pair with common \(V\) and opposite
\(U\). Ambient reversal preserves the normalized pair.

## No quartic carrier in any mate degree

For any positive multiplicities \(m,n\), there is no proper pair
\((F_4,G_b)\) with entire cycle \(m[C_+]+n[C_-]\).
Degree gives \(b=m+n\).

The [quartic weight table](quartic_three_support_vanishing.md#quartic-weight-spaces)
gives the quartic space through the pair as
\[
 H S_1+\langle D,B_4,B_{12}\rangle,\qquad
 H=zy^2-wx^2,\quad D=x^2y^2-z^2w^2,\quad
 B_4=x^4-z^3w,\quad B_{12}=y^4-zw^3.
\]
The first and last binomials have weights 4 and 12, while the
four multiples of \(H\) have weights 6,7,9,10.
The only common cubic is \(H\), which contains the disjoint line
\(z=w=0\); a positive-degree mate must meet that line.
There is no common quadric, and plane factors cannot carry a
translated subcycle. These observations also exclude mate degrees
one, two and three, so in the following use of the initial-sequence
lemma we have \(b\ge4\). The actual quartic is integral by the
[factor reduction](quartic_three_support_vanishing.md#actual-factors-and-spectral-separation).

### Excluding the two extreme binomials

If \(B_4\) occurs in \(F\), it is an irreducible extreme weight
component; the [regular-initial-sequence lemma](chow_realization_moment_separation.md#3-cycle-preserving-regular-initial-sequences)
gives a proper CI on \(B_4\) with the same weighted cycle.
On \(z=1,w=x^4\), the carrier is the affine plane with coordinates
\(x,y\). Its mate restriction must be a nonzero scalar times
\[
 (y-x^3)^m(y+x^3)^n,
\]
by unique factorization and the entire-cycle condition.

This is also an application of the existing
[exact invariant quartic image](invariant_quartic_spectral_image.md#scope-and-exact-inverse):
in its oriented carrier chart the paired values \(r=1/V=1\) at
\(q=\pm1\) force the carrier parameter \(\lambda=0\).
The cusp condition requires \(c_1=c_2=0\), which the spectrum
\((Q-1)^m(Q+1)^n\) cannot satisfy in characteristic zero.
The following elementary coefficient argument covers every \(b\),
including the small degrees outside that inverse theorem's stated scope.
A degree-\(b\) ambient form can have in its coefficient of \(y^{b-j}\)
only powers \(x^{i+4k}\) with \(i,k\ge0,\ i+k\le j\).
For \(j=1,2\) these omit \(x^3,x^6\), respectively.
The two corresponding coefficients of the product above are
\(n-m\) and \(((m-n)^2-(m+n))/2\). Both would have to vanish,
impossible in characteristic zero. Reverse coordinates to exclude \(B_{12}\).

The only remaining carrier is
\[
 F=HL+\lambda D,\qquad
 L=\alpha z+\beta x+\gamma y+\delta w,\quad L\ne0,\quad\lambda\ne0.
\]
The vanishing of either term would contradict integrality.

### The line comparison

The line \(T=\{y=w=0\}\) lies on \(F\) and meets the support
only at \(p_0\). Therefore \(G|_T\) has order exactly \(b\) at \(p_0\).
After reversal, which preserves the normalized pair, assume
\((\alpha,\beta)\ne(0,0)\).

If \(\alpha\ne0\), the section \(w=0\) on \(F\) has local
equation \(y^2(\alpha+\beta x+\gamma y+\lambda x^2)\) in
\(z=1\). The parenthesis is a unit at \(p_0\), so intersection
with \(G\) has length \(2b\). On the other hand the plane cuts
both marked curves to order four, giving length \(4(m+n)=4b\).
The CI curve is Cohen–Macaulay and the plane contains no supporting
component, so the two length computations are of the same proper
intersection. This is impossible.

### The remaining endpoint is of type D7

Suppose \(\alpha=0,\beta\ne0\). In \(z=1\) the equation is
\[
 (y^2-wx^2)(\beta x+\gamma y+\delta w)
       +\lambda(x^2y^2-w^2).
\]
Its first tangent cone is the double line \(w=0\) in the exceptional
plane. On that line the singular directions are the roots of
\(y^2(\beta x+\gamma y)\): one simple and one double.
At the simple direction, in the \(y\)-chart with
\(x=yX,w=yW\), translate \(X\) by \(-\gamma/\beta\).
The quadratic has the nondegenerate terms \(-\lambda W^2+\beta yX\);
additional quadratic terms divisible by \(y\) do not change
nondegeneracy. This is an ordinary node. At the double direction
use \(y=xY,w=xW\); the strict equation is
\[
 -(\lambda+\delta x^2)W^2+
 (\delta xY^2-\beta x^2-\gamma x^2Y)W+
 (\beta x+\gamma xY+\lambda x^2)Y^2.
\]
Blow up its origin. The second tangent cone is again a double line,
with singular directions \(xY^2=0\).
In the \(Y\)-chart \(x=YX,W=YV\), the simple direction has
node quadratic \(-\lambda V^2+\beta YX\); the strict first
and second double lines have distinct tangent directions at that
node. In the \(x\)-chart \(Y=xU,W=xV\), the leading terms are
\[
 -\lambda V^2-\beta xV+\beta xU^2,
\]
with the other cubic terms divisible by \(V\) or \(x^2\).
More explicitly the equation in this chart is
\[
 -(\lambda+\delta x^2)V^2+
 (-\beta x-\gamma x^2 U+\delta x^2 U^2)V+
 (\beta x+\gamma x^2 U+\lambda x^2)U^2 .
\]
The origin has two distinct tangent lines. Blow it up.
In \(U=xJ,V=xK\) the two exceptional lines are
\(K=0,-\beta/\lambda\); the strict branches \(C_+,C_-,T\)
meet the first at \(J=1,-1,0\), respectively, each
transversely (the original parameter \(x\) remains a parameter).
The surface is smooth there because the derivative in \(K\)
is nonzero on either exceptional line. The remaining direction
is in the \(U\)-chart \(x=UX,V=UW\), where the node quadratic
is \(-\lambda W^2-\beta XW+\beta UX\).
It has three distinct tangent directions for the two new lines
and the strict second double line.

Resolve the three ordinary nodes by one blowup each. All centers
in this resolution have hypersurface multiplicity two, so the
ambient point-blowup adjunction formula gives discrepancy zero
at every step. The seven reduced exceptional curves are smooth
rational curves, hence have self-intersection \(-2\) by adjunction.
The charts give the chain of five vertices consisting of the first
node exceptional, first double line, second node exceptional,
second double line, and last node exceptional, with the two
final lines attached to its last vertex. At every node, distinct
tangent directions give distinct intersections with the smooth
exceptional conic. This is the \(D_7\) resolution graph.
No global normality assumption is needed: the local singularity
is isolated and the hypersurface is \(S_2\), hence normal there.

### Cartier pullback and the disjoint test line

Let the occupied fork leaf be the one met by \(C_+,C_-,T\).
In the order just specified and then the occupied and unoccupied
leaves, the occupied column of the inverse positive Cartan matrix
is
\[
 (1/2,1,3/2,2,5/2,7/4,5/4).
\]
This is checked by multiplying by the graph matrix (diagonal 2,
off-diagonal -1 for edges).
Both marked strict transforms meet only the occupied leaf,
so the exceptional correction of the actual Cartier divisor
\(G|_F\) is \(b\) times this column by orthogonality.
This is the classical
[Mumford numerical pullback](https://www.numdam.org/articles/10.1007/BF02698717/).
The strict \(T\) misses both marked strict transforms near the
exceptional set and meets only the occupied leaf transversely.
Thus the order on \(T\) of the pulled-back mate is \(7b/4\).
The strict transform of \(T\) retains parameter \(x\), so the
same order must be \(b\), contradicting \(b>0\).
This proves the all-mate quartic exclusion for this paired support.

In fact neither degree can be below five: the plane, quadric and
unique common cubic exclusions above apply to either equation,
as does the quartic argument. In particular, for equal weights
the degree product is divisible by eight and the first possible
bidegree is \((5,8)\).

## The invariant equal-weight (6,8) case

Suppose now the ideal of a proper \((6,8)\) CI is invariant under
the intrinsic torus and its entire cycle is \(6[C_+]+6[C_-]\).
The [generator lifting theorem](../../results/torus_eigenvector_generator_lifting.md)
and the disjoint line \(z=w=0\) give opposite pure powers.
Reverse if necessary so the octic has weight eight and pure
\(x^8\), and the sextic weight eighteen and pure \(y^6\).
On the quotient torus the exhaustive weight lists give
\[
 f=1+aU+bV+cU^2+dUV+eV^2,\qquad
 g=U^6+B U^2V^3+C V^4,
\]
where vanishing at the two marks gives \(a+d=0\),
kills the odd sextic term \(U^3V^2\), and gives \(C=-1-B\).
If \(C=0\), the original sextic has plane factor \(y\),
which is impossible.

Set \(W=U^2\). This is étale at both marks, and
\(g(W,V)=W^3+BWV^3+CV^4\) is smooth at \((1,1)\):
its two partials there are \(3+B,-4-B\).
The order of \(V-1\) on this germ is the multiplicity at \(W=1\)
of \(W^3+BW+C\), at most two. Each local intersection length
with the octic must be six. Comparing \(f(U,V)\) with
\(f(-U,V)\) on the same germ gives the difference
\(2aU(1-V)\), which must vanish to order at least six.
Thus \(a=d=0\).

If \(c=0\), the remaining \(f=1+bV+eV^2\) has contact
at most four (its order in \(V-1\) is at most two).
Otherwise solve \(W=P(V)=-(1+bV+eV^2)/c\), with
\(P(0)\ne0,P(1)=1\). Substitution yields
\(P(V)^3+BP(V)V^3+CV^4\), a polynomial of degree at most
six, not identically zero by properness. It has a root of
order six at \(V=1\), so equals \(P(0)^3(1-V)^6\).
Comparing constant, linear and quadratic coefficients (only
the cubic of \(P\) contributes) gives \(P(V)=P(0)(1-V)^2\),
contradicting \(P(1)=1\). Thus no invariant equal-weight
\((6,8)\) realization exists.

The degree pair \((6,8)\) is the first admissible invariant
degree type by total degree after the quartic exclusion, for
equal weights: the degree product is divisible by eight, both
degrees are at least five, and the eigenform degree restrictions
require each degree in \(\langle3,4\rangle\) and at least one
divisible by four. These necessary degree restrictions also
form part of [R-0117](../../results/invariant_translated_cycle_degree_types.md),
whose sufficiency concerns unrestricted translated cycles, not
the particular equal-weight pair. The local exclusion above
uses R-0038, not the sufficiency in R-0117. This result does not exclude
noninvariant \((6,8)\) pairs or all higher degrees.
