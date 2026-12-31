# 1. The problem and fixed curve

Let \(k\) be algebraically closed of characteristic zero and let
\[
C_0=\{[s^4:s^3t:st^3:t^4]\}\subset\mathbf P^3_k.
\]
We seek homogeneous forms \(F,G\) such that \(V_+(F,G)_{\mathrm{red}}=C_0\). We may study integral factors separately, but must preserve the factor-reduction hypotheses when doing so.

The curve has degree four, genus zero, and unique smooth containing quadric \(Q=V(x_0x_3-x_1x_2)\). Its normal bundle is \(\mathcal O_{\mathbf P^1}(7)^{\oplus2}\). See the [normal bundle calculation](quartic_projection_and_special_geometry.md#5-normal-bundles-and-the-normal-jump).

For a proper intersection of degrees \(d,e\) supported set-theoretically on \(C_0\), Bézout gives generic intersection length \(de/4\). More generally, when other curves occur, the cycle is \([V(F,G)]=m[C_0]+R\) and \(de=4m+\deg R\); thus \(m\) need not equal \(de/4\). If \(r,s\) are generic normal orders, their initial forms govern the first blowup but **do not in general determine** the full intersection multiplicity. See [Chapter 2](../../frameworks/residual-construction/two_surfaces.md) and [residual intersections](../../frameworks/residual-construction/residual_geometry.md).

The sole-support cycle equality also imposes the elementary degree filter \(4/\gcd(4,d)\mid e\). It applies to unequal degrees and does not follow for a proper pair with residual degree. This arithmetic condition is weaker than the characteristic-zero carrier exclusions.

**Quartic carriers.** Integral quartic carriers have no mate in characteristic zero, [STCI-R-0001](../../results/quartic_carrier_exclusion.md). Together with the lower-degree and factor arguments, this forces both defining degrees to be at least five. The [December degree bounds](../../literature/README.md#djaljapayan-december-2026-quartic-and-claimed-quintic-exclusions) distinguish the theorem for all smooth rational quartics from the further computer-assisted claim that both degrees are at least six, whose full proof has not been independently verified here. Unrestricted existence remains open.


## From the embedding to an actual pair

The [projection center](quartic_projection_and_special_geometry.md#2-why-the-projection-embeds-the-curve-and-selects-two-points)
omits \(s^2t^2\). This missing linear section spans the
[Rao module](../equations/global_equation_jets.md#a-terminal-hyperplane-jet-defect-in-every-degree),
concentrated in degree one. The homogeneous ideal requires the quadric
and three cubics. On \(Q\) the cubics modulo the quadric give the complete
\((2,0)\) system after removing \(C_0\). Two basepoint-free generators of
that line bundle already give [three equations up to radical](../equations/global_equations_and_constructions.md#p-003-an-explicit-three-equation-presentation)
together with the quadric. The Rao defect concerns the reduced curve.
[Positive-characteristic presentations](#12b-characteristic-changes-the-construction-problem)
show why it cannot on its own obstruct sole support.

The [degree-one ruling projection](special_plane_and_line_sections.md#2-the-quadric-explains-the-special-lines)
retracts \(Q\) onto \(C_0\). An ambient first-neighborhood retraction would
split the tangent sequence. The Euler surjection
\(\mathcal O_{\mathbf P^1}(4)^4\twoheadrightarrow T_{\mathbf P^3}|_{C_0}\)
precludes even a nonzero map from that tangent bundle to
\(T_{C_0}=\mathcal O_{\mathbf P^1}(2)\). This is the elementary instance
of [Van de Ven's splitting obstruction over the complex numbers](../../investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-formal-neighborhood-program-review.md#22-first-order-ambient-retraction-is-not-an-open-problem).
Indeed in the [two endpoint charts](../../investigations/proof-audit/dec31-source-reconciliation/earlier/Symmetry-of-Geometry-Roadmap.md#follow-the-same-intersection-through-its-representations)
with \(a=x_1/x_0,\ v=x_3/x_0-a x_2/x_0\), the other ruling coordinate
is \(x_2/x_3=a^{-1}-a^{-5}v\bmod I_{C_0}^2\). This mixing disappears on
\(Q\). The splitting of the tangent sequence is a separate question from
the extension of the normal bundle.

For two actual coprime forms through \(C_0\), the CI is pure. Hence
\(m=de/4\) is also **sufficient** for sole support. More strongly, in
any characteristic a closed subscheme of this CI of the same degree
equals the CI by [R-0056](../../results/pure_curve_degree_exhaustion.md).
The finite kernel of the quotient of structure sheaves must vanish.
An abstract multiple or a projected cycle provides no such inclusion.
For two supplied forms the [generic normal test](../residuals/finite_normal_jets.md#2-integral-curve-certificate)
uses the \((m+1)\)-st power before properness is known. For a sole pair
each irreducible factor meets the opposite form in a nonempty curve
supported on all of \(C_0\). Thus [factor reduction](../../frameworks/carrier-normalization/degree_exclusions.md#52-factors-and-the-degree-bound)
preserves existence while potentially changing the scheme. The
[ordered coregularity test](../../frameworks/local-cohomology/index.md#simultaneous-coregularity-versus-geometric-defects)
retains the actual pair.

## 1.1 Intrinsic contact geometry and marked duality

The curve's special parametrization supplies more than its degree, quadric and normal bundle. The two endpoints are distinguished by fourth-order contact. In characteristic zero a line with contact length at least three belongs to the trisecant ruling and cuts either three distinct points or a triple endpoint. In characteristic three the cubing map is inseparable and every such fiber is triple. Neither case allows a four-secant. The osculating-plane correspondence and its paired secants organize how the curve meets the ruled cubic and its dual. These geometric structures provide possible loci where global equations acquire exceptional jets, but do not by themselves constrain the full defining ideal of a pair.

The [flag-incidence theorem R-0026](../../results/quartic_flag_conormal_geometry.md) identifies a smooth complete flag threefold for the marked pairing. Addition of effective degree-two divisors is finite flat of degree six, including a single length-six fiber at a quadruple root. Its swap fixed locus is a smooth conic in characteristic zero and a doubled line in characteristic two; the ambient flag remains smooth. The conormal normalization is C times C, while the degree-three unordered partition quotient is a *different* construction. The diagonal and involution graph meet at the two endpoints; third- and fourth-contact schemes carry additional endpoint multiplicities.

The [dual singular-scheme theorem R-0027](../../results/quartic_dual_singular_scheme.md) refines the familiar osculating and bitangent strata. For the specified dual discriminant, its saturated Jacobian scheme has degree sixteen, four minimal associated primes, and two embedded endpoint primes of length one each. The distinction between the unmixed singular cycle and the endpoint corrections matters: reduced singular support alone loses scheme-theoretic information.

The [ruled projection theorem R-0028](../../results/quartic_ruled_projection_geometry.md) compares a cone's finite normalization with its F4 resolution and a projected cubic's F1 normalization with its doubled conductor line. These are distinct geometric operations, and the prescribed scroll/cone intersection has two embedded endpoint corrections. The [arithmetic ruled model R-0029](../../results/quartic_arithmetic_ruled_models.md) further shows that finite-flat four-section specialization and normalization of the special fiber need not commute.

All these results concern specified marked constructions. They form a coherent geometric toolkit, not an unrestricted classification of quartic carriers or an STCI obstruction. In particular, one cannot infer that a candidate defining pair has a singular point on C merely because the dual or projected model has marked singular strata.


## 1.2 Three different incidence spaces and their markings

The following distinctions prevent recurring false identifications in the historical geometry discussions. Work in characteristic zero unless stated otherwise.

**The containing quadric.** The smooth quadric \(Q=V(x_0x_3-x_1x_2)\) is abstractly \(\mathbf P^1\times\mathbf P^1\), and \(C\) has bidegree \((1,3)\) (up to swapping rulings). For the ruling in which \(C\) is a section, \(C^2=6\).

**The conormal incidence surface.** Let \(\mathcal N=\{(p,H):p\in C,\ T_pC\subset H\}\). This is a \(\mathbf P^1\)-bundle over \(C\), abstractly \(\mathbf P^1\times\mathbf P^1\) in characteristic zero because the normal bundle is balanced. It parametrizes tangent planes *with a marked contact point*, not points of \(Q\). The section \(p\mapsto(p,T_pQ)\) has self-intersection \(2\), not \(6\). Consequently there is no isomorphism over \(C\) taking this distinguished section to the section \(C\subset Q\). Abstract isomorphism of the underlying products is not an identification of marked ruled surfaces.

**The secant-plane flag space.** A length-two divisor \(D\in\operatorname{Sym}^2 C\simeq\mathbf P^2\), together with a plane containing its secant (or tangent) line, gives a three-dimensional incidence space. The residual degree-two divisor in the plane section yields a second symmetric-square coordinate. The residual-swap involution and its fixed conic belong to this threefold, not to the two-dimensional conormal incidence surface. The precise flag and finite-flat assertions are in [R-0026](../../results/quartic_flag_conormal_geometry.md).

These distinctions also explain why polarity on \(Q\) does not provide a canonical marked identification \(\mathcal N\simeq Q\): the polar line of a tangent line is not generally a ruling of \(Q\). See the preserved calculations in [quartic projection and special geometry](quartic_projection_and_special_geometry.md) and [quartic duality and flags](quartic_dual_flags_and_bitangents.md). The comparison is geometric background, **not** a theorem about arbitrary defining surface pairs.

## 1.2A Marked contact cycles and what they count

The osculating-plane family has contact divisor \(3\Delta+\Gamma_\iota\) on \(C\times C\), where \(\iota(u)=-u\). The bitangent family has contact divisor \(2\Gamma_{c_+}+2\Gamma_{c_-}\), with the two ratio correspondences given in characteristic zero by \(c_\pm=-2\pm\sqrt3\). These are universal **marked plane-section cycles**, not zero schemes of arbitrary defining equations. At the two fixed points of \(\iota\), the osculating plane has fourth-order rather than separated triple-plus-simple contact.

The distinction matters for global intersection arguments: multiplying the universal plane contact divisor by the degree of a chosen plane family is legitimate only after that family and its pullback multiplicities have been specified. It does not turn the two marked endpoints into compulsory singularities of both carriers. The flag and dual records [R-0026](../../results/quartic_flag_conormal_geometry.md) and [R-0027](../../results/quartic_dual_singular_scheme.md) retain the nonreduced contact and embedded endpoint structure; [Chapter 4](../../frameworks/carrier-normalization/carrier_descent.md) explains the additional conductor conditions required to descend a divisor from a carrier normalization.

## 1.2B Characteristic changes the construction problem

For the fixed embedding, every positive characteristic admits a **quartic carrier**. Choose \(N=p^e=3a+4b\), \(a,b\ge0\), and take
\[
F=x_1^4-x_0^3x_3,\qquad
G=x_2^N-x_0^b x_1^a x_3^{2a+3b}.
\]
The affine equation is \((x_2-x_1^3)^N=0\), and the boundary gives only the missing endpoint. Such a power exists for every prime. The [complete construction and exact fixed-carrier degree classification](../arithmetic/positive_characteristic_constructions.md#every-positive-characteristic-quartic-carrier) prove least mate degrees \(4,3,25,p\) for \(p=2,3,5,p\ge7\), respectively. These minima range over all homogeneous mates on that particular carrier. They are not unrestricted minima: in characteristic five a cubic carrier has a degree-20 mate.

A different theorem constructs a cubic cone and a degree-\(4p\) mate for **every smooth nondegenerate rational quartic**, using internal cuspidal projection and radicial normalization. Its full proof and the distinct standard/nonclassical characteristic-three cusp minima are in [cuspidal projection and descent](../arithmetic/rational_quartics_in_positive_characteristic.md). The smaller fixed-model pairs in characteristics two and three do not follow for arbitrary quartics from that theorem.

For the prescribed \(\mu_4\) quartic pair, characteristic zero has four reduced quartic components, each with multiplicity one; characteristic two has sole support \(C_0\) with transverse length four. The normal bundle changes from \(\mathcal O(7)^2\) when \(2\ne0\) to \(\mathcal O(6)\oplus\mathcal O(8)\) in characteristic two. Full normal initial ideals and actual global symbol spaces retain information beyond this splitting; [the exact degeneration proof](../arithmetic/positive_characteristic_constructions.md#the-prescribed-mu4-intersection-and-actual-quartic-symbols) makes these differences explicit.

The [full two-binomial support calculation](../arithmetic/positive_characteristic_constructions.md#exact-two-binomial-reduced-support-and-endpoint-contacts) classifies every exponent-compatible pair in its ansatz. If \(N=p^rm\), \(p\nmid m\), its reduced support has exactly \(m\) quartic components, each of generic multiplicity \(p^r\). Distinct components have projective endpoint contact length three at \(p_0\); at infinity the length is three when their phase cubes differ and four when those cubes coincide. For \(\mu_4\) it is three at both endpoints. The divisor \(3p_0+p_\infty\) describes their graph sections on \(\mathbf F_4\), whose finite map changes infinity contact downstairs. This distinction prevents confusing a smooth ruled model with its projective image.

The quartic-carrier exclusion is therefore specifically characteristic zero. Positive-characteristic constructions supply a concrete existence mechanism; no reduction of an arbitrary characteristic-zero pair to one Frobenius model has been proved.

## 1.3 Dual invariants and the scheme-theoretic intersection

Write dual coordinates \([A:B:C:D]\) for the plane whose restriction to the parametrized curve is \(As^4+Bs^3t+Cst^3+Dt^4\). Put
\[
M=AD-BC,\qquad L=BC-4AD,\qquad K=AC^2+B^2D.
\]
The dual quadric is \(Q^\vee=V(M)\), while the dual of the ruled cubic \(R=V(x_0x_2^2-x_1^2x_3)\) is \(R^\vee=V(K)\). For the binary-quartic discriminant \(\Delta\) of this restricted four-term system, the exact identity is
\[
\Delta=-4L^3-27K^2.
\]
Thus the **scheme-theoretic** intersection is
\[
C^\vee\cap R^\vee=V(K,L^3),
\]
not merely the support \(V(K,L)\) and not the ambient ideal cube \((K,L)^3\). The reduced support \(V(K,L)\) consists of the osculating quartic and the two endpoint pencil lines; the triple Cartier structure retains endpoint contact information. This identity alone does not determine the full singular scheme of the dual discriminant: see [R-0027](../../results/quartic_dual_singular_scheme.md).



## A different curve: the rational normal quartic in P4

The [standalone background example](rational_normal_quartic_background.md)
records H09's three-equation radical description for a different curve in
P4. It is not a construction for this fixed P3 quartic.
