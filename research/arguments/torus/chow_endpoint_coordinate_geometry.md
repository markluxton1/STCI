# Homogeneous endpoint coordinates, plane sections and multiplication pencils

**Scope.** Work over an algebraically closed field of characteristic zero. The single-factor Chow open is \(S^\circ=\{[w:u:v]\in\mathbf P^2:wuv\ne0\}\), with universal evaluation
\[
 \Phi([s:t],[w:u:v])=[ws^4:ws^3t:ust^3:vt^4].
\]
Write \(\rho_d(F)=\Phi^*F\). Statements about actual sections assume a proper homogeneous CI \(Z=V(F_a,G_b)\), \(a\le b\), whose entire fundamental cycle is \(\sum_i n_i[C_i]\), with \(m=\sum_i n_i\) and \(ab=4m\). The primary coordinates are homogeneous residual Chow factors \([w_i:u_i:v_i]\) and spectral marks \([u_i:v_i]\); both simultaneous ambient symmetries are retained. Local coordinates below are used only for completed endpoint rings. The [classical Chow restriction account](chow_section_spectral_geometry.md) supplies the cycle-coordinate conventions. The complete paired Chow polynomial locates the component curves; its binary spectral projection records their carrier quadrics and multiplicities, while the actual CI retains additional embedded structure.

This file owns the homogeneous restriction map, the two residual plane models and the endpoint norm calculation used by the [crossed plane-filtration comparison](chow_endpoint_plane_filtrations.md). The later [spectral-module and conductor account](chow_endpoint_spectral_module_and_cores.md#8-research-assessment-and-stopping-point-november-30) records why this route is parked. These formulas are resources for concrete realization questions; they do not assign a new endpoint-filtration investigation.

## The homogeneous restriction map, weight systems and plane-section geometry

For the universal evaluation \(\Phi:\mathbf P^1\times S^\circ\to\mathbf P^3\), the pullback of \(\mathcal O(1)\) is \(\mathcal O(4,1)\), since the four defining sections of that bundle have no common zero on this open. Write \(F=\sum_{|\alpha|=d}c_\alpha x^\alpha\). The bundle map \(\rho_d\) is explicitly
\[
 \Phi^*F=\sum_{r=0}^{4d}s^{4d-r}t^r F_r(w,u,v),\qquad
 F_r=\sum_{\substack{|\alpha|=d\\\alpha_1+3\alpha_2+4\alpha_3=r}}
 c_\alpha w^{\alpha_0+\alpha_1}u^{\alpha_2}v^{\alpha_3}.
\]
This is the homogeneous version of the established [weight evaluation map](transverse_chow_moment_realization.md#3-degreeweight-evaluation-maps-and-coefficient-determinants). A fixed weight space is identified with its indicated monomial linear subsystem \(W_{d,r}\subset H^0(\mathbf P^2,\mathcal O(d))\): given the exponents of \(u,v\) and the weight, the other two exponents in the ambient monomial are uniquely determined. Each nonempty system has no base points on \(S^\circ\). For distinct reduced factor points \(P_i\), the containing-surface space is the direct sum of the kernels of \(W_{d,r}\to\bigoplus_i\mathcal O(d)|_{P_i}\). Forgetting a mark drops its evaluation condition. On fixed-rank strata these are equivariant kernel bundles, as in the existing marked incidence. No repeated scheme is determined by this evaluation alone.

For the already-solved reduced \((4,4)\) case the two possible weight systems (up to swapping the pair) have weights 4 and 12:
\[
 F_4=w^3(a w+b u+c v),\qquad
 G_{12}=e u^4+f wuv^2+g wv^3.
\]
The four residual marks therefore lie on one projective line and one quartic of this special subsystem. The boundary factor \(w^3\) of the first form must be retained when interpreting the full plane section. These are just the two matrices of the existing [reduced realization theorem](transverse_chow_moment_realization.md#3-degreeweight-evaluation-maps-and-coefficient-determinants) in homogeneous coordinates; properness and the stated degree exhaustion are essential. In particular even this small instance retains information beyond the spectral projection.

At a contained factor \(P_i\), the intrinsic differential is
\[
 d\rho_d(F)_{P_i}=
 \sum_r s^{4d-r}t^r\,d(F_r)_{P_i}
 \in H^0(\mathbf P^1,\mathcal O(4d))
       \otimes\Omega^1_{S^\circ,P_i}\otimes\mathcal O(d)|_{P_i}.
\]
The derivative of a section at its zero is well defined without trivialization; this is the standard principal-parts sequence applied to \(\mathcal O(d)\). Higher normal conditions use the higher principal parts of the same weight systems, evaluated into the actual embedded generic normal quotient. A constant double direction in \(T_{P_i}S^\circ\) annihilates every coefficient differential separately; a direction varying over the normalization need only annihilate the full binary combination at each longitudinal point. This is the exact distinction between an infinitesimal configuration in the incidence scheme and an arbitrary embedded double structure.

There is also a useful interpretation of the same map by fixing the longitudinal mark rather than the Chow factor. For \([s:t]\) with \(st\ne0\), \(\Phi_{[s:t]}\) extends to a linear isomorphism \(\mathbf P^2\to\Pi_{[s:t]}=V(sx_1-tx_0)\). Thus for an actual CI of the full translated cycle, the two degree-\(a,b\) homogeneous forms \(\Phi_{[s:t]}^*F,\Phi_{[s:t]}^*G\) on the Chow plane cut a plane CI of length \(ab=4m\), consisting of a fixed endpoint support \([0:0:1]\) of length \(3m\) and residual support at the marked \(P_i\) of respective lengths \(n_i\). This follows by proper Cartier intersection with each normalized quartic, whose plane section is three times the last endpoint plus one transverse point, and by purity of the CI. No constancy of the embedded endpoint scheme or of the residual thickening is asserted. This is the same residual-plane Chow construction with the actual section schemes retained. For reduced cycles the residual scheme is constant; for repeated cycles it can vary. Classical zero-dimensional liaison relates these two disjoint subschemes in a plane CI (Davis–Geramita–Orecchia; see [Cayley–Bacharach and evaluation codes on complete intersections](https://mathcs.holycross.edu/~little/CBsubmitted.pdf), Theorem 1.2). It does not by itself prescribe the variation of the two actual homogeneous sections. The useful geometric question is how the endpoint structure and residual normal incidence are coupled as the longitudinal mark varies, in the prescribed weight systems, not in arbitrary independently chosen plane curves. This is a perspective on the known restriction map, not a new vanishing argument.

## The residual section as a characteristic equation

**Scoped review (November 30, 2026):** an independent reviewer reconstructed
the residual lengths, the homogeneous multiplication determinants and the
plane-CI control below. These are applications and comparisons of the
existing section and norm constructions.

Fix the longitudinal mark \([s:t]=[1:1]\), and let \(R\) be the actual
length-\(m\) residual scheme in \(\Pi=V(x_1-x_0)\). Put
\(E=H^0(R,\mathcal O_R)\), \(E_1=H^0(R,\mathcal O_R(1))\).
Multiplication by the three homogeneous plane coordinates gives
\(\mu_w,\mu_u,\mu_v:E\to E_1\), corresponding to \(x_0,x_2,x_3\).
All three are isomorphisms on the stated interior. Define
\(U=\mu_w^{-1}\mu_u\), \(V=\mu_w^{-1}\mu_v\) and
\(T=\mu_v^{-1}\mu_u\). Then
\[
 \det(XI+YU+WV)
 =\frac{\prod_i(w_iX+u_iY+v_iW)^{n_i}}{\prod_iw_i^{n_i}},
 \qquad
 \det(AI-BT)=\frac{\mathcal H_Z(A,B)}{\prod_iv_i^{n_i}},
 \qquad \operatorname{Tr}T=M_1.
\]
Before choosing the reference multiplication map, the paired determinant
is \(\det(X\mu_w+Y\mu_u+W\mu_v)\) in
\(\det E_1\otimes(\det E)^{-1}\). This retains homogeneous coordinates;
the displayed ratios merely trivialize that determinant line. The paired
form is the characteristic polynomial in \(X\) of the universal
endomorphism \(-YU-WV\); the spectral form uses the single operator \(T\).
The norm formula follows on each Artinian local factor because multiplication
is its residue value plus a nilpotent operator, with dimension \(n_i\).
No reducedness or invariant ideal is required. In families the bundle
description applies on the locus where the residual section is finite flat.

The residual scheme is locally a plane CI. Its Frobenius residue pairing
\(\langle a,b\rangle=\lambda(ab)\) makes \(T\) self-adjoint, not
skew-adjoint. With the Jacobian \(J\) in the corresponding residue frame,
\(\operatorname{Tr}(\mu_h)=\lambda(hJ)\); locally
\(\lambda_i(J_i)=n_i\) and \((T-q_i)J_i=0\). Thus duality explains the
weights \(n_iq_i\) without cancelling them. These are the classical
[residue duality and Jacobian trace formulas, §0 and §4 (4.7)](https://arxiv.org/pdf/alg-geom/9404011),
compatible with the [generic spectral-duality comparison](self_linkage_spectral_pairing.md#2-generic-duality-preserves-the-spectral-value).

Even the whole plane CI and its exact endpoint length do not force zero
trace. In homogeneous plane coordinates \([w:u:v]\), choose distinct
nonzero \(q_1,\ldots,q_4\) with nonzero sum, and take
\[
 f=\prod_{i=1}^4(u-q_iw),\qquad g=w^3(w-v).
\]
These quartics have no common component. At \([0:0:1]\), their local
intersection has ideal \((f,w^3)\) and length \(12\): \(f\) is monic
of degree four in \(u\), so the quotient is free of rank four over
\(k[w]/(w^3)\). The other four points are the reduced
\([1:q_i:1]\). All support lies in \(v\ne0\), and multiplication by
\(u/v\) on the whole length-sixteen section has characteristic polynomial
\(t^{12}\prod_i(t-q_i)\) and trace \(\sum_iq_i\ne0\).
Thus a degree-\((4,4)\) plane CI with the precise \(3m:m\) split can
have nonzero moment. This is a plane-section control, not a homogeneous
curve CI with entire translated cycle. The same global equations across
the moving planes impose further compatibility.

For an actual curve CI that compatibility gives the
[first-jet identity](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
\(2\operatorname{Tr}T=\operatorname{Res}_{f_0,g_0}(ps-qr)\).
The [equal-degree multiplication blocks](chow_acm_parity_vanishing.md#the-equal-degree-blocks-carry-the-entire-pairing)
give its operator interpretation and the actual sign-symmetry vanishing
mechanism. Neither local CI duality nor the single-plane control resolves
the unrestricted compatibility question.

## Endpoint recovery by plane liaison

For each longitudinal mark \(\ell=[s:t]\), \(st\ne0\), write the actual plane CI as \(\Gamma_\ell=R_\ell\sqcup E_\ell\), with lengths \(m,3m\). The disjoint supports make these schemes mutually residual in \(\Gamma_\ell\). The [Davis–Geramita–Orecchia theorem](https://doi.org/10.1090/S0002-9939-1985-0776185-6), Theorem 3(b), applies to mutually residual zero-dimensional subschemes, possibly nonreduced, in a projective complete intersection over an infinite field. For a plane CI of degrees \(a\le b\), its ideal-sheaf form gives the following identity, as in [Gold–Little–Schenck, Theorem 1.2](https://mathcs.holycross.edu/~little/CBsubmitted.pdf).
\[
 \dim (I_{E_\ell})_d-\dim (I_{\Gamma_\ell})_d
 =h^1(\mathbf P^2,\mathcal I_{R_\ell}(a+b-3-d)),\qquad d\ge0.
\]
Here the ideals are saturated homogeneous ideals in the residual Chow plane. In degree \(a\), the dimension of the additional possible containing forms beyond the actual CI degree-\(a\) space is exactly
\[
 m-\operatorname{rank}\big(H^0(\mathbf P^2,\mathcal O(b-3))
               \longrightarrow H^0(R_\ell,\mathcal O_{R_\ell}(b-3))\big).
\]
Thus if the residual scheme imposes independent conditions in degree \(b-3\), the endpoint scheme alone recovers the actual first surface restriction up to scalar for \(a<b\), or the actual pencil for \(a=b\). In degree \(b\), the analogous condition is independence in degree \(a-3\). These are direct applications of classical liaison, not assumptions about generic configurations or new universal constraints. For the known reduced \((4,4)\) case the residual points are collinear, so their degree-one evaluation rank is two and the endpoint alone leaves a two-dimensional quotient of additional quartics. In particular independence cannot be taken for granted even on the solved reduced locus.

The actual \(E_\ell\) comes from one fixed local intersection at \(p_\infty\), by the varying homogeneous linear section \(sx_1-tx_0=0\) and the specified plane identification \(\Phi_\ell\). Both schemes in every cut come from the same global pair. The other tangent-trisecant plane pencil gives the analogous comparison at \(p_0\). Their evaluation spaces and complementary-degree deficiencies vary subject to the prescribed bihomogeneous weight systems. The [simultaneous liaison identity](chow_endpoint_plane_filtrations.md#7-simultaneous-blowup-one-liaison-problem-for-both-endpoints) describes the ambiguity of global equation recovery when both pencils are available. A uniform control on those actual families as the thickening varies over its weighted cycle remains open. The single-fiber theorem supplies the deficiency for each actual embedded cut.

## The two longitudinal pencils and their endpoint multiplication pencils

The [opposite-endpoint interpolation systems](marked_chow_endpoint_incidence.md#1-two-sequences-of-projective-maps-supplied-by-contraction) already identify the two residual plane models for reduced configurations. Retain homogeneous coordinates throughout their comparison. The original evaluation and its reversed counterpart are
\[
 \Phi_0([s:t],[w:u:v])=[ws^4:ws^3t:ust^3:vt^4],\qquad
 \Phi_\infty([S:T],[W:U:V])=[VT^4:UST^3:WS^3T:WS^4].
\]
On the common interior their transition is
\[
 [W:U:V]=[u^4:wuv^2:wv^3],\qquad [S:T]=[vt:us].
\]
Direct substitution gives the same projective point (the four representatives of the reversed expression are those of the original multiplied by \(u^4v^3\)). The factor map is an involution on the interior and preserves the spectral mark \([U:V]=[u:v]\). Consequently the two actual residual scheme families on the common coordinate torus are the same embedded scheme, expressed in the two product models; the fibers are not generally identified at a single common longitudinal mark. For arbitrary thickenings the full transition is applied to the normal quotient, not merely to the reduced value of the spectral mark. In the local trivializations \(r_0=t/s,\ r_\infty=T/S\), the transition is \(r_0r_\infty=u/v\). Infinitesimally at fixed \(r_\infty\), the longitudinal displacement is \(d\log r_0=d\log(u/v)\). For an equation containing a component, its derivative in the longitudinal direction is zero on the component, so the first transverse derivatives in the two slice descriptions agree under the differential of the factor map, at corresponding longitudinal marks and up to the section trivializations. At higher normal orders the longitudinal variation of those derivatives also enters. This is why simply applying the opposite factor map to each fixed residual section is not sufficient for a moving repeated structure.

A concrete extension of the known reduced endpoint rank and ordinary norm descriptions uses the actual endpoint local algebras. Let \(Z\) be a proper homogeneous CI with entire translated cycle \(\sum n_i[C_i]\), and denote the completed local rings at the two endpoints by \(\mathcal A_0,\mathcal A_\infty\). In this genuinely local calculation use the uniformizers \(r_0=x_1/x_0\) and \(r_\infty=x_2/x_3\), respectively. Each ring is finite free of rank \(m=\sum n_i\) over the corresponding complete DVR \(k[[r_\epsilon]]\): the parameter has order one on each reduced branch, is a nonzerodivisor by CM purity, and the parameter multiplicity is the sum of the generic lengths by the associativity formula. Completeness gives finiteness and torsion-freeness gives freeness. On the reduced branches at \(p_0\), the other two coordinates \(x_2/x_0,x_3/x_0\) are \((u_i/w_i)r_0^3,(v_i/w_i)r_0^4\); at \(p_\infty\), \(x_1/x_3,x_0/x_3\) are \((w_i v_i^2/u_i^3)r_\infty^3,(w_i v_i^3/u_i^4)r_\infty^4\).

Write \(M_f\) for multiplication by \(f\) in the indicated rank-\(m\) ring. The endpoint schemes of the opposite and original plane pencils have local coordinate algebras
\[
 \mathcal A_0/(Sx_2/x_0-Tx_3/x_0),\qquad
 \mathcal A_\infty/(sx_1/x_3-tx_0/x_3).
\]
In particular their underlying modules are the cokernels of the *linear matrix pencils*
\[
 D_0(S,T)=S M_{x_2/x_0}-T M_{x_3/x_0},\quad
 D_\infty(s,t)=s M_{x_1/x_3}-t M_{x_0/x_3}.
\]
Here \(D_0,D_\infty\) are matrix pencils, not the ternary Chow coefficient blocks. The ordinary finite-algebra norm is determined by the generic cycle with multiplicities, because over the fraction field the local Artinian factors have residue fields \(k((r_\epsilon))\) (the reduced branch parameters have degree one) and multiplication is its scalar value plus nilpotent. Thus, with \(\mathcal H_Z(A,B)=\prod_i(v_iA-u_iB)^{n_i}\), we have the exact identities
\[
 \left(\prod_i w_i^{n_i}\right)\det D_0(S,T)
 =(-1)^m r_0^{3m}\mathcal H_Z(Tr_0,S),
\]
\[
 \left(\prod_i u_i^{4n_i}\right)\det D_\infty(s,t)
 =(-1)^m r_\infty^{3m}
       \left(\prod_i(w_i v_i^2)^{n_i}\right)\mathcal H_Z(tr_\infty,s).
\]
All mark and pencil coordinates remain homogeneous. Only the completed local parameters and trivializations of the original ambient line bundle are local. The identities are applications of the classical norm/trace of multiplication and multiplicity associativity, already used in [spectral boundary modulus](spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm) and [finite projection](fixed_surface_and_endpoint_algebras.md#4-the-plane-pencil-converts-every-admissible-pair-into-one-finite-cover). For any fixed pencil mark in the moving-plane interior the determinant has order \(3m\); its remaining factor is a unit in the DVR. Thus the length is independent of the mark, even though the quotient scheme need not be.

The determinant loses precisely the kind of information needed for the complementary-degree comparison. For a fixed interior pencil mark the Smith factors of its multiplication matrix over the DVR have valuations \(e_1,\ldots,e_m\ge0\), with sum \(3m\); the endpoint algebra as a DVR module is \(\bigoplus_j k[[r_\epsilon]]/(r_\epsilon^{e_j})\). This describes the lengths of its truncations by \(r_\epsilon^\ell\) as \(\sum_j\min(e_j,\ell)\). The determinant of the specified matrix pencil retains the spectral form, but the determinant ideal at a single fixed mark does not even retain its unit factor. Nor do the Smith factors determine the embedded endpoint algebra or its plane Hilbert function. To use the classical liaison comparison one needs the embedded evaluation spaces, not just module lengths. This isolates a concrete distinction between the information supplied by the cycle and the information needed from the actual local rings. The two endpoint matrix pencils are tied by the same global pair and the above transition on the common residual open; no assertion that their arbitrary local bases, Smith factors, or endpoint schemes are canonically identified is made.

The [crossed endpoint filtrations](chow_endpoint_plane_filtrations.md) retain the embedded algebra and the images of the three plane coordinates in the complementary-degree comparison, rather than only the determinants or normal form over the DVR. The homogeneous transition here is the earlier reduced opposite-endpoint map written on the actual common interior; the norm formulas are reformulations of standard finite-algebra facts. Independent correctness review on November 30 reconstructed the homogeneous weight map, the proper plane-section lengths and liaison deficiency, the involutive opposite-endpoint transition, and both norm identities with their displayed coefficient factors. The review distinguishes the cycle-determined determinant from the actual embedded endpoint algebra; it establishes no universal complementary-degree rank or moment relation. The subsequent [spectral-module and conductor comparison](chow_endpoint_spectral_module_and_cores.md#8-research-assessment-and-stopping-point-november-30) explains the stopping judgment: these reconstruction tools are retained resources, and further endpoint calculations require a new mechanism relating the actual equations to separate residue vanishing.
