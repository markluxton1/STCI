# Literature transfer: cuspidal periods, boundary classes, and global residues

Cuspidal periods suggest two ways to retain first-order boundary data: restriction of actual ambient divisor classes and relative classes of the two equation maps. The toric residue calculation provides a separate test of how much the original equations contribute.

## The spectral cusp and its boundary class

Use the homogeneous Chow spectrum
\[
 H(A,B)=\prod_i(v_iA-u_iB)^{n_i},\quad
 m=\sum_i n_i,\quad q_i=u_i/v_i,\quad M_1=\sum_i n_i q_i,
 \quad A=xy,\ B=zw.
\]
Here ambient coordinates are \([z:x:y:w]\), all marks are interior, and \(q_i\) is the finite spectral chart. Vanishing means \(h_1=0\) for the homogeneous coefficient, not arbitrary translation of the origin. See [spectral boundary modulus](../arguments/torus/spectral_boundary_modulus.md), [marked Chow endpoint incidence](../arguments/torus/marked_chow_endpoint_incidence.md), and [plane pencil equation bundles](../arguments/torus/plane_pencil_equation_bundles.md).

Rosenlicht's generalized Jacobian and Serre's *Algebraic Groups and Class Fields*, Ch. V, give the classical identification
\[
 J(\mathbf P^1,2\infty)\simeq \operatorname{Pic}^0(E)\simeq \mathbb G_a,
\]
where \(E\) is the rational curve obtained by pinching the doubled point at infinity. The ordinary cuspidal plane cubic is a model: \(P(q)=[q:1:q^3]\) on \(Y^2Z=X^3\), identity \(O=P(0)\), cusp at infinity. Its completed cusp ring is \(R=k[[t^2,t^3]]\), normalization \(N=k[[t]]\), \(t=1/q\). The local quotient \(N^\times/R^\times\) is the additive group via the normalized first coefficient (choice of sign for Abel–Jacobi). For \(D=\sum_i n_iP(q_i)\), the function representing \(D-mO\) on the normalization is
\[
 \prod_i(1-q_it)^{n_i}=1-M_1t+O(t^2).
\]
Its descent, the triviality of the degree-zero divisor class on \(E\), and the vanishing of the first moment are equivalent. This includes collisions. The underlying degree-zero line bundle on \(\mathbf P^1\) is always trivial; its framing at \(2\infty\) is not. In characteristic zero the additive group has no nonzero torsion; in characteristic \(p\) it is killed by \(p\); this is a compatibility observation, not a characteristic-transfer theorem.

BM4–BM6 of the boundary-modulus account already produce an ordinary product of carrier norms for **every** actual pair, with normalized product \(H(T,1)^4/T^{4m}\) and first boundary coefficient \(-4M_1\) (using monic finite-chart normalization). The unresolved step is aggregate first-jet cancellation, not existence of a norm. Ordinary rational equivalence forgets exactly this information. The marked endpoint incidence account also already identifies a cuspidal spectral line on a carrier stratum, and a larger quartic linear system factoring through the pinch; the latter image need not itself be an ordinary cuspidal cubic.

## Both marked spectral points

For the moduli \(0+\infty\), \(2\infty\), \(0+2\infty\), and \(2[0]+2[\infty]\), the generalized Jacobians of \(\mathbf P^1\) are respectively \(\mathbb G_m\), \(\mathbb G_a\), \(\mathbb G_m\times\mathbb G_a\), and \(\mathbb G_m\times\mathbb G_a^2\). These follow from the local unit groups modulo the indicated powers of the maximal ideals, divided by the diagonal constants. A modulus containing \(0\) requires a reference divisor disjoint from it. For nonzero finite marks and reference \(m[c]\) with \(c\ne0,\infty\), the function \(\prod_i(T-q_i)^{n_i}/(T-c)^m\) has value \(\prod_i q_i^{n_i}/c^m\) at zero, logarithmic derivative \(m/c-\sum_i n_i/q_i\) there, and first coefficient \(mc-M_1\) in \(1/T\) at infinity. The reference shift is part of these spectral invariants. The [physical endpoint reversal](../arguments/torus/marked_chow_endpoint_incidence.md) preserves the mark \(q\).

A positive tensor power of the marked degree-zero cusp class can be trivial in characteristic zero only when the class itself vanishes. Therefore an independently imposed torsion relation on this class would suffice for UM1. The [conditional \((2,12)\) root-surface analysis](../arguments/spectral/conditional_2_12_surface_and_symbol_geometry.md) uses the absence of additive 12-torsion in specific cuspidal strata for a different line bundle. This supplies a precedent for the mechanism. The missing step for the spectral cusp is a source-imposed relation on its own marked class that survives the conductor.

## Endpoint cusps versus spectral cusp

Projection of the fixed quartic \([S^4:S^3T:ST^3:T^4]\) from \(p_\infty\), after removal of the common factor, yields \([S^3:S^2T:T^3]\) on \(Y^3=X^2Z\). The same holds after exchanging endpoints and for diagonal translates. In endpoint coordinates \(w=1,\ s=z/x\), a component has \((z,x,y)=(\alpha_i s^4,\alpha_i s^3,q_i s)\), \(\alpha_i,q_i\ne0\). Projection from \(p_\infty\) gives \([z:x:y]=[\alpha_i s^3:\alpha_i s^2:q_i]\), whose cusp has ring \(k[[s^2,s^3]]\). Here \(s\) is longitudinal, not the inverse spectral variable \(t=1/q\). Do not identify the two curves or parameters without a comparison map.

The graph construction in [the marked cusp trace account](../arguments/torus/marked_cusp_trace_modules.md) uses the longitudinal cusp ring and multiplication \(T\) by \(y\), with generic trace \(sM_1\). Its determinant \(\det(1-T)=\prod_i(1-sq_i)^{n_i}\) defines the same scalar first-order gluing defect. Fixed-Chow presentations give both free and nonfree graph modules. A clutching line on an auxiliary cusp can encode that coefficient even for a nonfree module, but this does not identify it with an ambient restriction forced trivial by the original CI. Freeness, stable periodicity and local duality cannot be silently assumed to imply the desired vanishing.

## Transferable argument 1: periods from effective divisor classes

Colombo–van Geemen–Looijenga, [*Del Pezzo Moduli via Root Systems*](https://arxiv.org/abs/math/0702442), §3, opens with the restriction of marked divisor classes orthogonal to the anticanonical cuspidal curve. The additive period is explicit: for distinct smooth points in coordinates \([1:q:q^3]\),
\[
 \det(1,q_i,q_i^3)_{i=1}^3
  =\prod_{i<j}(q_j-q_i)(q_1+q_2+q_3).
\]
Collinearity is balance; six points on a conic are balanced, and more generally a length \(3d\) effective Cartier divisor on the smooth locus is in \(|O_E(d)|\) precisely when its moment vanishes, with the chosen flex origin. This follows from \(O_E(1)\simeq O_E(3O)\) and surjectivity of restriction of plane forms. Multiplicities use Cartier divisors rather than repeated evaluation columns.

Sakai, [*Rational Surfaces Associated with Affine Root Systems and Geometry of the Painlevé Equations*](https://repository.kulib.kyoto-u.ac.jp/handle/2433/181435), gives a model for the mechanism: effective divisors disjoint from an anticanonical boundary restrict trivially. Blow up distinct smooth spectral marks on a plane cuspidal cubic, retaining their weights \(n_i\). For \(3\mid m\), with \(h,e_i\) the pullback line and exceptional classes and \(E'\) the strict transform,
\[
 \beta=(m/3)h-\sum_i n_ie_i,\quad \beta\cdot E'=0,\quad
 r_{E'}(\beta)=-M_1.
\]
If an effective representative is disjoint from \(E'\), the restriction is trivial. If \(3\nmid m\), pad the divisor with copies of \(O\) (include the corresponding blowup and weight); coalescing marks must be treated with their total weights or compatible infinitely-near markings. The blowup alone does not supply effectiveness/disjointness. Indeed constructing a plane curve cutting the desired divisor from the marks alone is equivalent to balance. The noncircular transfer question is whether the actual two equations induce an ambient divisor of the required class, or an independent vanishing restriction. No such construction has been established.

## Transferable argument 2: relative Koszul classes

Binda–Krishna, [*Zero Cycles with Modulus and Zero Cycles on Singular Varieties*](https://arxiv.org/abs/1512.04847), Binda–Saito, [*Relative Cycles with Moduli and Regulator Maps*](https://arxiv.org/abs/1412.0385), and the classical relative K-theory localization/fiber sequence suggest retaining the boundary trivialization of the Koszul complex rather than only its absolute class.

Take a general plane avoiding the two endpoints and meeting the four base lines of the quadric pencil in four distinct points. Resolve the restricted conic pencil by blowing up those points: \(p:X\to \mathbf P^1_T\), and set \(B_X=p^*(2\infty)\). The finite plane section \(W\) of the actual CI avoids the base points and \(B_X\). Its pullback Koszul resolution is exact on \(B_X\), giving a relative perfect-complex class in \(K_0(X,B_X)\). Choose a degree-matched reference \(W_0\) supported over \(0\) and avoiding the base points (e.g. a general degree-\(a\) plane form intersecting \(x^b\), with the general plane and form chosen accordingly). Both resolutions use the same line bundles. Thus their absolute classes agree.

For these two Koszul complexes, the derived pushforwards are the torsion sheaves \(p_*\mathcal O_W\) and \(p_*\mathcal O_{W_0}\) in degree zero since the restrictions of \(p\) to the finite supports are finite. Both sheaves vanish on a neighborhood of \(2\infty\), giving the canonical frames there. The determinant of a torsion sheaf on a smooth curve has divisor given by its local lengths. A general plane cuts each translated quartic in degree four, with the cycle multiplicities retained, and the entire reference has length \(ab=4m\) over \(0\). With the determinant convention taking the difference in this order, the resulting framed divisor is
\[
 p_*[W]-p_*[W_0]=4(D_q-m[0]).
\]
Its rational function normalized to have value one at infinity is \(H(T,1)^4/T^{4m}\), with \(H(T,1)\) monic. Its expansion gives the frame through \(2\infty\). This is exactly the [BM6 framed norm](../arguments/torus/spectral_boundary_modulus.md#every-actual-pair-has-such-a-product-of-norms). The opposite determinant convention inverts the function.

The relative exact sequence
\[
 K_1(X)\longrightarrow K_1(B_X)\longrightarrow K_0(X,B_X)
 \longrightarrow K_0(X)
\]
places the difference in the image of \(K_1(B_X)\). The open question is what the original equation maps force on this relative class on \(X\), before pushforward. Equivalently, seek a constraint on its boundary representative in \(K_1(B_X)/\operatorname{im}K_1(X)\) that forces the additive determinant component to vanish. Equality of the absolute classes supplies the boundary representative. The calculation on the spectral base already identifies its determinant with the known first-jet invariant.

## Transferable argument 3: toric global residues

See [the Newton-defect and residue argument](../arguments/torus/toric_residue_newton_defect.md) for the full calculation, known balanced control, presentation-dependence, unbalanced plane control, and precise stopping point.

## Literature and continuity

- Rosenlicht (1954), *Generalized Jacobian Varieties*, and Serre, *Algebraic Groups and Class Fields*, Ch. V: the cusp and doubled modulus are established constructions.
- Bloch–Esnault, [*An Additive Version of Higher Chow Groups*](https://arxiv.org/abs/math/0112101); Kahn–Saito–Yamazaki, [*Reciprocity sheaves I*](https://webusers.imj-prg.fr/~bruno.kahn/preprints/rec-7.1.pdf): additive cycles and modulus reciprocity; compare BM3 for an already precise sufficient norm condition.
- Colombo–van Geemen–Looijenga and Sakai: the significant transferable mechanism is an independently effective/disjoint ambient divisor, not another expression of the moment.
- Relative K-theory: retain the actual Koszul maps and investigate their boundary torsion; this is not a deduction from absolute K-theory.
- Toric residues: compare the actual boundary dualizing algebras rather than treating Newton counts as a trace constraint. Pure Newton-polytope route should be parked after the bounded test.
