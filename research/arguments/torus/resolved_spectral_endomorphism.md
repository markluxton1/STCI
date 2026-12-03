# Recovering the spectral polynomial from normal terms

The block action fixes the spectral marks on every moving fiber, but its ordinary special Chow cycle forgets them. The missing information is the normal direction of approach to the limiting lines. Keeping that direction recovers the weighted spectral form. A separate local example shows that an embedded special ideal can retain spectral coefficients even when its cycle forgets them.

## 1. Primary coordinates and the actual endomorphism

In characteristic zero use \([z:x:y:w]\), \(C_{u,v}=[s^4:s^3t:ust^3:vt^4]\), \(uv\ne0\). For an entire translated cycle \(\sigma=\sum n_i[C_{u_i,v_i}]\) of a proper homogeneous CI \(Y=V(F_a,G_b)\), put \(m=\sum n_i=ab/4\). The primary paired marks are \([1:u_i:v_i]\), spectral marks \([u_i:v_i]\), and homogeneous binary form
\[
\mathcal H(A,B)=\prod_i(v_i A-u_i B)^{n_i}.
\]
For calculations on the finite spectral chart use \(q_i=u_i/v_i\), \(H=\mathcal H/\prod v_i^{n_i}\), \(M_1=\sum n_iq_i\). The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) has nonzero moment on an actual entire translated cycle.

The projection from \(L=V(z,w)\), disjoint from \(Y\), gives a finite flat rank-\(4m\) algebra over the longitudinal \(\mathbf P^1\). On \(zw\ne0\) multiplication by \(T=xy/(zw)\) has characteristic form \(H^4\), trace \(4M_1\); the ranks reflect projection degrees, not extra component multiplicities. Equivalently the graded finite free CI algebra over \(k[z,w]\) has \(\operatorname{Tr}(xy)=4M_1zw\). The graph of the pencil is the blowup of \((xy,zw)\); adjoining \(T\) gives a finite modification of \(Y\) by the established monic spectral membership and purity. The rational pencil is constant on each reduced component; use the weighted spectral zero-cycle rather than a dimension-preserving pushforward of a curve contracted to a point. In general \(T\) is not a global regular function on the original projective CI. A global constant would put the entire scheme on a smooth quadric (incompatible with its CI divisor classes). The finite modification alone does not select the distinguished zero of the affine spectral coordinate.

See [quadric pencil geometry](quadric_pencil_spectral_intrinsic_geometry.md), [spectral membership and realization](chow_realization_moment_separation.md), [complementary projections](../../investigations/trace-residue-projection-geometry/projection_resultants.md), and [spectral modules](chow_endpoint_spectral_module_and_cores.md).

## 2. The limiting lines and their normal directions

The connected diagonal torus fixing every pencil member is \(\operatorname{diag}(1,\lambda,\mu,\lambda\mu)\). On the paired chart it acts by \((u,v)\mapsto(\mu/\lambda^3)(u,v)\); its intrinsic subtorus \(\mu=\lambda^3\) fixes every reduced curve. Take the block action \(\operatorname{diag}(1,1,t,t)\). On \(Q_q\) use \([q a_0b_0:q a_1b_0:q a_0b_1:a_1b_1]\). The curve is \(a_0^3b_1-u a_1^3b_0=0\); at \(t=0\) it becomes \(L_{01}+3L_{13}\). The opposite direction gives \(L_{23}+3L_{02}\). For a fixed sign of the transverse character, the ordinary limit cycle is independent of the spectral marks: each component contributes the same two lines with multiplicities one and three. This statement concerns the Chow cycle. Full embedded limits can differ. The fixed disjoint-center projection ceases to be finite on these limits since the limiting lines meet the center.

The ratio \(T_t=(txy)/(tzw)\) is constant on the punctured family, but both numerator and denominator vanish on the reduced special cycle. Along the generic point of \(L_{01}\), retaining the first normal coefficients \(y=tY,\ w=tW\) resolves the ratio to \(xY/(zW)\). For the triple branch \(L_{13}\), make the base change \(t=\tau^3\) and use \(z=\tau Z,\ y=\tau Y\), with \(x,w\) units generically. The carrier becomes \(xY-qZw=0\), so the recovered ratio is \(xY/(Zw)\). In the binomial control the transformed equations are \(x^4-Z^3w=0,\ Y^4-Zw^3=0\). On a component with fixed \(q\), the first has three solutions over the generic point of the line; this accounts for degree three. The degrees 1 and 3 over the two lines give weighted traces \(M_1,3M_1\). These are cycle/algebra statements on the corresponding resolved generic charts, not a universal extension of \(T\) to the unrepaired special scheme. The normal direction, not merely the limit position, remembers the quadric.

In the binomial control \(F=x^4-z^3w,\ G=y^4-zw^3\), the block action gives \(t x^4-z^3w,\ y^4-tzw^3\). Substitute \(y=tY,w=tW\) and cancel powers of \(t\), giving \(x^4-z^3W,\ Y^4-zW^3\). Thus \(T_{\rm exc}^4=1\) on the degree-one resolved projection, with characteristic form \(A^4-B^4\). The degeneration is isotrivial after this resolution.

At the common corner \(e_1\), in the chart \(x=1\), retain local coordinates \(q=y/(zw)\) and \(\nu=z^3w/t\). On a reduced moving component \(q=q_i,\nu=v_i\), and
\[
 y=qzw,\qquad z^3w=t\nu .
\]
At \(t=0\), the simple \(w=0\) and triple \(z=0\) branches arise from the same equation. Recovering \(q\) on the common resolved model does not imply cancellation of their traces. Before scaling, the homogeneous point is \([z^4:z^3:q\nu z:\nu]\), so the original equations pull back to \(F(z^4,z^3,q\nu z,\nu)\) and \(G(z^4,z^3,q\nu z,\nu)\). The displayed pullbacks must be saturated where necessary; one must not identify their unsaturated special fiber with the generic transverse algebra closure.

More precisely let \(E_\eta\) be the length-\(m\) generic transverse algebra over \(k(z)\) (here \(z\) is the local longitudinal ratio on \(x=1\)). The elements \(q,\nu^{\pm1},q^{-1}\) are integral over \(k[z]\) by the constant-coefficient characteristic polynomials from the actual cycle. Define \(\mathcal A=k[z][q^{\pm1},\nu^{\pm1}]\subset E_\eta\). It is finite torsion-free, hence free of rank \(m\) over \(k[z]\); the generators recover the generic ambient coordinates. This defines the chosen closure, not an automatic statement about every pullback of \(F,G\). The corner model \(\mathcal A[w]\) is finite free over \(k[z,w]\), not over \(k[z]\). Its special family map uses \(t=z^3w\nu^{-1}\). The scheme-theoretic image of this local model has coordinate ring
\[
 R=k[z,w,qzw,z^3w\nu^{-1}]\subset\mathcal A[w],\qquad
 R_j=\sum_{r+s\le j}k[z]\,z^{r+3s}q^r\nu^{-s}
\]
in \(w\)-degree \(j\). This is the closure of the generic image (saturation in \(t\)); \(q,\nu\) are not asserted to descend to \(R\). In the resolved algebra \(\operatorname{Tr}(zq)=zM_1\), so \(M_1\) is its first normal derivative. The resolved model recovers this coefficient; it supplies no second-order vanishing condition.

## 3. Recovering the form by a determinant

Alternatively take a determinant before division: over \(k(z)\), use the multiplication matrices \(Y_t,W_t\) on the finite free closure of the generic projection in the \(x=1,z\ne0\) chart. Then
\[
 H(A,B)=\frac{\det(AzW_t-BY_t)}{\det(zW_t)}
 =\frac{[t^m]\det(AzW_t-BY_t)}{[t^m]\det(zW_t)}.
\]
The two determinants have exact order \(m\) (for the numerator as a polynomial in \(A,B\)) by their generic eigenvalues and the nonzero \(v_i\). This is algebraic cancellation of a common leading order in the norm, even if special multiplication matrices are nonzero nilpotents. It is a version of the established finite-algebra norm, not an independent vanishing identity.

## 4. What survives without resolution?

For \(v_i=1\), with distinct \(q_i\) (or a prescribed product with repetitions), consider the **particular** local family
\[
 (z^3w-t,\ \prod_i(y-q_i zw)^{n_i}).
\]
It is flat over \(k[t]\): eliminate \(t\) and use monicity in \(y\), with \(k[z,w]\) torsion-free over \(k[t]\). At \(t=0\) its ideal is
\[
 (z^3w,\ y^m-M_1zw y^{m-1}+e_2 z^2w^2 y^{m-2})
\]
for \(m\ge2\), where higher terms vanish modulo \(z^3w\) and \(e_2\) is the second elementary symmetric coefficient. Thus a particular full limit can retain the first two spectral coefficients in mixed nilpotent terms. They are visible generically on the triple branch where \(w\) is a unit and \(z^3=0\); their location is not confined to the corner. The natural homogeneous pair \(z^3w-x^4,\prod (z^2y-q_i x^3)^{n_i}\) has residual \(L_{23}\) of multiplicity \(8m\) (degree exhaustion and the cusp valuation); it is not a full translated-support CI. This contrasts local two-equation geometry with the required global homogeneous presentation.

Existing [relative tropical limits](relative_tropical_spectral_limits.md) and [two-sided boundary controls](spectral_toric_boundary_jet_control.md) already establish loss of spectral/trace information for ordinary fixed cycle limits and uniform-in-degree insufficiency of even full opposite initial ideals plus finite boundary jets among proper containing pairs with residual support. They do not exclude recovery for every exact translated-support CI, or compatibility across different lifts in the rank-two spectral kernel. Do not infer a new proof from one block action or the isotrivial resolved model.

## 5. Separate quadric-pencil comparisons

The following calculations concern the pencil geometry and possible thick structures on a spectral quadric. They are independent of the normal-term recovery above.

On \(Q_q=V(xy-qzw)\), joining the two coordinate lines gives the projectivity \([a:b]\mapsto[qa:b]\). Comparing it with the joining map on \(Q_1\) gives \([a:b]\mapsto[a:qb]\), with tangent multiplier \(q\) at the fixed endpoint. Taking these tangent lines with cycle multiplicities recovers a rank-\(m\) model of the spectral characteristic polynomial. This records the reduced cycle; the actual embedded nilpotents belong to the projection algebra of §1.

* At \(Q_\infty=V(zw)\), write \(zw=txy\) and graph a line as \(z=\alpha x+\beta y,\ w=\gamma x+\delta y\). The equations for containment are \(\alpha\gamma=\beta\delta=0,\ \alpha\delta+\beta\gamma=t\). The closures of the two smooth-fiber ruling branches are \(\beta=\gamma=0,\ t=\alpha\delta\) and \(\alpha=\delta=0,\ t=\beta\gamma\); they are not the entire special Fano scheme. Normalized Chow restrictions are \(H(1,t)\) and \(H(1,t)^3\); their derivatives are \(-M_1,-3M_1\). The first difference is the mixed first-normal-source residue (see the [opposite projection comparison](semigroup_descent_projection_resultants.md#5-compare-the-opposite-projection-return-to-the-established-first-jet-residue)), not an automatic vanishing. Balanced terms with equal powers of \(z,w\) coincide after the two line substitutions; this does not establish equality of their resultants.
* On a nonspectral smooth quadric the actual restricted pair meets only the two endpoints, each with Cartier length \(ab\). On a spectral quadric its common divisor has class \((h,3h)\) up to choice of rulings, with \(3h\le\min(a,b)\). It records the number of generic Jordan blocks per component of multiplication by the quadric equation, not their full lengths. For sole support and largest block length \(\ell\), \(m\le h\ell\); thus \(\ell\ge\lceil m/\lfloor\min(a,b)/3\rfloor\rceil\), giving \(\ell\ge8\) for \((a,b)=(8,8)\). Neither generator can have a spectral quadric factor: the proper subpair with that quadric would give a divisor of class \((d,d)\) supported only on same-ruling quartics of class \((1,3)\).
* The successive quotient by powers of a spectral quadric equation \(P\) uses \(D_j=V((I:P^{j-1})+(P))\) with kernel \(O_{D_j}(-2j+2)\) in \(O_{Y_j}\to O_{Y_{j-1}}\), \(Y_j=V(I,P^j)\). Generic layers count blocks of length at least \(j\). For sole support the top layer is pure (a subsheaf of the CM curve) and is a Cartier multiple \(h_{\rm top} C\) on the quadric. The inclusion of the top layer in \(O_Y\) is an injection \(O_{h_{\rm top}C}(-2\ell+2)\hookrightarrow O_Y\). Its image is annihilated by \(I_{h_{\rm top}C}\), so it factors through \(\mathcal Hom_Y(O_{h_{\rm top}C},O_Y)\). CI duality identifies this module with \(\omega_{h_{\rm top}C}\otimes\omega_Y^{-1}\). Both source and target are invertible on the Cartier curve \(h_{\rm top}C\). At its generic Artinian local ring an injective map between free rank-one modules is multiplication by a unit, so its restriction to \(C\) is nonzero. Since \(C^2=6\), adjunction gives \(\deg_C\omega_{h_{\rm top}C}=-8+6h_{\rm top}\); also \(\deg_C\omega_Y=4(a+b-4)\) and \(\deg_C O_C(-2\ell+2)=-8\ell+8\). The nonzero line-bundle map therefore gives \(8\ell+6h_{\rm top}\ge4(a+b)\), with \(h_{\rm top}\ell\le m\). For \((6,6)\), \(\ell=5\) requires \(h_{\rm top}\le1\), contradicting the inequality; the bound on \(h_{\rm top}\) is essential to this conclusion. This inequality constrains the possible top layer; it gives no first-trace identity. See the existing [spectral geometry](chow_section_spectral_geometry.md) for related layer comparisons.
* The [common projection graph](spectral_translation_projection_graph.md) describes the opposite-coordinate spectral shear and the two residual lines of the original-equation pullback. This is a different action from the moment-preserving block action above.
