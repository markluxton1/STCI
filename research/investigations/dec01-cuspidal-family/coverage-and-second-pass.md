# December 1 conversation coverage and second-pass synthesis

**Status:** preservation audit of the cuspidal-family discussion and its
endpoint-extension branch. The research lead requested a thorough account
because the importance of the various ideas is not yet clear. The purpose
of this index is to retain the alternatives, including ones that did not
give a new implication, rather than select one as the sole research agenda.
The five companion notes reconstruct the mathematics of the discussion.
The family discussion and its branch are represented by those
reconstructions. Full transcript coverage of the two could not be verified.
The linked proof owners give the scope of the independent checks.

**Subsequent status.** [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md) gives \(M_1=1\) on an actual whole
translated cycle. The relative Picard-zero chart survives on its
stated carriers. A reference-cut argument forcing descent for every
pair is ruled out. The older inverse-support and mate questions in the
elliptic construction remain open, as does sole-support STCI.

Throughout, retain the entire weighted cycle of an actual proper
homogeneous CI unless otherwise indicated. Use [z:x:y:w]=[x0:x1:x2:x3],
A=xy, B=zw, q=A/B, H(A,B)=prod(A-q_i B)^{n_i},
m=sum n_i=ab/4, M_1=sum n_i q_i. The field is algebraically closed of
characteristic zero unless a cited owner explicitly extends the scope.

## 1. Navigation and conversation coverage

The later [actual-source synthesis](../../arguments/torus/universal_first_moment_corpus_review.md)
integrates the local source and linkage results with the framed endpoint
proofs. Use the [mixed Jacobian transfer](../../arguments/torus/endpoint_jacobian_transfer.md)
for the direct cancellation at both endpoints of the nonreflecting control
and the [crossed-parity proof](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil)
for the generic residual support conclusion. The separate endpoint discussion
supplies the [degree-three projection and its pinch](../../arguments/torus/spectral_cusp_endpoint_contraction.md#an-abstract-map-identifying-the-spectral-origin-and-cusp).
The [asymmetric actual control](../../arguments/torus/framed_norm_torsion_coalescence.md)
uses the original marked norm and has a different role.

| Phenomenon or question | Where preserved | Scope and consequence |
|---|---|---|
| Cuspidal cubic as the opposite endpoint carrier for fixed u | [Realization and periods, §1](realization-and-periods.md#1-spectral-cusp-and-elliptic-comparison) | Additive group law on the smooth locus; collinearity, Cartier weights and first moment |
| Elliptic smoothing, rank-one matrix, paired endpoint polynomial resultant | [Realization and periods, §1](realization-and-periods.md#1-spectral-cusp-and-elliptic-comparison) | Why the missing linear jet occurs in the invariant endpoint chart; not a deformation of arbitrary embedded CIs |
| Spectral graph versus longitudinal projection and the conic incidence | Same §1 | Endpoint sections, exceptional plane fibers and failure of the naive graph to retain weights |
| Sheet involution, length-two attachment, contraction and torsion-free pencil | Same §1 and §2 below | Negation on Picard, loss of a section under contraction |
| Multiplication degenerating to addition when two fixed points collide | [Realization and periods, §2](realization-and-periods.md#2-coalescing-two-fixed-points-multiplication-and-addition) | A group and gluing algebra over a parameter, not the entire stabilizer of a double point |
| Actual source reversal, quadratic realization map, marked-root genus-three cover and genus-one quotient | [Realization and periods, §3](realization-and-periods.md#3-actual-realization-branching-as-opposed-to-spectral-collision) | Realization ramification can occur without spectral-root collision; negation quotient forgets odd moments |
| Chosen tangential degeneration and the degree-eight triple realization fiber | Same §3 | Distinguishes actual source branching from a choice of compactification; no general classification inferred |
| Family of opposite plane quartics and common partial normalization | [Conductor and common quotient, §1](conductor-and-common-quotient.md#1-a-common-partial-normalization-of-the-opposite-carrier-curves) | Common ordinary cusp quotient even when the remaining generalized Picard group changes |
| Norms with modulus, surface zero-cycles, invariant mate descent | [Conductor and common quotient, §2](conductor-and-common-quotient.md#2-multiple-sheets-and-the-common-surface-with-modulus) | Finite chart contraction and actual invariant realization; no uniform extension to the other parameter chart |
| Longitudinal degeneration, embedded point, missing first jet | [Conductor and common quotient, §3](conductor-and-common-quotient.md#3-degenerating-the-longitudinal-transition-and-the-embedded-point) | The conductor connecting map in ambient frames carries the spectral eigenvalue |
| Actual nonreduced finite modification, complement to conductor defect, 24=12+12 control | [Conductor and common quotient, §4](conductor-and-common-quotient.md#4-actual-nonreduced-finite-modification-and-its-complementary-module) | The defect can retain only part of the spectral trace; not the normalization of the full family |
| Duality, contact differential, opposite logarithmic residues | [Conductor and common quotient, §5](conductor-and-common-quotient.md#5-why-duality-and-the-alternating-pairing-do-not-supply-cancellation) | Equal rather than opposite dual traces, scalar allowed by the twist |
| Local two-surface function gluing and global homogeneous lifting | [Endpoint framing and crossed carrier, §1](endpoint-framing-and-crossed-carrier.md#1-actual-functions-and-endpoint-extension) | Actual CI compatibility; global extension of q is too strong |
| Ordinary and framed Čech classes, ambient lifts to both surfaces | [Endpoint framing and crossed carrier, §2](endpoint-framing-and-crossed-carrier.md#2-ordinary-versus-framed-cech-classes) | The ordinary class forgets constants. The framed lifts exist for every such actual CI. |
| Four coordinate-divisor filtrations, endpoint multiplication and doubled fibers | [Endpoint framing and crossed carrier, §3](endpoint-framing-and-crossed-carrier.md#3-endomorphism-lattices-and-the-commuting-trace-square) | The ratio of equal-colength ideals gives the marked endomorphism. The unmarked defect forgets shifts of its trace. |
| Two doubled endpoint planes, common thickened center, source jets | [Simultaneous endpoint restrictions, §3](endpoint-extension-and-reassessment.md#3-simultaneous-endpoint-restrictions-and-their-limitation) | The actual embedded equations matter on the overlap, even though the CI itself misses it. |
| Trace naturality, infinitesimal norm and Koszul pole reduction | [Framed trace and norm, §3](endpoint-framing-and-crossed-carrier.md#3-endomorphism-lattices-and-the-commuting-trace-square) and [Koszul comparison, §4](endpoint-framing-and-crossed-carrier.md#4-simultaneous-equation-compatibility-and-pole-reduction) | The ordered Čech-to-Koszul comparison gives the positive fraction. The translated-support Jacobian identity reduces pole orders. |
| Varying the cut on an actual curve and Rosenlicht regularity | [Simultaneous endpoint restrictions, §4](endpoint-extension-and-reassessment.md#4-moving-a-cut-detects-residual-variation-not-the-absolute-period) | The differential detects some residual variation. Singularities and constant spectral residuals can conceal it. |
| Varying the mate on a fixed carrier curve, generalized Jacobian with modulus | [Endpoint framing and crossed carrier, §5](endpoint-framing-and-crossed-carrier.md#5-carrier-reciprocity-and-mixed-boundary-residue) | Boundary jet functional for a difference of divisor traces, not the absolute zero |
| Binary reference pair and two routes, mixed Parshin boundary term | [Carrier reciprocity, §5](endpoint-framing-and-crossed-carrier.md#5-carrier-reciprocity-and-mixed-boundary-residue) and [sign check, §4](#4-check-on-the-two-reciprocity-routes-and-their-signs) | The mixed term uses first normal jets. Individual contributions can use second layers. |
| Individual versus mixed traces; Hamiltonian response and exceptional centers | [Endpoint framing and crossed carrier, §6](endpoint-framing-and-crossed-carrier.md#6-what-the-second-layer-theorem-already-settles) | Existing arbitrary-center flexibility prevents a first/second-jet-only proof |
| Applying the intrinsic involution to just one equation | Same §6 | Crossed intersection flips the first-jet symplectic residue; only entire translated cycles admit its moment interpretation |
| Independent parity pencils, hyperbola locus and fixed carrier | [Endpoint framing and crossed carrier, §7](endpoint-framing-and-crossed-carrier.md#7-independent-parity-pencils-and-the-fixed-carrier) | Retains the two actual equations and all possible component multiplicities |
| Generic residual support and normalization branch excess | [Divisorial branches, §8](endpoint-framing-and-crossed-carrier.md#8-divisorial-branches-and-a-precise-remaining-problem) and [fixed-carrier qualifications, §5](#5-fixed-carrier-retain-all-potential-failure-modes) | The generic drop applies to sole support. Distinct conjugate excess branches also use parity coprimality. |
| Relative conductor algebra and generalized Picard-zero realization scheme | [Relative conductor algebra, §2](relative-conductor-realization-audit.md#2-one-conductor-algebra-over-the-whole-parameter-line) and [mate realization theorem, §4](relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber) | The normalized invariant mate chart is the Picard-zero scheme, including over nonreduced coefficient bases. |
| Ramification from relative conductor, persistent canonical differential | [Relative conductor realization audit, §§5–6](relative-conductor-realization-audit.md#5-ramification-derived-from-the-conductor-rather-than-guessed) | The cubic and quadratic fibers have a common descent explanation; common differential is -dq |
| Reference-cut speculation and its stopping decision | [Simultaneous endpoint restrictions, §5](endpoint-extension-and-reassessment.md#5-decision-at-the-end-of-the-first-pass-park-the-speculative-reference-cut-route) | A vanishing reference cut would require a construction from the actual pair. |

The relative carrier geometry and the crossed-source construction
study different restrictions on actual pairs.
The research lead's redirection away from degree-by-degree examples,
and later encouragement of the connections between actual functions,
line bundles and endomorphisms, are part of the context. A suggestion
parked in one calculation should not be treated as a prohibition on
using the mathematical resource when a new geometric question warrants it.

## 2. Additional distinctions in the cusp and group models

The normalizing parameter q is not the longitudinal coordinate on an
actual translated quartic. On its two affine ends r=x/z and r^-=y/w,
r r^-=q. The graph and conic-pencil construction in the first note
retains this distinction. The map to the cusp is the rational spectral
map composed with its normalization; it is constant on each reduced
translated quartic and undefined at the shared endpoints as an ambient
rational map. The finite longitudinal projection has degree four on
each reduced branch, while the separated longitudinal model has degree
one. This explains the two trace normalizations M_1 and 4M_1.

For the chosen elliptic comparison eta^2=xi^3+lambda xi, the t=eta/xi
pencil on a smooth fiber has pole divisor O+tau, where tau is the
nonzero two-torsion point. It can be described as I_tau(3O), since
2tau is linearly equivalent to 2O. On the cuspidal fiber the relevant
rank-one torsion-free sheaf retaining the normalization pencil is
nu_*O_{P^1}(1); it is not an invertible degree-one line bundle.
This was the comparison suggested in the conversation, and a
flat family realizing that sheaf specialization must retain its
chosen polarization. It is not a statement that the full actual
CI family admits this smoothing.

The degeneration of the stabilizer of two marked points is most
naturally the family of normalized units of k[t]/(t(t-delta)).
At delta=0, the pointwise action on the length-two scheme (identity
first jet) is essential; merely preserving its support or the double
point leaves an extra scaling group. The multiplicative relation
prod(1-delta q_i)^{n_i}=1 has additive limit only after taking
the divided difference, not by setting delta=0 in that equation.
The relative conductor audit realizes the corresponding group
transition on an actual invariant mate chart, whereas the
elliptic slices are comparison models.

The intrinsic parity involution tau used later in the crossed
intersection fixes each translated curve and its spectral q_i.
It is distinct from spectral negation (which changes q_i to -q_i)
and from the realization-sheet reversal. In particular the sign
change of Theta on crossing one equation does not assert a
geometric spectral-negation map between the two intersection cycles.

## 3. Full coordinate-divisor and extension dictionary

The [coordinate orders, actual endpoint ideals, and trace square](endpoint-framing-and-crossed-carrier.md#3-endomorphism-lattices-and-the-commuting-trace-square)
are in the framed account. Its [Čech calculation](endpoint-framing-and-crossed-carrier.md#2-ordinary-versus-framed-cech-classes)
gives the ordinary and framed classes and the comparison between
the longitudinal and spectral groups.

## 4. Check on the two reciprocity routes and their signs

For fixed lambda nonzero, use the proper plane intersections and
T(H,K)=T_lambda(H,K) of the companion. If R_H(h) denotes
the sum of Res(q dlog h) at the normalized boundary on the
carrier H, including its multiplicities, then curve reciprocity
gives exactly
\[
 T(F,G)=-R_g(F/f)-R_F(G/g)
       =-R_f(G/g)-R_G(F/f).
\]
The zero reference is T(f,g)=0; this is a reference pair of
equations, not a choice of reference cut of an arbitrary source.
The equality of the two paths merely expresses commutativity
of intersection; it does not force the common value zero.
For a normal branch with pole order e the relevant congruence
is modulo order e+1 (a regular unit ratio congruent to 1 there
gives zero contribution). Ramification matters; this can be
smaller than the pullback of the double spectral modulus.

The mixed expression has a useful sign/flag verification.
Put a=F/f, b=G/g on the plane and eta=q dlog(a) wedge dlog(b).
The divisors of a and b have no common curve, since all four
mixed pairs avoid the center and are proper. After cancellation
within each ratio the first residues along div(a) are
ord_E(a) q dlog(b)|_E. At an interior flag their sums give
the four-term mixed difference. At the boundary where f=0,
div(b) has no components through the point because G|_L=g
and f,g have no common zero. Point reciprocity relates
the sum along div(a) there to minus Res_p Res_L eta.
Curve reciprocity on div(a) relates the interior sum to
minus the boundary sum. Hence the mixed difference is
the sum over f=0 of Res_p Res_L eta with the normal-first
orientation. Singular branches are handled by normalization
and their valuations. The two residue reciprocity laws
are classical on a smooth proper algebraic surface; see
[Osipov, Adelic constructions of direct images for differentials and symbols](https://arxiv.org/abs/math/9802112).
The independent mathematical and literature checks recovered these two
signs and the unit condition at the \(f\)-zero flags. The independent
local calculation recovered the [normal-first differential](endpoint-framing-and-crossed-carrier.md#5-carrier-reciprocity-and-mixed-boundary-residue),
where only the first jets survive in the mixed term.

For comparison, in the known [twisted-cubic plus line control](../../arguments/torus/chow_hilbert_symplectic_form.md#2-endpoint-collapse-and-a-gorenstein-center-do-not-force-isotropy),
F=x^2-zy, G=y^2-wx, f=x^2, g=y^2. On x=1, xi=y/x,
A_lambda=-xi, B_lambda=-lambda/xi^2. The mixed differential
is -3 dxi/xi. The f-zero is at infinity, giving residue +3,
as required by Tr(xy)=3zw and both single-equation traces zero.
This checks the orientation using an existing control, not
an additional translated-quartic example.

The individual second-layer response is exactly the known
Hamiltonian formula in the source compatibility theorem.
Do not assume those terms vanish on arbitrary binary centers.
The two routes and the mixed pairing therefore refine the
interpretation of the known trace, rather than giving an
independent universal restriction.

## 5. Fixed carrier: retain all potential failure modes

For F_s=F_++sF_-, G_t=G_++tG_- the full-support locus away
from the axes has a fixed list of possible translated curves.
The necessary hyperbola condition uses nonzero Theta(1,1).
For the full locus the scalar st is constrained by the finite
set of multiplicity vectors, not by an assumption that each
hyperbola is a realization fiber. The support on the two axes
can change. Do not replace the actual flat equation family
by its set of translated components.

On K_c=F_+G_+-cF_-G_-, tau preserves the carrier and sends
rho=-F_+/F_- to -rho wherever the ratio is defined.
After normalization the two conjugate branch contributions
are thus related by tau, not by a spectral-negation map.
With coprime F parity parts (or the analogous hypothesis on G),
subtracting one fixed cycle from the normalized weighted Cartier
pushforward recovers the actual multiplicities. Each divisorial
branch can jump at only one nonzero parameter, so conjugate excesses
require distinct branches under that coprimality hypothesis.

The [crossed-pencil specialization](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil)
now gives generic residual support for a hypothetical sole-support
source. More generally, if generic support remains translated,
both cross-parity boundary gcds are nonconstant and cut out a
balanced subcycle. The
[cross-parity factorization](endpoint-framing-and-crossed-carrier.md#cross-parity-factors)
identifies the determinant governing the nested equations when
both gcds are present.

Removing the common divisor of the two terms defining \(K_c\)
gives a pencil of remaining carriers whose factors can still
recur with increased multiplicity at a special \(c\).
The normalization and conductor of the actual carrier still
have to account for the special fiber multiplicities.

## 6. Connections worth keeping available

* The relative Picard-zero chart and the crossed parameter
  pencils are both descriptions of actual-source incidence.
  The former has an exact relative conductor descent test;
  the latter gives a genuine carrier on which to ask a similar
  question for arbitrary equation parity parts. It is not known
  that the latter admits the same conductor algebra or common
  cusp quotient.
* The longitudinal missing-direction module and the framed
  extension class retain different information. The
  complementary module in the finite modification is not
  recovered just from the trace-free summand of the finite
  projection bundle.
* The two-surface cohomological extension problem and the
  two-route reciprocity problem are related through the
  relative trace, but the latter compares actual Cartier
  divisors on a carrier, so it can see residual movement
  that the former's scalar alone cannot.
* A balanced spectral class is necessary in the proved
  invariant scopes and is not sufficient for arbitrary
  embedded CI realization. Relative Picard-zero incidence
  explains why it is only the first of the descent equations.
* A positive strategy would construct a map from an actual
  two-equation source to a marked relative Picard-zero
  incidence, with the correct weighted divisor and a genuine
  descended mate section. The crossed-carrier strategy would
  instead control the branch distribution and residual
  multiplicities of the same equations. Keep both as
  possible routes; no reason has been established to discard
  either or rank them definitively.

## December 2 continuation

The follow-through now lives with the proof owners rather than in a
second copy of the investigation:

- [Full Chow fibers](../../arguments/torus/full_chow_scheme_fibers.md) and
  [CI recognition](../../arguments/torus/chow_fiber_ci_recognition.md)
  separate fixed support, fixed cycle and actual realization.
  [Fixed-cycle boundary representatives](../../arguments/torus/chow_source_parameter_geometry.md#deforming-to-an-invariant-boundary-and-preserving-the-coefficient)
  and the [mixed ACM/non-ACM example](../../arguments/torus/intrinsic_limits_linked_rao_defects.md#linked-rao-modules-and-fixed-chow-variation)
  distinguish the closure of one orbit from variation within the CI fiber.
- [Liftable translated splittings](../../arguments/torus/actual_ci_chow_deformation_geometry.md#the-fixed-chow-point-does-not-determine-liftable-translated-splittings)
  separate two actual sources over one Chow point.
- [Sign products, framed reflections, branch residues and the moving-root control](../../arguments/torus/crossed_endpoint_residue_geometry.md)
  track what the sign cross retains.
- [Twisted inversion and the generator-shear criterion](../../arguments/torus/inversion_twisted_crosses.md)
  give varying residual cycles in every type \((4r,4s)\) for \(2\le r<s\),
  with otherwise fixed translated part on the generic parameter open.

The [current proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md)
separates the refuted universal claim from source-specific vanishing
and the open question for sole support.

## 7. Review and preservation boundary

The [relative mate chart](relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
and the [generic residual support deduction](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil)
have the scopes of their linked proofs. The normal-first mixed residue
sign and local differential were independently reconstructed in the
scope of §4. The [ordered Čech-to-Koszul sign](endpoint-framing-and-crossed-carrier.md#4-simultaneous-equation-compatibility-and-pole-reduction)
was also independently checked. The moving-cut application of
Rosenlicht retains its qualification in the companion note. The
branch questions in §6 retain their source-specific scope.
