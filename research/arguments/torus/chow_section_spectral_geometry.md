# Classical Chow restriction, spectral completion and collision geometry

**Scope.** Characteristic zero; cycles of translated smooth quartics with total multiplicity \(m\). This note organizes the established restriction, interpolation and moment formulas into the current moduli program. The interpretation of the FM fiber is scoped to distinct retained interior markings. See the [proof boundary](universal_first_moment_proof_boundary.md) for actual CI coverage.

## From the classical Chow form to the spectral polynomial

Write \(R_Z=\prod_i R_{C_i}^{n_i}\), \(\sum n_i=m\), a degree-\(4m\) section of \(\mathcal O_{\operatorname{Gr}(2,4)}(4m)\). The auxiliary parametrization \(C_i=[s^4:s^3t:u_i st^3:v_i t^4]\) identifies the existing family; it is not a separate coordinate model.

Choose the skew axes \(L=\langle e_0,e_1\rangle\), \(L'=\langle e_2,e_3\rangle\). Their joining lines form the Segre surface \(\Sigma=L\times L'\) in the Grassmannian; \(\mathcal O(1)|_\Sigma=\mathcal O(1,1)\). For a line joining \([a:b]\) and \([c:d]\), the two plane equations restrict on \(C_i\) to \(s^3(at-bs)\) and \(t^3(cv_it-du_is)\). The binary resultant gives
\[
 R_{C_i}|_\Sigma\doteq (bc)^3(bc-q_iad),\qquad q_i=u_i/v_i .
\]
The degree-three endpoint contributions are the fixed base divisors of the two projections. The lines through \(e_0\) (\(b=0\)) and \(e_3\) (\(c=0\)) form fixed divisors in \(\Sigma\) with multiplicity three in this restriction, not generic intersection length three for an individual joining line. After removing the base divisors both projections from the quartic have degree one; the moving graph of incidence is a projectivity. This is the reason to choose these axes. The other complementary pairs give different moving degrees, including the degree-three map onto the same spectral graph for \(02|13\). See [the product-model derivation](transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces).

Normalizing the moving factor on the interior gives
\[
 R_Z|_\Sigma\doteq (bc)^{3m}H_Z(bc,ad),\qquad
 H_Z(A,B)=\prod_i(A-q_i B)^{n_i}.
\]
The classical form has degree \(4m\) in six Plücker coordinates modulo the Plücker relation; its restriction has bidegree \((4m,4m)\); the binary spectral form has degree \(m\). The spectral polynomial can be the central working object because it is derived from the classical Chow form, not because it is an independent choice of coordinates.

## The intermediate plane zero-cycle Chow form

Fix \(P=[1:1:0:0]\in L\), and \(\Pi=\langle P,L'\rangle=V(x_1-x_0)\). Since the plane equation pulls back to \(s^3(t-s)\), its intersection divisor on each \(C_i\) is \(3[e_3]+[P_i]\), with \(P_i=[1:1:u_i:v_i]\). In homogeneous plane coordinates \([x_0:x_2:x_3]\), the Chow form of the residual zero-cycle is
\[
 \mathcal C_Z(X,Y,W)=\prod_i(X+u_iY+v_iW)^{n_i}.
\]
Indeed restriction of \(R_Z\) to lines in \(\Pi\) is the Chow form of the proper plane-section cycle, up to scalar, with fixed factor \(W^{3m}\) for \(e_3\); removing it gives \(\mathcal C_Z\). This realizes the [existing paired coefficient polynomial](chow_arrangement_moments.md#the-homogeneous-transverse-chow-form-as-a-section-norm) as a classical zero-cycle Chow form. Each \(P_i\) recovers exactly one translated quartic, including multiplicity of its Chow factor. Thus this plane section, on the given family, loses no cycle information. It does not recover arbitrary embedded CI structures.

The pencil of lines in \(\Pi\) through \(P\) is \(X=0\) in the dual plane. Projection from \(P\) onto \(L'\) maps \(P_i\) to \([u_i:v_i]\), and
\[
 H_Z(A,B)=\frac{\mathcal C_Z(0,-B,A)}{\prod_i v_i^{n_i}}.
\]
A spectral root describes an incident joining-line projectivity or, equivalently, the quadric \(Q_q=V(x_1x_2-qx_0x_3)\) containing the quartic. In particular \(H_Z(x_1x_2,x_0x_3)\) describes the corresponding weighted union in this quadric pencil. Different curves can have the same root: the fiber of the projection from \(P\) is a line with the disallowed points removed. The spectral roots specify carrier quadrics, not individual quartics. The ternary form recovers their pairing; the existing [paired interpolation theorem](spectral_interpolation_and_polar_saturation.md#2-kh-is-a-partial-fraction-interpolation-function) also recovers each curve from \(H\) and one degree-\((m-1)\) polynomial when the spectral values distinguish the support. Higher information is required at spectral collisions of distinct curves.

This plane realization identifies the interior single-factor space with an open of \(\Pi\). It does not identify the entire normalized orbit Chow surface with \(\Pi\); its boundary and refinements must be kept distinct.

## Centroid and completion

In the plane chart \(x_3=1\), the residual points have coordinates \((1/v_i,q_i)\). Their weighted affine centroid is
\[
 \bar P=\left(m^{-1}\sum_i n_i/v_i,\ m^{-1}\sum_i n_i q_i\right).
\]
Thus \(M_1=0\) means the centroid lies on the distinguished line \(x_2=0\) of this affine plane. Equivalently the spectral divisor minus \(m[0]\) is trivial in the [generalized Jacobian with modulus \(2\infty\)](spectral_boundary_modulus.md#1-depression-is-a-first-order-boundary-trivialization). These are interpretations of the same distinguished coefficient, not consequences of translating the origin arbitrarily.

For ordered occurrences, forgetting the last root in the finite spectral product has a unique centered completion \(q_m=-\sum_{i<m}q_i\), with the admissibility conditions in [diagonal sections and first-moment completion](marked_chow_configuration_boundary.md#diagonal-sections-and-first-moment-completion). If UM1 holds, every actual CI completion must lie over that unique spectral value. It does **not** assert uniqueness or existence of a completing quartic or actual CI. On the full Chow product the permitted completions are points on the corresponding residual-plane line through \(P\), restricted to the allowed open. In particular this line is absent from the interior if the prescribed spectral value is zero. On the unordered polynomial side the addition of a single spectral factor is uniquely specified by the coefficient of the retained monic polynomial. This is different from forgetting the spectral origin.

The research intuition is that CI realization imposes relations on the roots and hence the elementary symmetric coefficients, possibly also on the paired information. UM1 is one distinguished proposed relation, not an assertion that further universal spectral-only equations exist. Fixed bidegree matters: the [quartic realization classification](../../results/quartic_chow_pencil_classification.md) and [complete low-degree spectral images](chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44) show that in \((4,4)\) every depressed quartic with nonzero constant occurs on the invariant locus, although paired realizability is more restrictive. Thus even a full spectral image may fail to distinguish the actual realization locus in the richer Chow space.

## Collision geometry and the exact remaining question

The [Gelfand–MacPherson and projected-collision comparison](chow_projection_collision_transfer.md) identifies the spectral map with a marked Grassmannian contraction on the projective quotient, and explains why full FM does not resolve spectral-only collisions. The affine mean splits off a translation factor from the full FM space, so the ambient centered locus is smooth and is the closure of centered distinct configurations there. This isolates the actual realization question from the ambient extension of the moment condition. If projected collision directions are needed, retain the simultaneous graph of the projected FM map; its extra information is distinct from full-point collision directions. The same phenomenon yields a candidate negative answer to the CGK/Grassmannian natural isomorphism question.

Use the product \(S^m\) for ordered factors and the FM construction on a smooth model of \(S\) when relative collision directions or scales are relevant. Over distinct retained interior points, the FM forgetful fiber is the blowup of the surface at those points. If the permitted spectral line passes through a retained point \(R_i\), its strict transform meets the exceptional \(\mathbf P(T_{R_i}S)\) in the direction \(\mathbf P(\ker dq_{R_i})\) (on this smooth projection open). The total inverse image of this *fixed-fiber* line also contains the exceptional curve. Do not identify the strict transform of the fixed-fiber line with the restriction of the global closure of the varying centered locus, or presume the entire exceptional curve is attainable by actual CI degenerations. Compare the [FM section discussion](marked_chow_configuration_boundary.md#diagonal-sections-and-first-moment-completion) and the original [Fulton–MacPherson construction](https://annals.math.princeton.edu/1994/139-1/p06).

The purpose of studying FM is to understand how geometry known for distinct translates extends to collisions, not simply to resolve diagonals for their own sake. The relevant spaces include the actual CI parameter space, its marked Chow image, and the reduced-arrangement closure in a suitable collision model. Study their maps and fibers and which embedded data can be recovered from relative position data. A closed centered condition on the reduced arrangement locus already persists at its finite spectral limits; FM can explain that boundary geometry but cannot by itself extend the known vanishing to arbitrary repeated-cycle realizations. In particular distinct curves with a shared spectral root are not a diagonal of the full Chow product.

The precise remaining question is whether the image of **every actual proper homogeneous CI** with entire translated fundamental cycle belongs to the centered spectral hyperplane. Reduced CIs and their Chow limits already satisfy it; several other repeated-cycle cases are established in the [proof boundary](universal_first_moment_proof_boundary.md). What is missing is a general connection between arbitrary embedded CI realizations of repeated cycles and the centered condition (or a counterexample). It is neither necessary nor currently justified to assert that every repeated CI is a limit of reduced translated CIs. The product/forgetful/FM comparison should identify what extends, what additional compatibility is needed, and what lies outside that closure. Investigate the actual spectral images and full Chow fibers at fixed bidegree using existing geometry before inventing new equations or pursuing special partitions. Examples can reveal this geometry and guide the theory.
