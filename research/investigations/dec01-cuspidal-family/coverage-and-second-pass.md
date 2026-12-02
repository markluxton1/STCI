# December 1 conversation coverage and second-pass synthesis

**Status:** preservation audit of the cuspidal-family discussion and its
endpoint-extension branch. The research lead requested a thorough account
because the importance of the various ideas is not yet clear. The purpose
of this index is to retain the alternatives, including ones that did not
give a new implication, rather than select one as the sole research agenda.
The five companion notes are mathematical reconstructions, not verbatim
transcripts. The calculations below are a further self-check, not the
independent review required by AGENTS.md.

Throughout, retain the entire weighted cycle of an actual proper
homogeneous CI unless otherwise indicated. Use [z:x:y:w]=[x0:x1:x2:x3],
A=xy, B=zw, q=A/B, H(A,B)=prod(A-q_i B)^{n_i},
m=sum n_i=ab/4, M_1=sum n_i q_i. The field is algebraically closed of
characteristic zero unless a cited owner explicitly extends the scope.

## 1. Navigation and conversation coverage

| Phenomenon or question | Where preserved | What it explains / what it does not |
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
| Ordinary versus framed Cech class; lifts to both surfaces | [Endpoint framing and crossed carrier, §2](endpoint-framing-and-crossed-carrier.md#2-ordinary-versus-framed-cech-classes) | Ordinary extension forgets constants; even framed ambient lifts exist automatically |
| Four coordinate-divisor filtrations, endpoint multiplication and double fibers | [Endpoint framing and crossed carrier, §3](endpoint-framing-and-crossed-carrier.md#3-endomorphism-lattices-and-the-commuting-trace-square), and §3 below | The ratio of two equal-colength ideals recovers the endomorphism, not its trace from the unmarked defect |
| Two doubled endpoint planes, common thickened center, source jets | [Endpoint extension and reassessment, §3](endpoint-extension-and-reassessment.md#3-simultaneous-endpoint-restrictions-and-their-limitation) | The actual embedded equations matter on the overlap, even though the CI itself misses it |
| Naturality of trace, infinitesimal line-bundle norm, Koszul generalized fraction | [Endpoint framing and crossed carrier, §§3–4](endpoint-framing-and-crossed-carrier.md#4-simultaneous-equation-compatibility-and-pole-reduction) | A single extension-class comparison; the translated-support Jacobian identity reduces pole orders |
| Varying the cut on an actual curve and Rosenlicht regularity | [Endpoint extension and reassessment, §4](endpoint-extension-and-reassessment.md#4-moving-a-cut-detects-residual-variation-not-the-absolute-period) | Differential detects some residual variation; singularities and constant spectral residuals can conceal it |
| Varying the mate on a fixed carrier curve, generalized Jacobian with modulus | [Endpoint framing and crossed carrier, §5](endpoint-framing-and-crossed-carrier.md#5-carrier-reciprocity-and-mixed-boundary-residue) | Boundary jet functional for a difference of divisor traces, not the absolute zero |
| Binary reference pair and two routes; mixed Parshin boundary term | Same §5, and §4 below | Interaction of first normal jets; individual contributions can use second layers |
| Individual versus mixed traces; Hamiltonian response and exceptional centers | [Endpoint framing and crossed carrier, §6](endpoint-framing-and-crossed-carrier.md#6-what-the-second-layer-theorem-already-settles) | Existing arbitrary-center flexibility prevents a first/second-jet-only proof |
| Applying the intrinsic involution to just one equation | Same §6 | Crossed intersection flips the first-jet symplectic residue; only entire translated cycles admit its moment interpretation |
| Independent parity pencils, hyperbola locus and fixed carrier | [Endpoint framing and crossed carrier, §7](endpoint-framing-and-crossed-carrier.md#7-independent-parity-pencils-and-the-fixed-carrier) | Retains the two actual equations and all possible component multiplicities |
| Normalization branch excess and conductor of the fixed carrier | Same §8 and §5 below | A meaningful conditional branch-allocation problem, not a universal branch-count theorem |
| Relative conductor algebra and generalized Picard-zero realization scheme | [Relative conductor realization audit, §§2–4](relative-conductor-realization-audit.md#2-one-conductor-algebra-over-the-whole-parameter-line) | A concrete positive result for the normalized invariant carrier chart, including base change |
| Ramification from relative conductor, persistent canonical differential | [Relative conductor realization audit, §§5–6](relative-conductor-realization-audit.md#5-ramification-derived-from-the-conductor-rather-than-guessed) | The cubic and quadratic fibers have a common descent explanation; common differential is -dq |
| Reference-cut speculation and its stopping decision | [Endpoint extension and reassessment, §5](endpoint-extension-and-reassessment.md#5-decision-at-the-end-of-the-first-pass-park-the-speculative-reference-cut-route) | No independent vanishing reference was constructed; this does not close the broader cusp, moduli or crossed-source geometry |

The last two rows of positive relative geometry and the crossed-source
construction are complementary, not competing claims to have solved UM1.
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

For the four ambient hyperplanes H_i, the reduced orders on each
normalized translated quartic are:

| Hyperplane | p_0 | p_infty |
|---|---:|---:|
| H_0 | 0 | 4 |
| H_1 | 1 | 3 |
| H_2 | 3 | 1 |
| H_3 | 4 | 0 |

All four come from O(1), but their embedded Cartier divisors on
the actual CI need not agree even when their reduced orders agree.
In particular H_1+H_2 and H_0+H_3 restrict to the same divisor
on each reduced normalization; the meromorphic ratio q on Z
compares the two actual Cartier divisors. At p_0 the family of
local ideals (x^i y^j w^ell) has reduced order i+3j+4ell and actual
quotients A_local/(F,G,x^i y^j w^ell). At the opposite endpoint
use w=1 and reverse the weights. These quotients are governed by
the same homogeneous F,G, not by arbitrary independent local
choices. The corresponding lengths are the orders times m, but
the quotient structures and multiplication operators need not agree.

This is the local version of the endomorphism account. There are
two distinct obstructions:

* Does q lie in the actual endpoint ring? Equivalently the
  product-coordinate lattice equals the base-coordinate lattice.
* Can q be split into a difference of functions extending over
  opposite endpoint charts? The obstruction is the ordinary
  Cech class; retaining both trivializations gives its framed lift.

The first does not determine the second, and neither unframed
quantity can remember a spectral origin. The relative trace
naturality gives the chain
\[
 xy\longmapsto \delta_Z(xy)=\gamma_q
 \longmapsto 4M_1[1/(zw)].
\]
Multiplication by J_xy and the two CI connecting maps give the
top local-cohomology fraction in the companion note. Reduction
of its pole order gives 2[J_zw/(zwFG)] and then the scalar
2 Res_{f,g}(ps-p'r)=4M_1. These two paths are compatible
through Serre trace, not an identification of all intervening
cohomology spaces or Picard functors.

The infinitesimal rigidified Picard group on the longitudinal
base (two reduced endpoints, ordinary group G_m) has additive
tangent coordinate; the spectral generalized Jacobian with
modulus 2 infinity is itself G_a. Their first-order numerical
comparison must not be promoted to a group isomorphism.
The ordinary endpoint extension class can be nonzero even
on a balanced actual CI, and on a hypothetical sole-support
CI it is supported in the nonreduced information.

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
The local normal computation in the companion then eliminates
second jets of the mixed term. This check is still self-review.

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
If a branch contributes a jump at a nonzero parameter, it
cannot contribute another jump at the opposite parameter.
A nonconstant residue of rho on a divisorial branch over
C_i cannot give cancellation at any single scalar parameter.
With coprime F parity parts, the actual multiplicities are
obtained by subtracting the same fixed cycle from the
normalized weighted Cartier pushforward. Both generic
multiplicities and special excesses must be retained.

A useful bounded refinement of the outstanding generic-drop
question is available without classifying K_c. It uses only
proper complete-intersection specialization (the Koszul flatness
criterion) and the fact that the entire original translated support
misses L. Suppose the original pair has sole support and the generic
member of st=1 still has sole support with multiplicity m.
Compactify that hyperbola by s in P^1 and use near s=0 the
pair
\[
 F_++sF_-,\qquad sG_++G_-.
\]
If F_+ and G_- were coprime, the central pair would be proper;
the two equations would give a flat projective family of CIs
near zero. The generic cycle is m[C], so the special support
would be contained in C (flatness excludes vertical components),
with the same degree. But the central pair meets L, because
G_- vanishes identically there and F_+ has positive binary
degree. This is impossible. The same argument at s=infty
uses F_-,G_+. Thus the no-drop alternative forces both
cross-parity gcds to be nontrivial. Equivalently coprimality
of either boundary pair is a sufficient generic-drop condition.
This is a self-checked conditional observation from the
existing family, not a general exclusion. Its natural owners
if independently reviewed are the crossed-carrier note and
the [existing parity homotopy](../../arguments/torus/sign_source_controls.md).
The flatness input is the same regular-sequence/fiberwise
properness criterion used in
[crossed endpoint plane filtrations](../../arguments/torus/chow_endpoint_plane_filtrations.md).

There is another way to see the geometric issue: removing the
gcd of F_+G_+ and F_-G_- from K_c gives the moving part of the
pencil of carriers. The gcd may meet the residual pencil at a
special c, and its factors can recur with increased multiplicity.
Consequently this removal is not, by itself, proof that K_1
has a component with a nonconstant rho. The case of nontrivial
cross-parity gcds and special carrier factorization remains
open. Likewise distinct branch excesses do not alone show
that the conductor disallows the two fibers. Both are concrete
questions about the original equation pair, rather than
generic statements about arbitrary normalizations.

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

## 7. Review and preservation boundary

This second pass preserves the topics and mathematical decisions
from the available December 1 notes and the complete visible
endpoint-extension/crossed-carrier branch, including ideas whose
importance is unresolved. It is not a full literal transcript of
all past chats. There is no new unconditional UM1 coverage.
The relative conductor audit, generalized fractions, mixed
residue conventions and the crossed-carrier conditional statements
remain subject to independent review. The sufficient generic-drop
condition in §5 is an additional elementary specialization
check, not an independently reviewed result. Repository-local
structural and mathematical checks have not been run here.
No established result owner, research priority, or PR status
has been changed by this preservation pass.
