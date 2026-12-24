# Five translated quartics: two conics, common-carrier divisibility and ideal recovery

**Scope.** Work over an algebraically closed field of characteristic
zero. Let \(X\subset\mathbf P^3_{[z:x:y:w]}\) be the **reduced union**
of five distinct quartics \(C_{U_i,V_i}=[1:r:U_i r^3:V_i r^4]\),
with \(U_iV_i\ne0\). Put \(S=k[z,x,y,w]\), \(I=I(X)\),
\(q=U/V\), \(\eta=U^2/V\). Statements about multiplicity below
refer to a specified Cartier divisor on a graph, not to arbitrary
thickenings with the same underlying cycle.

## The two quartic nets and four exact conic spaces

Consider
\[
 \phi_+=[x^4:z^2xy:z^3w],\qquad
 \phi_-=[y^4:w^2yx:w^3z].
\]
In the two planes with coordinates \([W:U:V]\) the marks are
\[
 P_i^+=[1:U_i:V_i],\qquad
 P_i^-=[1:V_i^2/U_i^3:V_i^3/U_i^4].
\]
Retain the full vector spaces of conics through these five marks
when the marks specialize. There is a quartic through \(X\) if and
only if in at least one of the two planes there is a nonzero conic
through all the marks in one of the following spaces:

| Conic space | Interpretation | Divide the plus pullback by | Weight plus/minus |
|---|---|---|---|
| \(W\langle W,U,V\rangle\) | Five marks on a line | \(x^4\) | 4/12 |
| \(\langle WU,WV,U^2\rangle\) | Through \(O,P\), tangent at \(P\) to \(W=0\) | \(z^2x^2\) | 6/10 |
| \(\langle WV,UV,U^2\rangle\) | Through \(O,P\), tangent at \(O\) to \(V=0\) | \(z^3x\) | 7/9 |
| \(\langle U^2,UV,V^2\rangle\) | Two lines, possibly equal, through \(O\) | \(z^4\) | 8/8 |

Here \(O=[1:0:0]\), \(P=[0:0:1]\). Tangency is understood via
vanishing of the linear term on the specified line, including when
the line itself is a component. Reversal supplies the minus divisions.
This is a plane interpretation of the [existing quartic weight table](quartic_three_support_vanishing.md#quartic-weight-spaces),
not a new classification of the table: substitution gives the blocks
of weights 4,6,7,8. The other multicolumn blocks (weights 3,5 and
their reversals) amount to common cubic or quadric equations times
a fixed coordinate. A common cubic supplies a relation in one of the
displayed blocks by multiplication, and a common quadric supplies
the weight-8 square. The central block has a kernel precisely when
at most two distinct spectral values \(q_i\) occur. All other blocks
are single monomials nonzero at every interior mark.
To detect a new minimal quartic generator, one still passes to
\(I_4/S_1I_3\).

The first three pullback equations have a useful expression in the
quadric and cubic pencils. With \(A=xy\), \(B_0=zw\),
\(L=aA+bB_0\) the following identities hold:
\[
\begin{aligned}
 y(x^4-a z^2xy-bz^3w)&=A x^3-L z^2y,\\
 w(z^2y^2-a x^3y-bzx^2w)&=B_0 zy^2-L x^2w,\\
 y(x^3w-a zxy^2-bz^2yw)&=A x^2w-L zy^2.
\end{aligned}
\]
They are differences of products followed by division by the
indicated coordinate, not claims that the individual products are
in \(I\) or that the quartics lie in the unsaturated product ideal.
The central weight gives products of two pencil quadrics. Reverse
coordinates for the other three weights.

## A common graph forces all low-degree equations

Let \(B=\mathbf P^1_q\times\mathbf P^1_\eta\) compactify the
quotient torus. A degree-\(d\) monomial \(z^a x^b y^c w^e\) of
weight \(\ell=b+3c+4e\) has evaluation, divided by \(r^\ell\),
\(q^{-(c+2e)}\eta^{c+e}\). The identities
\[
 \ell-2(c+2e)=b+c,\qquad \ell-3(c+e)=b+e
\]
show that the ranges of the exponents within any fixed degree and
weight are at most \(\lfloor d/2\rfloor\) and \(\lfloor d/3\rfloor\).
Thus multiplication by a Laurent monomial, a unit on the torus,
puts any such block in
\[
 H^0(B,\mathcal O_B(\lfloor d/2\rfloor,\lfloor d/3\rfloor)).
\]
In degrees 4 and 5 the rectangle is the same, \((2,1)\).
The six products of two pencil quadrics from \(\langle xy,zw\rangle\)
and one middle cubic from \(\langle zy^2,x^2w\rangle\) realize this
whole system at degree seven and weight fourteen.

**Divisibility for five distinct spectra.** Assume all five
\(q_i\) are distinct and \(I_4\ne0\). Take a nonzero eigenform \(F\)
in the smallest nonempty degree \(e\le4\).
It is irreducible: planes contain no orbit quartic, quadrics through
one are its unique containing quadric and cannot cover distinct
spectra; a reducible degree-\(\le4\) form either has an irrelevant
plane factor or is a product of at most two quadrics. Consequently
\(e=3\) or \(4\). For a cubic eigenform through the marks, the
weight table gives a graph with \(\eta/q,\eta\), or \(1/(q\eta)\)
constant. If \(e=4\), there is no common cubic or quadric. In weight four
and its reversal the pure fourth-power coefficient and the last
coefficient must be nonzero, but the middle one may vanish (constant
V on the plus side). In weights six and seven and their reversals
all three must be nonzero, by the [no-common-cubic weight table](quartic_three_support_vanishing.md#no-common-eigen-cubic). They take the
form
\[
 q^j\eta^{\pm1}=a+bq,\qquad j=0,1,2
\]
after multiplying by torus units and, for reversals, inverting
\(\eta\). For instance the weight-4 row gives
\(q^2/\eta=a q+b\), the weight-6 row gives
\(\eta=a q+b\), and the weight-7 row gives \(q/\eta=aq+b\).
The torus locus is a dense open set of the graph \(\Gamma\) of a
map \(\mathbf P^1_q\to\mathbf P^1_\eta\) of degree \(h\le2\)
after cancellation. Thus \(\Gamma\) has bidegree \((h,1)\).

A section of \(\mathcal O_B(a,b)\) restricts to degree \(a+hb\)
on \(\Gamma\). In particular each weight component of a quartic or
quintic through \(X\) gives a section of degree at most \(2+h\le4\)
after the unit shift, with five distinct zeros. It vanishes
identically on the graph. Since the ambient torus is a product of
the longitudinal \(r\)-torus and the quotient torus, this gives
vanishing on a dense open of the integral carrier \(V(F)\), hence
divisibility by \(F\) globally. Therefore
\[
 I_4=FS_{4-e},\qquad I_5=FS_{5-e}=S_1 I_4 .
\]
The mechanism is the usual product-surface intersection pairing
\((a,b)\cdot(c,d)=ad+bc\), or restriction to the graph; cf.
[Gao--Li--Loper--Mattoo, Theorem 3.3](https://arxiv.org/pdf/1905.09991)
for the intersection length of a finite complete intersection on
the product. In any degree \(d\), more than
\(\lfloor d/2\rfloor+h\lfloor d/3\rfloor\) *distinct marks*
on such a graph force the same divisibility. One can count a
Cartier divisor on the graph with its multiplicities instead only
if the corresponding vanishing *on the graph* is imposed.
The nonexistence of a proper reduced \((4,5)\) pair is already known
via the [reduced quintic-generator bound](chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
and actual-cycle classification; this gives a common-graph proof
of the distinct-spectra equation-space assertion.

**Repeated spectra.** Two distinct orbit curves on one quadric have
total class \((6,2)\), up to the common ruling order, so a degree
\(d\le5\) equation through them is divisible by that quadric.
If a spectral value repeats and \(I_4\ne0\), at most two spectral
values occur: after removing a forced quadric a degree-two equation
cannot contain curves on two different quadrics.
If all five marks share one value, \(I_4=Q S_2\), \(I_5=Q S_3\).
For a 3+2 split, \(I_4=k Q_1Q_2\), \(I_5=Q_1Q_2 S_1\).
For a 4+1 split with four curves on \(Q_1\) and the singleton on
\(Q_2\), \(I_4=kQ_1Q_2\) but
\[
 I_5=Q_1 I(C_{\mathrm{single}})_3.
\]
The quotient by \(S_1 I_4\) has dimension 3, supplied by the three
cubic generators of the singleton ideal modulo its four degree-one
quadric multiples. This is the classical rational quartic ideal
(one quadric and three cubics), not a proper quartic--quintic pair:
both equations still share \(Q_1\). If at least three spectral
values occur with a repetition, \(I_4=0\), and no universal
\(I_5=S_1I_4\) assertion is made in that case (a quintic could have
a quadric factor and a common cubic for the remaining curves).
Together the distinct and repeated spectral cases give the existing
reduced \(4,5\) exclusion directly at the level of common factors: any
nonzero quartic and any quintic through the five reduced supports
share a factor.

## The residual sixth point of the two conics

Assume a smooth conic yields a quartic from the first table, and
there is no common cubic or quadric. The irreducibility of its
quartic follows as above (a repeated spectrum would force a quadric
factor, incompatible with the three nonzero terms and primitivity,
or equivalently the irreducible graph and no coordinate factor).
The carrier has all distinct spectral marks by the preceding
quadric-divisibility argument. Only the two smooth tangency
conics of weights 6 and 7, or their reversals, occur. On the common
torus the plane change is
\[
 [W:U:V]\longmapsto[U^4:WUV^2:WV^3].
\]

For tangency at \(P\), write \(U^2=aWU+bWV\), \(ab\ne0\).
The plus octic pullback is \(z^2x^2 F_6\) where
\(F_6=z^2y^2-a x^3y-bzx^2w\), and its graph is \(\eta=aq+b\).
In the opposite plane the parametrization is
\[
 [W':U':V']=[q^2(aq+b):q:1],\qquad
 W'(V')^2=a(U')^3+b(U')^2V'.
\]
This is the irreducible cuspidal cubic, as follows also by translating
\(q\) and subtracting a linear expression from the affine cubic
polynomial to reduce it to a cubic monomial. Its point at infinity
is the cusp. For any conic \(K_-\) through the five opposite
marks, restriction to this normalization is a degree-six
polynomial in \(q\). The coefficient \(c\) of \((W')^2\) is
nonzero: otherwise its degree is at most four and five distinct
roots force the conic to contain the irreducible cubic, impossible.
Its leading terms are \(c a^2 q^6+2cab q^5\). Counting roots
with multiplicity, the residual sixth value is
\[
 q_*=-2b/a-\sum_{i=1}^5 q_i.
\]
This is the classical additive law for six conic intersections
on a cuspidal cubic after translation by \(b/(3a)\)
(cf. [Polo-Blanco--Top, Example 3.2](https://www.math.rug.nl/~top/polo8721.pdf)).

For tangency at \(O\), write \(WV=aU^2+bUV\), \(ab\ne0\).
Its pullback is \(z^3x F_7\), \(F_7=x^3w-a zxy^2-bz^2yw\),
with graph \(\eta=q/(aq+b)\). Put \(E=aq+b\), \(r_0=-b/a\).
The opposite cubic is
\[
 [W':U':V']=[q^3:qE:E],\qquad
 W'V'(aU'+bV')=(U')^3.
\]
The two branches over the ordinary node \([1:0:0]\) are
\(q=r_0,\infty\): both maps are unramified there with distinct
tangent directions in the \(W'\ne0\) chart. For example at
\(q=r_0\) the local ratio \(U'/V'=r_0\) and at infinity
\(V'/U'=0\), and the vanishing linear orders follow from the
displayed formulas. The pullback of a conic to the normalized line
has degree six. The affine polynomial has leading coefficient
\(c\) at \(q^6\), again the coefficient of \((W')^2\).
If \(c=0\), degree at most five and the extra root \(r_0\)
outside the five marks force the entire polynomial to vanish,
impossible. Its value at \(r_0\) is \(c r_0^6\); hence
\[
 (1-q_*/r_0)\prod_{i=1}^5(1-q_i/r_0)=1.
\]
This is the multiplicative residual relation in the nodal
normalization coordinate with the two branches removed.

Generically for either family the opposite conic can be chosen
smooth and transverse to the irreducible cubic with all six
intersections in the common torus: a general conic is transverse
on its smooth locus and avoids the finite boundary and singular
points. All six lift to points of the original smooth conic.
Any five determine the same two conics by plane Bézout (a different
conic through five distinct points on an irreducible conic would
contain it). Thus the pair of conics does not distinguish these
six five-point choices; the chosen divisor must be retained.
The formulas remain length counts when the residual root repeats
a mark or falls outside the torus, e.g. at a zero of a graph
coordinate. In particular they do not assert a sixth additional
projective orbit in those cases.

## Exact saturated ideals on the graph and for general marks

Write \(T=zxyw\). For an irreducible graph carrier \(F\) as above
and five distinct spectral marks, the graph projection to \(q\) is
one-to-one on the torus. Hence
\[
 I=\left(F,\prod_{i=1}^5 (xy-q_i zw)\right):T^\infty .
\]
Each side restricts on the torus to the pullback of the five
reduced points, and saturation contracts the ideal of the open
torus to the homogeneous ideal, recovering both endpoints.
In the two tangency cases, write \(Q_*=xy-q_*zw\). The same argument
with the degree-six restriction of the opposite conic gives
\[
 I=\big((F,K_-(\phi_-)):Q_*\big):T^\infty .
\]
Indeed on the graph torus the colon removes one copy of the
residual divisor even when it repeats a chosen mark. If the
residual root lies outside the torus of the graph, \(Q_*\) is
a unit there (modulo \(F\)) and the colon does nothing. Both
identities are contractions, not ordinary projective CIs.
Replacing the quadric product by \(\prod_i Q_i^{n_i}\) selects
precisely the divisor \(\sum_i n_i[q_i]\) on the graph, with
transverse lengths \(n_i\). For a length-five divisor on the
graph the restriction argument above counts those prescribed
multiplicities; it need not apply to an embedded thickening that
leaves the graph.

For five *general* points on \(B\) there are unique sections
\(R\) of type \((2,1)\) and \(L\) of type \((1,2)\) up to
scalars, and their common scheme has length five exactly at the
marks. To see nonempty openness, choose five distinct points on
an integral degree-two graph \(R\) in the common torus.
Any other \((2,1)\) section restricts to degree four, so it is
a multiple of \(R\). The \((1,2)\) section space restricts
isomorphically onto \(H^0(\mathbf P^1,\mathcal O(5))\):
both have dimension six, and the kernel would consist of
multiples of \(R\), of impossible difference class \((-1,1)\).
The unique section with the five zeros meets the graph properly,
and the intersection length is \(2\cdot2+1=5\), so all five
points are simple. These maximal ranks and proper intersection
conditions persist on a nonempty open set. Substituting
\(A=(xy,zw)\), \(C'=(zy^2,x^2w)\) gives the saturated
global ideal
\[
 I=(R(A,C'),L(A,C')):T^\infty .
\]
These are a septic and an octic from the two pencils and the
torsor projection, not the [minimal unsaturated homogeneous
generation statement](sharp_arrangement_generator_degrees.md#two-and-five-general-reduced-marks). More generally, every reduced configuration
has
\[
 I=\bigcap_i\big((xy-q_i zw,zy^2-\eta_i x^2w):T^\infty\big)
\]
by the same torus projection; compare the established
[quadric--cubic polarizations and support envelopes](weighted_chow_quadric_cubic_polarizations.md).

These recovery procedures concern reduced arrangements or
specified graph divisors. They do not identify the globally
compatible generator pair of an arbitrary nonreduced supported
CI. In particular the five-mark obstruction cannot be used for
a generic-length-five singleton without controlling its local
structure.
