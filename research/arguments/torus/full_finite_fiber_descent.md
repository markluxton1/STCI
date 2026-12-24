# Common finite maps and full embedded fibers

## Scope and the two opposite equation systems

Work over an algebraically closed field of characteristic zero with a
proper homogeneous CI whose entire cycle consists of translated quartics
\(C_{u,v}=[s^4:s^3t:u st^3:v t^4]\), \(uv\ne0\). The
mark torus is \(T=\mathbf G_m^2\). Retain the longitudinal parameter
on the coordinate torus \([1:t:Ut^3:Vt^4]\) and write
\(q=U/V\), \(U'=V^2/U^3,V'=V^3/U^4\).
In particular \(q^2=1/(UU')\), not \(U/U'\); the latter is
\((U^2/V)^2\). The generic slice over \(K=k(t)\) has length \(m=ab/4\).
A finite map is specified by the actual equation geometry, not chosen
after selecting arbitrary roots.

If the ideal is invariant under the intrinsic torus, choose eigenform
generators by [eigenvector lifting](../../results/torus_eigenvector_generator_lifting.md).
This includes any reduced translated CI: pure and generically reduced
implies reduced. The missed line \(z=w=0\) requires the two monomial
restrictions \(x^a,y^b\), after orientation and scaling. The
[weight degree classification](invariant_translated_cycle_degree_types.md)
gives
\[
 P=F/x^a=1+\sum_{0<3j+4k\le a}c_{jk}U^j V^k,quad
 Q=G/y^b=1+\sum_{0<3j+4k\le b}d_{jk}(U')^j(V')^k
\]
with nonnegative \(j,k\). The [monic spectral norm](intrinsic_eigen_cut_precision.md)
already retains these same polynomials. Here we vary their constants
simultaneously to construct a finite map.

On the slice \(z=w=1\), write \(\xi=x,\upsilon=y\), with
\(U=\upsilon/\xi^3,V=1/\xi^4,U'=\xi/\upsilon^3,V'=1/\upsilon^4\).
Then \(q=\xi\upsilon\). Over \((1-s)(1-r)\ne0\), the pair defining
\((P,Q)=(s,r)\) has relatively prime monic leading monomials
\(\xi^a,\upsilon^b\) in total degree. The monic division criterion
(or the coprime-leading-term Gröbner basis criterion, valid over the
localized base) gives a free rectangle basis
\(\xi^i\upsilon^j\), \(0\le i<a,0\le j<b\).
All reductions lower total degree; their costs are \(2j+4k\)
for the first equation and the reversed analogue for the other.
Delete the closed image of the axes under the finite family: it
misses the origin by the whole-support hypothesis. The remaining
slice is a fourfold étale cover of the graph of \((P,Q)\) under
\((\xi,\upsilon)\mapsto(\zeta\xi,\zeta^{-1}\upsilon)\), \(\zeta^4=1\).
The monic rectangle basis has characters \(i-j\bmod4\); the
weight-zero summand is free over the base, and on the axes-free chart
the étale torsor has degree four, giving rank \(m\) by descent. On the original coordinate torus the invariant CI is
\(\mathbf G_m\times(P,Q)^{-1}(0)\); purity gives its projective closure.
This is not a global finite map from projective space.

Every such fiber has trace zero of \(q\). In the rectangle
multiplication by \(\xi\upsilon\) raises degree by two. A return to
the original degree therefore requires one cost-two reduction, producing
net exponent shift \((-2,2)\) or \((2,-2)\), never a diagonal entry.
The trace is zero, including nilpotent fibers. Axis points contribute
zero and each torus mark has four lifts.

For a noninvariant pair select the weight components containing the
pure powers of \(x,y\) (both might be in the same generator).
They have degrees \(d_x,d_y\), and furnish the same \(P,Q\).
Write \(Z\) for the actual generic slice, \(Z_c\) for the scheme
defined by all longitudinal coefficients of both equations and
\(E=V_T(P,Q)\) on the mark torus. Then
\[
 (Z_c)_K\subset Z,\qquad Z_c\subset E,\qquad
 \operatorname{Supp}Z_c=\{(u_i,v_i)\},\qquad
 \ell Z_c\le\min(m,\ell E),\quad\ell E\le d_xd_y/4.
\]
The coefficient independence over \(k\) makes \(Z_c\) the largest
constant subscheme of \(Z\). The rectangle bound allows some length
on axes. The same trace proof balances \(E\), but \(E\) need not
lie in \(Z\); it does so precisely if \(E=Z_c\) after base change,
equivalently equality of lengths. If the number of distinct marks is
\(\lfloor d_xd_y/4\rfloor\), the length bound forces equality and
reducedness. For a singleton the selected two equations must have
another mark in their torus fiber; some remaining weight excludes it.
This refines the coefficient ideal already in
[endpoint interpolation](orbit_endpoint_interpolation.md), rather than
assuming both selected components define the actual mixed ideal.

A sufficient mixed criterion is an irreducible eigenfactor of a
generator: it cannot be a coordinate-plane factor, since a proper
mate would cut a curve in that plane while the translated support
meets the coordinate planes only at endpoints. On the general orbit
in its hypersurface the mate has no
zero on \(\mathbf G_m\), thus a single Laurent weight survives modulo
that factor. The surviving eigenform and the factor give the actual
invariant sub-CI; use [one-equation reduction](equivariant_degree_bounds.md).
More generally order the degrees \(a\le b\) and let \(Y\) be the pure
closure of \(Z_c\) by contraction, hence locally CM, and
\(R=X:Y\). If the residual is empty, \(X=Y\)
is already invariant. Otherwise linkage ([Franco--Kleiman--Lascu, Prop. 2.3](https://arxiv.org/abs/math/0003075)) gives
\(\mathcal I_Y/\mathcal I_X=\omega_R(4-a-b)\).
Vanishing \(H^1(\mathcal O_R(b-4))=0\) forces equality of the
degree-\(a\) spaces, hence an eigenform generator there (both if
\(a=b\)); vanishing also at \(a-4\) gives invariance of the entire
ideal. This is the [residual speciality test](../../results/chow_moment_residual_speciality.md)
with the largest constant primary union instead of reduced support.
The [paired conormal bound](paired_conormal_endpoint_separation.md)
uses just purity, translated support and generic nilpotence indices
\(d_i\); the same proof gives vanishing if \(4b\ge7\sum_i d_i+8\),
where \(\sum_i d_i\le m-\ell Z_c\). It does not require a smooth carrier.

## Intrinsic criterion for an entire inverse image

Let \(B\) be finite locally free of rank \(d\) over a mark chart
base \(R\) (over \(K\)), \(N=B/I\) the actual finite algebra in the
chart. The largest base subscheme \(D\) whose whole inverse image
lies in \(\operatorname{Spec}N\) is defined by
\[
 J=\operatorname{Fitt}_{d-1}^R(N),\qquad D=V(J).
\]
Locally choose a free basis of \(B\); the indicated Fitting ideal
is precisely the entries of the presentation of \(I\) in that basis
([Stacks 0C3C](https://stacks.math.columbia.edu/tag/0C3C); the full-rank
flattening condition is [Lemma 15.8.8](https://stacks.math.columbia.edu/tag/07ZD)).
Vanishing of these entries is exactly the condition \(I\subset J'B\)
over a base quotient by \(J'\). Thus the full inverse image has
length \(d\dim_K R/J\), intrinsically, and its closure from the
generic slice is pure. Unlike [arbitrary subcycle linkage](spectral_subcycle_linkage.md),
this extracts a subcurve for the specified map; no CI presentation
of the extracted subcurve follows.

If the map is finite flat Gorenstein, locally over the base choose
a generator \(\lambda\) of the relative dualizing module
\(\operatorname{Hom}_R(B,R)\) over \(B\); the product pairing is perfect
([Stacks 0C14](https://stacks.math.columbia.edu/tag/0C14)).
Over local \(R\), \(B\) semilocal makes the invertible dual module free.
Every coordinate functional is \(\lambda(b\,\cdot)\); as \(I\) is an
ideal, \(J=\lambda(I)\), and
\[
 N/\operatorname{im}(\ker\lambda)\simeq R/J
\]
as modules: \(\lambda\) is onto by perfection and the unimodular
unit section of a positive-rank finite locally free algebra. These
formulas are local on the base if the relative dual is not trivialized
globally. The full-fiber test is independent of the dualizing
generator. In the power-basis case \(B=R[q]/(p)\) with \(p\) monic
degree \(d\), the coefficient of \(q^{d-1}\) is perfect by the
antitriangular pairing matrix. Put \(L=\operatorname{im}(R\to N)\),
\(E_j=\sum_{i=0}^j q^i L\). Then
\[
 \ell(\pi^{-1}D)=d\dim_K(N/E_{d-2}).
\]
A nonempty full fiber is equivalent to the last power not lying
in \(E_{d-2}\); \(\dim_K N>(d-1)\dim_KL\) suffices.
If \(N\) is an actual finite CI with perfect residue \(\Lambda\),
put \(W=E_{d-2}^\perp\). The dual of \(N/JN\) is
\(\operatorname{Ann}_N(JN)=\bigoplus_{i=0}^{d-1}q^iW\) by the same
power-basis duality. It gives the linkage ideal, not a global
two-generator assertion.

In the rectangular map above, put \(c=\min(a,b)\) and
\(u=\xi^{a-c}\upsilon^{b-c}\), a unit after removing axes.
Divide its character-\((a-b)\) rectangle basis by \(u\), i.e. take
\(u^{-1}\xi^i\upsilon^j\) for \(0\le i<a,0\le j<b\),
\(i-j\equiv a-b\bmod4\). This is a free mark basis containing \(1,q,\ldots,q^{c-1}\)
and Laurent monomials in the quartic coordinates.
The corner corresponds to \(q^{c-1}\), not necessarily \(q^{m-1}\).
It is independent of all the other basis members on any slice containing
the complete special fiber, by restriction to that fiber.
The rectangle top coefficient \(\Lambda\) pairs complementary
monomials perfectly: order by total degree against complementary
monomials, giving triangular matrix with identity diagonal blocks.
The top coefficient is supported on character \(a-b\); multiplication
by \(u\) gives the mark
residue \(\lambda(f)=\Lambda(uf)\). The remaining basis members span
its kernel. On a single fiber every proper subscheme makes the
remaining monomials span: for nonzero ideal element \(f\) over the
field, perfection supplies \(g\) with \(\lambda(fg)=1\).
Thus the corner detects the full inverse image. On a reduced fiber
a general linear projection of the first quartic plane separates
marks, giving a power basis by Vandermonde, also on a neighborhood
by openness of the basis determinant. But \(q\) need not be such a
projection.

## Two finite-map controls

The outer cubic map \((U,V)\mapsto(U,U')\) has deck involution
\(\sigma(U,V)=(U,-V)\) at fixed \(t\), unlike intrinsic orbit
translation. Its degree-two full inverse image in \(Z\) is
\(Z\cap\sigma Z\) by finite étale descent, of length
\(2(\dim N-\dim L)\). For [R-0147](../../results/quartic_quintic_ideal_fiber.md)
use the representative \(H=z^2y-x^3,J_0=y^3-xw^2\),
\(F=zH-wJ_0+x^2y^2-z^2w^2\),
\(G=(x^2+yw)H+(y^2+zx)J_0\).
The selected pure-power weight components of \(G\) are \(x^2H\)
and \(y^2J_0\), giving precisely the outer cubics. Set
\(A=U-1,B_0=U^3-V^2,h=t^5\).
On the torus the equations divided by their lowest powers are
\[
 F/t^3=A+h(U^2-V^2)-h^2VB_0,\quad
 G/t^5=(1+hUV)A+h(1+hU^2)B_0.
\]
They lie in \((A,B_0)\), and their odd parts are unit multiples of
\(B_0,A\). Hence \(I_X+\sigma^*I_X=(A,B_0)\) on the torus,
a reduced pair: \(\dim L=4\), though the reduced image is one point.
The cycle permits two balanced pairs; the full embedded inverse image
has only one. The largest constant scheme for these equations is
also the reduced pair.

The opposite quartic pencils \(S=1/V+\lambda q,T=Vq^4+\mu q\)
give \(q^4-(S-\lambda q)(T-\mu q)=0\), monic with trace zero.
On \(ST\ne0\) all roots give torus points (if \(S-\lambda q=0\)
then \(q=0\), contradicting \(ST\ne0\)); the same for the other factor.
For zero parameters in characteristic two a nonzero fiber is a
single point of length four.

A reduced characteristic-zero CI may have arbitrarily large minimal
balanced group. For prime \(p\ge7\), write \(p=3i+4j\), \(i,j\ge0\),
choose \(r\ge2\) and distinct \(v_l\) with
\(v_l^{-(i+j)}=2^{lp}\), \(0\le l<r\). Take
\[
 F=\prod_l(x^4-v_l^{-1}z^3w),\qquad
 G=y^p-(xw^2)^i(zw^3)^j.
\]
The reciprocal in \(F\) corrects the source convention: the marks have
\(V=v_l\) and \(q^p=v_l^{-(i+j)}\). The boundary gives only endpoints
and the \(rp\) distinct marks exhaust Bézout, giving a reduced CI.
Both forms are singular at both endpoints, since \(r\ge2,i+j\ge2\).
Its roots \(2^l\zeta^k\) have zero-sum selections only in complete
groups of \(p\): write the sum as \(\sum c_k\zeta^k=0\), with binary
digits of \(c_k\) recording chosen \(l\). Cyclotomic irreducibility
forces the \(c_k\) equal, hence the same selection for every \(k\).
It descends through \((V,q^p)\), but no degree \(2\le d<p\) trace-zero
map in the \(q\) coordinate can give a full fiber in this reduced source.

For a sharp middle-cubic degree criterion and a failure of selected pure-power rows even at nonzero total moment, see [middle-cubic full fibers](middle_cubic_bound_and_full_fibers.md). The [grouped residue and additive-compound test](grouped_residue_balanced_factors.md) tests balanced subcycles without assuming they are complete inverse images.

## Provenance and limit

Version-0 `STCI-common-finite-maps.tex` and pages 5--7 of
`STCI-last-power.tex`. The latter's independent noncyclic projection
control is in [last-power obstruction](last_power_projection_control.md).
Classical Fitting ideals and finite Gorenstein duality furnish the
intrinsic criterion; the actual equations yield the finite rectangle
and its residue, not a new general duality theorem. No assertion that
some specified trace-zero map necessarily has a full inverse image in
every mixed CI, especially for nonzero total period.
