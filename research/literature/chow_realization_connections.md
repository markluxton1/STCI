# Literature connections that change the Chow realization question

**Scope.** Focused discovery review begun November 26, 2026, with the
connected source/Chow reassessment on November 30, for the
characteristic-zero translated rational quartic. Sources were searched
by the actual questions and followed into accessible primary texts.
The linked proof owners state the independent review scope of each transfer.
Unreviewed applications remain provisional; established external theorems
retain their stated hypotheses.
No claim of an exhaustive STCI search, novelty, or unrestricted obstruction.
Use the [cycle-first account](../arguments/torus/transverse_coefficient_realization_synthesis.md)
and [Chow framework](../frameworks/chow-realization/index.md) for the
current realization problem.

## Character incidence is an existing wonderful-model problem

De Concini–Gaiffi, [Projective Wonderful Models for Toric Arrangements](https://arxiv.org/abs/1608.08746),
Theorems 7.1, 2.1 and 2.2 (checked arXiv pp. 4, 13–14), construct a
smooth projective toric refinement for a finite arrangement of torus
layers over \(\mathbf C\); the closures and boundary strata form a clean
arrangement. The wonderful blowups associated to a building set have
a simple normal-crossings boundary with incidence described by nested
sets. This is stronger than a general suggestion to use Li's theorem:
the toric refinement ensures the hypotheses for the character layers.

Apply this to \(T^m\), using the four characters \(q,\eta,u=\eta/q,
\alpha=(q\eta)^{-1}\) on each marking. Equality in any pencil and the
nonidentically true triple-concurrence equations from the
[marked account](../arguments/torus/marked_chow_configuration_boundary.md#4-base-discriminants-incidence-contact-and-collisions)
are character equalities, hence finite unions of smooth connected
cosets of subtori over \(\mathbf C\). Intersections require saturation of
the generated character lattice and all compatible torsion components;
the two solutions of \(u,\alpha\) with determinant two illustrate why
a rational hyperplane arrangement alone misses information. A
wonderful model of the complement of these base discriminants exists.
It does not have to be invented.

A useful next comparison is between two arrangements: the base
arrangement in \(T^m\), and the total one in \(T^m\times T\), obtained
by pulling back the base layers and adding \(\chi(s)=\chi(s_i)\) for
each character and label. The absolute wonderful models do not supply
flatness or a compatible relative forgetful model; graph closure gives
a proper comparison whose fibers still require analysis. Endpoint
rank-drop strata are not all character layers, so clean intersection
or a KSBA interpretation of their union is not established.

For a fixed constant-field pencil complement, the connection to tropical
support is precise: [Sturmfels–Tevelev, Elimination Theory for Tropical
Varieties](https://bpb-us-e2.wpmucdn.com/websites.umass.edu/dist/7/12783/files/2025/08/elim.pdf),
Theorem 2.6 (Hacking–Keel–Tevelev), and [Cueto, Implicitization of surfaces
via geometric tropicalization](https://arxiv.org/abs/1105.0509), Theorem 2.4,
recover support from cones of intersecting SNC boundary divisors, embedded
by their orders on the probe characters and deleted-binomial units. Apply
this after a proper SNC toric/wonderful compactification, retaining both
torsion points of the index-two diagonal intersection. This interprets
the existing intrinsic fiber support geometrically; it does not prove
the relative valued-coefficient contact-depth statement. [Yu–Yuster](https://arxiv.org/abs/math/0611579)
concerns tropical linear spaces: the independently checked [four-pencil circuit criterion](../arguments/torus/four_pencil_circuit_fiber_criterion.md)
uses an additional direct argument for multiplicative lifting and residue-branch
compatibility in residue characteristic different from two.
The [Wang lecture](https://www.ias.edu/video/chow-quotients-toric-and-schubert-varieties-c-actions)
also suggests a matroid-Schubert/wonderful Chow-quotient comparison, but a
primary theorem with matching compactification conventions remains unchecked.

Moci's [Wonderful models for toric arrangements](https://arxiv.org/abs/0912.5461)
provides the preceding nested-set construction; the projective version
above is the appropriate boundary input. Schaffler–Tevelev
[arXiv:2010.03519](https://arxiv.org/abs/2010.03519), already used in the
[forgetful account](../arguments/torus/marked_arrangement_forgetful_geometry.md),
is the complementary precedent for recovering configurations from
compatible forgetful maps. Neither gives an embedded CI family.

## Multigraded incidence and the limit of projection reconstruction

Osserman–Trager, [Multigraded Cayley–Chow forms](https://arxiv.org/abs/1708.03335),
Theorem 1.1 and Remark 1.2 (arXiv pp. 2–3), treat an irreducible
\(r\)-dimensional variety in \(\prod_{j=1}^k\mathbf P^{n_j}\), not a
product with a whole unused projective factor. For incidence with
products of linear subspaces of codimensions \(\beta_j\), summing
to \(r+1\), the incidence hypersurface determines the variety iff
\(\dim p_I(X)\ge\sum_{i\in I}\beta_i\) for every proper nonempty
subset \(I\). In particular \(k\le r+1\) is required; in characteristic
zero the incidence multiplicity is one under the theorem's conditions.

Our graphs in \((\mathbf P^1)^3\) illustrate the failure of a *single*
multigraded Chow form to recover a general three-factor curve: two
point conditions omit a coordinate. For a graph in two factors with
both projections nonconstant, the theorem applies. This distinguishes
the paired projection equations from a single faithful coordinate.
The theorem is about unrestricted subvarieties, not a nonreconstruction
result for our special graph locus. Use the existing monomial transition
identities to ask when compatible two-factor incidences recover the
*same pairing* of components, with the full Chow form as a control.
No new calculation of spectral moments is required. This is the
precise dimension issue behind the
[product models](../arguments/torus/transverse_chow_product_models.md).

Pratt–Sodomaco–Sturmfels, [Multigraded Hurwitz forms](https://arxiv.org/abs/2602.19563),
Theorems 3.4 and 4.1 (checked p. 11), offer the corresponding
multigraded transversality/discriminant invariants. The generic-CI
degree formula uses generic multihomogeneous equations; our
constrained graphs and repeated schemes are not generic CI models
in these products. Use it as a comparison for the projected
discriminant on the appropriate irreducible, generically transverse
model, not a general obstruction to our realization problem.

## The actual source parameter space

Benoist, [On the birational geometry of the parameter space for
codimension 2 complete intersections](https://arxiv.org/abs/1212.4862)
(v2, January 2026, Introduction, Theorems 0.6 and 0.8,
Corollary 0.10 and §0.3, checked pp. 1–4), works over an algebraically
closed field. The proper-CI locus is an open subset of the
degree-labeled projective bundle in unequal degrees (or a
Grassmannian in equal degrees). The first contraction of the
unequal-degree ambient parameter space has an explicit common-factor
locus. The full MMP statements are confined to the indicated
degenerate cases (not general \(N=3,a,b\ge2\)). In the binary
homogeneous punctual case \(a<b\) complete curves of proper CI ideals
exist. The multigraded Hilbert compactification retains all graded Hilbert pieces and
gives a useful model of movement even with constant support.

**Current-source update, November 30.** That article is explicitly
superseded by Benoist's [*The resultant divisor is negative*](https://arxiv.org/abs/2601.11474)
(January 2026). Theorems 1.1 and 6.1 give a projective compactification
with codimension-two boundary and a covering by projective curves for
the binary coprime locus in every unequal type. This does not classify
the \(\mathbf P^3\) CI-to-Chow map; §1.6 retains the higher-dimensional
MMP questions. The elementary source quotient and resultant arguments
used here were independently checked without assuming that general MMP.

This directly strengthens our way of thinking about the
[plane-generator bundles](../arguments/torus/plane_pencil_equation_bundles.md):
the map to a moduli space of ideals is different from a global frame
of generators. The binary control has constant support but moving
ideals, and cannot be obtained by a nonconstant complete curve in
the ordered product of polynomial projective spaces avoiding the
ample resultant divisor. The degree-adapted quotient is crucial.

The [equal-degree Chow fiber comparison](../arguments/torus/chow_source_parameter_geometry.md#source-parameter-space-and-equal-degree-chow-fibers)
shows that a nonconstant complete fixed-cycle family of equal-degree
pencils must leave the proper-pencil locus. Tracking the two generator
lines and the resultant base ideal in unequal degrees gives a numerical
condition on complete source curves. Compare these
spaces with the existing
[common-quadric resultant graph](../arguments/equations/common_quadric_resultant_blowup.md);
Benoist's birational contractions are not automatically that graph.

The [binary substitution transfer](../arguments/torus/chow_source_parameter_geometry.md#complete-curves-in-unequal-degree-translated-cycle-fibers)
now supplies complete unequal-degree source curves over actual translated
cycles. The larger plane-pencil completion and descent questions remain
open because these families need not have trivial generator bundles.

A bounded useful next question is whether a known moving punctual
family in Benoist's model can be completed to the required full
plane-CI family with the endpoint piece, and what the degrees of
its minimal-generator lines then are. Use the actual non-invariant
quartic pair as a comparison; do not infer a global realization
from the punctual family alone. The problem is source descent,
not another classification of all local complete intersections.

## Embedded schemes over a fixed cycle

For the distinct question of the scheme fiber of the full cycle map, see
the [generic-ideal and Quot classification](../arguments/torus/full_chow_scheme_fibers.md).
Ricolfi, [The DT/PT correspondence for smooth curves, Theorem 2
(arXiv v2)](https://arxiv.org/html/1708.07812v2), identifies over
\(\mathbf C\) the Hilbert--Chow fiber above a smooth reduced curve with
the Quot scheme of its ideal, using Rydh's relative Chow functor. This
upgrades the elementary classification of geometric points to a theorem
about the fiber scheme in that smooth-support case; repeated or singular
cycles are outside this transfer. Bayer--Eisenbud,
[Ribbons and their canonical embeddings, Theorem 1.8](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf),
supplies the conormal-surjection interpretation of embedded ribbons.
Together with the fixed quartic's balanced conormal bundle it gives the
explicit spaces of all pure doubles in the linked proof. Neither input
classifies global homogeneous CI realizations of repeated cycles.

## Enriching Chow with a limiting discriminant

Sturmfels, [The Hurwitz Form of a Projective Variety](https://arxiv.org/abs/1410.6703),
§3 Proposition 3.4 (checked p. 7) recalls Katz's explicit calculation
for a generic pencil of plane curves \(f^n+\epsilon g\): the limiting
dual is \(n[f^\vee]\) together with the dual lines of the
\(f=g=0\) base points, each with weight \(n-1\), under the genericity
conditions. Even the fixed special scheme \(f^n=0\) does not determine
this limit. The original Katz paper
[Tangents to a Multiple Plane Curve](https://msp.org/pjm/1986/124-2/pjm-v124-n2-p05-s.pdf)
is accessible; §1 Proposition 1.2 states the smoothness,
transversality and generic dual hypotheses. Esteves–Medeiros–Sousa,
[Limits of dual curves via foliations](https://arxiv.org/abs/1909.08647),
extend ramification limits to plane Zeuthen families of higher type;
the publisher's displayed Corollary 6.2 gives the first-order
formula when the first perturbation is coprime to every multiple
component. The arXiv PDF was unavailable in this session; do not
claim verification of its full proof.

There is a particularly relevant source-side formula:
Busé–Nonkané, [Discriminants of complete intersection space curves](https://arxiv.org/abs/1702.01694),
Theorem 1 and Corollary 2, checked pp. 2–3. For two homogeneous
forms \(F,G\) with degree sum at least three, their universal
identity factors a resultant involving two Jacobian minors into
the discriminant of the pair, a directional derivative resultant,
and the discriminant of a plane section. It holds over arbitrary
commutative coefficient rings. In the current problem the same
minors already appear in the spectral–Jacobian and endpoint
residue arguments. This gives an actual source formula relating
global singularity and sectional degeneration rather than a
cycle-only differential test. At a singular or thick special fiber
both sides may vanish: use a smoothing parameter and valuations,
not division by specialized zero factors.

For reduced arrangements the normalization trace/discriminant
comparison in the [endpoint different](../arguments/torus/chow_endpoint_different.md)
already detects endpoint lengths. Do not count that budget as
a new obstruction. Also do not apply Sturmfels §4 equation (7)
literally with maximal-ideal multiplicity at the shared tangent
endpoints: a line tangent to a conic, smoothed to a cubic, gives
degrees \(2+2=4\) under that reading rather than the expected
six. The ordinary multiplicity-two description is insufficient
for a tacnode. Use the full different/ramification length or the
precise plane class formula; the discrepancy must be resolved
before using the reduced-limit formula in our high-contact case.

For a nonreduced actual pair, investigate the normalized first
nonzero coefficient of the hyperplane-section discriminant
under an explicit smoothing of the same homogeneous pair.
Use a known repeated translated-cycle control and compare two
smoothing directions, retaining the actual Jacobian and
projection corrections. Generic projection of a space curve to
a plane introduces additional nodes, so Katz's plane formula
does not simply apply to the projected cycle. The source-sensitive
question is which divisors are forced by the actual equation
ideal or its permitted deformations, versus which depend on
the arbitrary smoothing. Stop if the result merely recovers
the known endpoint index or arbitrary perturbation data.
This may supply a useful enriched Chow boundary without assuming
that the ordinary Chow form remembers a thick scheme.

## The Capelli lead and a rigorous limit on the substitute

Méo, [Chow forms and complete intersections in the projective space](https://doi.org/10.1016/j.bulsci.2024.103505),
Theorem 2 in §4.2, is the closest title to the desired direct
CI criterion. The accessible publisher preview states a rank-one
Hermitian condition on operators obtained from applying Capelli
derivatives and conjugate derivatives to \(\log|f_Z|\), in the
complex setting, for an irreducible algebraic cycle. The full
text was not accessible; searches for an arXiv/author preprint
did not locate one. In particular it remains unverified how the
article defines a complete intersection, handles singular points
of the Chow divisor, treats multiplicity, or obtains global
homogeneous equations. Do not apply the displayed condition to
\(m[C]\) or infer a proof of STCI.

An accessible algebraic comparison is Kohn,
[Coisotropic Hypersurfaces in Grassmannians](https://arxiv.org/abs/1607.05932),
Theorem 14 and §5 (checked pp. 9–13), giving the GKZ rank-one
conormal characterization of associated hypersurfaces of
irreducible projective varieties and reconstruction of the
underlying variety. This first-order rank-one condition on the
smooth locus is automatic for the Chow hypersurface of *any*
irreducible curve, including \(C\) itself. It cannot distinguish
CI realizability among the already known Chow forms. For a
power \(R_C^m\) the ordinary gradient vanishes along the support
for \(m>1\); taking the squarefree part restores the old test,
not the lost thick structure. Méo's Hermitian current condition
is different; a connection between the two requires reading
the actual proof, not identifying them by the words rank one.
This is a productive negative filter on the proposed search.

Ross, [The Hilbert-Chow morphism and the incidence divisor](https://arxiv.org/abs/1009.5898),
Theorem 1.1 (checked p. 2), constructs an incidence Cartier
divisor on the closure of the disjoint locus for complementary
cycle dimensions summing to ambient dimension minus one; it is
effective on component products with properly intersecting
universal cycles, and the associated determinant line descends
from Hilbert data. For curves and lines in \(\mathbf P^3\) this
is the incidence line already used by the Chow resultant. This
explains why a determinant known to descend in this way cannot
distinguish two Hilbert lifts with the same cycle. The relevant
new discriminant/generator comparison must retain information
*not* descending to that incidence line. This is a distinction
between functorial constructions, not a general claim that no
cycle-only realizability criterion exists.

## Gelfand–MacPherson, CGK and the loss of projection data

November 29 follow-up. [Kapranov, Chow quotients of Grassmannians I](https://arxiv.org/abs/alg-geom/9210002), Theorems 1.6.6 and 2.2.4, gives coordinate deletion/contraction morphisms and the Gelfand–MacPherson Chow-quotient isomorphism. [Giansiracusa–Wu, Chow quotients of Grassmannians by diagonal subtori](https://arxiv.org/abs/1909.13333) (published 2022, DOI 10.1017/9781108877831.010), Theorems 1.2 and 1.3, extends both to block-diagonal tori, using subdivisions for the former and a Thaddeus-style common matrix-space argument for the latter. Thus an alternative proof of classical Gelfand–MacPherson already exists. Their §6, Question 6.2 and Lemma 6.3, compares Borel transfer for Chow quotients, and records Krashen's question. See the [application and nonextension theorem](../arguments/torus/chow_projection_collision_transfer.md) for the precise scope, proof and its implications for our spectral projection.

[Chen–Gibney–Krashen, Pointed trees of projective spaces](https://arxiv.org/abs/math/0505296) compactifies distinct affine points modulo translation and homothety by \(T_{d,m}\), identified with the deepest fixed-point collision fiber of a smooth \(d\)-fold's FM space. [Gallardo–Giansiracusa, Modular interpretation of a non-reductive Chow quotient](https://arxiv.org/abs/1509.03608), proves its identification with the **normalization** of a nonreductive Chow quotient of \((\mathbf P^d)^m\). This does not identify it with the block-torus Grassmannian quotient. The forgetful morphism of Giansiracusa–Wu furnishes the counterexample to extending the natural birational comparison for \(d\ge2,m\ge d+3\): distinct collinear configurations are already interior points of \(T_{d,m}\), but forgetting the affine framing can distinguish different transverse approaches to such configurations. The argument was independently reconstructed in the November 30 integration. Searches did not locate an existing resolution of this exact question; priority is not established.

A positive replacement for the natural isomorphism is proved in the [comparison note](../arguments/torus/chow_projection_collision_transfer.md#a-positive-replacement-a-birational-contraction-to-cgk): the block-torus quotient admits a proper birational morphism to CGK. Kapranov Theorem 0.4.3 supplies the Chow-to-GIT map; an explicit linearization identifies its GIT quotient with the projectivized affine difference space. Combining block deletion with these maps gives the CGK all-subsets shape graph. The primary theorem statements and the application were independently checked; publication priority remains unestablished.

The contraction thus interprets the block-torus quotient as retaining
degeneration data beyond CGK screens. Likewise full-point FM blowups do not
record collisions of spectral projections at distinct full marks; on that
open the smooth spectral projection instead pulls back the target diagonal
blowups by flat base change. These comparisons concern what forgetful maps
remember, without identifying either compactification with actual CI structures.

Related later work: [Gallardo–González-Anaya–Gonzalez, Polymatroids and moduli of points in flags](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/polymatroids-and-moduli-of-points-in-flags/8C2B44A19C4D966B2A4D76869EF3457F) (Forum Math. Sigma 14 (2026), e77; use the [article](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/polymatroids-and-moduli-of-points-in-flags/8C2B44A19C4D966B2A4D76869EF3457F) for the authoritative record), Theorem 1.1, constructs flag configuration compactifications via wonderful/weighted FM methods. This is potentially relevant to joint source/projection geometry, but its affine-flag problem has not been identified with our projected-collision arrangement. [Higher-Dimensional Losev–Manin Spaces and Their Geometry](https://doi.org/10.1093/imrn/rnaf347) (2025) provides normalized toric Chow models for a weighted CGK variant. Neither cited result supplies the unweighted block-torus comparison in §6 as stated. Before importing a new compactification, identify exactly which source and projected diagonals it records.

## Sparse elimination and fixed-degree spectral images

The [Newton-defect calculation](../arguments/torus/toric_residue_newton_defect.md)
makes presentation dependence explicit. The
[cuspidal period comparison](cuspidal_periods_relative_classes.md)
identifies an independently supplied divisor disjoint from the cusp as
a possible geometric input. On the resolved conic pencil, the supported
relative Koszul class already reduces to the marked additive moment.

[D’Andrea–Jeronimo, Rational formulas for traces in zero-dimensional
algebras](https://arxiv.org/abs/math/0503721), §2, obtains multiplication
traces from generalized Chow forms in characteristic zero, including
nonreduced algebras; a rational denominator must be a nonzerodivisor.
[D’Andrea–Sombra, A Poisson formula for the sparse resultant](https://arxiv.org/abs/1310.6617),
Theorems 1.1 and 1.4, supplies product and hidden-variable formulas with
multiplicities and directional boundary factors. These inputs frame the
[fixed-degree spectral tests](../arguments/torus/spectral_closure_degree_tests.md),
but do not supply containment of arbitrary CI spectra in invariant images.
The explicit slice argument must retain the degree-four quotient and
distinguish its weighted spectral polynomial from a raw resultant power.

An independently checked interpretation of the displayed mate formulas is
their decrement semigroup \(\langle2,3\rangle\).
For the cubic carrier, the allowed \(2i+3j\) fill every coefficient position
except decrement one, explaining depression and the independent realization
of the other coefficients in degrees \((3,4k)\). For \((4,b)\), each term
has degree at most \(b-2i-3j\), so the same gap explains depression, while
the common linear factor \(L\) imposes further higher-coefficient
compatibility. Thus cubic spectral surjectivity and quartic spectral
relations describe different invariant source images; neither alone
establishes the first-moment condition for arbitrary actual CI sources.

## Norm families, repeated Chow factors and actual spectral modules

[Baranovsky, Norm functors and effective zero cycles](https://arxiv.org/pdf/0902.4763),
§2.2, §3.1 Lemma 3 and Proposition 4, identifies determinant norms and
all-function traces in characteristic zero, compatibly with base change.
For a finite locally free algebra, the identity
\(N(1+\varepsilon f)=1+\varepsilon\operatorname{Tr}(f)\) holds over dual
numbers. His §3.1 Example (2), p. 8, also gives the canonical cotangent
space \(T^*_{n[P]}\operatorname{Sym}^n(S)=\mathfrak m_P/\mathfrak m_P^{n+1}\).
For our smooth residual-Chow-factor surface this has dimension
\(n(n+3)/2\), while the small diagonal has tangent dimension two;
the spectral symmetric power has tangent dimension \(n\).
These are configuration-space statements, not a determination of the
image of the actual CI-source differential.

On a finite-flat rank-\(m\) actual endpoint family with multiplication operator
\(T_q\), the spectral norm is \(\det(AI-BT_q)\), so the normalized
first moment is \(\operatorname{Tr}(T_q)\) and its derivative is
\(\operatorname{Tr}(dT_q)\). Reduction of a central fiber cannot precede
this derivative: over \(k[\varepsilon]/(\varepsilon^2)\), the algebra
\(k[\varepsilon,x]/(\varepsilon^2,x^2-\varepsilon x)\) has
\(\operatorname{Tr}(q_0+x)=2q_0+\varepsilon\), although the central
nilpotent \(x\) has trace zero. This is a family-level refinement of
the pointwise trace formulas above. It supplies a way to evaluate a
source differential, rather than a vanishing theorem. The
[actual source-differential comparison](../arguments/torus/actual_ci_chow_deformation_geometry.md)
tests this embedded variation at a fixed Chow cycle. The
[source-fiber geometry](../arguments/torus/chow_source_parameter_geometry.md)
also distinguishes equal-degree affine fibers from complete unequal-degree
families; neither fiber geometry alone determines the moment derivative.

For the endpoint application, [Chaudouard–Laumon, Un théorème du support
pour la fibration de Hitchin](https://www.numdam.org/article/AIF_2016__66_2_711_0.pdf),
§3, pp. 713–714, Theorem 3.1, states spectral correspondence also for
nonreduced spectral curves. Its rank-one convention is equality of
generic module **lengths** with the spectral structure sheaf, not generic
freeness. Thus the [actual endpoint module](../arguments/torus/opposite_endpoint_moment_compatibility.md)
can retain the full cycle weights even when multiplication by the spectral
coordinate is noncyclic. This comparison explains why replacing it by its
generated slope algebra loses multiplicities; it supplies neither the
depressed source relation nor the proportional-length or uniform finite-flat
source inputs considered there.

## Flat support closure is not simultaneous normalization

Kollár, [Simultaneous normalization and algebra husks](https://arxiv.org/pdf/0910.1076),
Definition 11, Theorem 12 and Remark 17, makes generic reducedness of the
fibers essential to the simultaneous-normalization comparison. When two
full paired factors merge, the flat closure of generic reduced support
can have a generically nonreduced special fiber. The disjoint marked
branches then have duplicate sheets over one component, so their special
map is not its normalization. The theorem does not remove that defect.

The useful retained object is the actual branch map. In the
[quartic collision control](../arguments/torus/relative_chow_collision_control.md#the-branch-map-explains-the-correction-locally),
its cokernel is \(R'/(\eta)\); the Tor kernel on specialization is exactly
the new nilpotent line. This uses the ordinary
[Tor exact sequence](https://stacks.math.columbia.edu/tag/00M0).
The same layer restores the missing spectral weight in the actual
determinant, whose Fitting presentation
[commutes with base change](https://stacks.math.columbia.edu/tag/07Z6).
A spectral collision between distinct full paired supports need not
produce this generic nilpotent layer; forgetting spectral multiplicities
is a separate loss of information.

The [relative first-jet theorem](../arguments/torus/relative_chow_source_jets.md)
then gives a stronger comparison than generic flatness alone:
the sign-invariant support quotient's first projection-normal layer
commutes with arbitrary coefficient base change. This elementary parity
argument is proved at its owner; it does not follow from a
simultaneous-normalization theorem and supplies no higher-normal-order
base-change assertion.

## Poisson Hilbert geometry and retained boundary ideals

Bottacin, [Poisson structures on Hilbert schemes of points of a surface
and integrable systems](https://www.math.unipd.it/users/~bottacin/papers/hilbert.pdf),
Proposition 3.1 and Lemma 3.2, constructs the Hilbert Poisson structure and
identifies its anchor kernel with
\(\operatorname{Hom}(I_Z,\operatorname{Tor}_1(\mathcal O_Z,\mathcal O_D))\)
for the anticanonical degeneracy divisor \(D\). His §4 takes
\(D=3L_\infty\) on \(\mathbf P^2\), inducing the usual \(dx\wedge dy\)
on the affine plane. This gives a compactification of the actual symplectic
surface in the [Hilbert formulation](../arguments/torus/chow_hilbert_symplectic_form.md),
without replacing it by an unrelated projective symplectic surface.

Matviichuk--Pym--Schedler, [Holonomic Poisson geometry of Hilbert
schemes](https://arxiv.org/pdf/2212.14763), §2.2, Lemma 2.2, Theorem 3.2
and Corollary 3.4, retains the boundary object
\(\mathcal O_Z\otimes^{\mathbf L}\mathcal O_D\), equivalently the
restricted ideal with its appropriate marking. Connected components of the
corresponding equivalence classes are symplectic leaves. Ordinary boundary
intersection can lose this information. Their groupoid statement permits
nonreduced \(D\); the later reduced-divisor deformation theorems cannot
be applied to \(3L_\infty\).

For the original finite projection family contained in \(\mathbf A^2\),
the support is disjoint from \(D=3L_\infty\), so
\(\mathcal O_Z\otimes^{\mathbf L}\mathcal O_D=0\). This boundary invariant
supplies no additional constraint on that interior family. It can retain
new information only after a specified compactification or degeneration
meets \(D\), followed by comparison with the actual source and intrinsic
endpoint data.

For an actual plane section, its Koszul presentation restricts to this
boundary object. Thus the literature supplies a concrete comparison
retaining ideal maps and Tor, rather than another scalar intersection
length. It does not identify the anticanonical boundary with our two
intrinsic endpoints, prove that their correction modules are the same,
or make a family in a symplectic leaf isotropic. Using it requires a
specified plane-family boundary and its actual restricted equations.
The primary statements and the triple-line scope were checked directly;
this application is a proposed source comparison. Universal first-moment
vanishing fails by [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md).

The [connected synthesis](../arguments/torus/chow_source_compatibility_synthesis.md)
combines this input with the reviewed first-jet and extension statements.
Baranovsky's norm construction and the spectral Fitting presentation make
weights compatible with collision. The generalized-Jacobian modulus keeps
the boundary trivialization that ordinary principality forgets. None of
these transfers forces the distinguished coefficient to vanish by itself.

## Full support and actual marked jets

The focused [full-support literature and repository review](full_support_compatibility_review.md)
connects complete remainder equations, residual approximation and Poisson
boundary geometry to two source-compatibility calculations. It proves
that auxiliary support cofactors can be removed by an affine-bundle
comparison and identifies an exact Hassanzadeh--Naéliton complex for
the actual sequence \((D,F,G)\), even though the natural enlarged ideal
fails the CM hypothesis of the stronger residual-duality application.
The [explicit marked-complex continuation](../arguments/torus/marked_residual_complex_comparison.md)
constructs the natural support homotopy and the central Tor comparison.
Its central multiplier kills the target socle automatically. The
actual mixed cofactor correction has nonzero residue on [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md).

The [residual-plane comparison](../arguments/torus/residual_plane_poisson_boundary.md)
specifies the anticanonical divisor and actual endpoint length split.
A reviewed plane-CI family with constant derived boundary data still has
nonzero paired form and paired-scaling contraction. The geometric route
therefore needs the coupling through the same global equations across
the whole plane pencil. The focused review records the provenance of
then-parallel work on smaller generator degrees and marked vanishing. The
[current proof boundary](../arguments/torus/universal_first_moment_proof_boundary.md)
records the integrated coverage.

## Cohomology under the full degeneration

Conca–Varbaro, [*Square-free Gröbner degenerations*](https://arxiv.org/pdf/1805.11923),
Proposition 2.4, the proof of Theorem 1.3 and Remark 2.6, give a
relevant stronger base-change mechanism. For their flat graded family
over the parameter DVR, cohomological fullness of the **full special
coordinate algebra** gives degreewise free Ext modules and equality
of special and generic graded local-cohomology dimensions. In
particular a CI generic fiber then has an ACM special fiber. The
notion and its relation to liftable local cohomology are developed by
Dao–De Stefani–Ma, [*Cohomologically full rings*](https://arxiv.org/pdf/1806.00536),
Definition 1.1 and §2.

Ordinary flatness does not supply this hypothesis, and cohomological
fullness of a pure quotient cannot replace the hypothesis on the full
special algebra. The known embedded torus limits demonstrate why one
cannot assume universal preservation of cohomology. The
[actual-family head comparison](../arguments/normal-geometry/source_specialization_and_linkage.md#the-section-defect-head-survives-endpoint-removal)
instead singles out the parity of parameter-torsion generators, while
the [filtered parity criterion](../arguments/torus/chow_section_parity_defect.md#4-a-multiplication-filtration-is-sufficient)
allows nonzero defects when their multiplication has suitable layers.
Neither condition has been proved for every actual CI degeneration.
The primary-source comparison and its full-fiber hypothesis were
independently checked on November 30.

### Marked inverse duality on the actual flat transform

Brazelton--McKean--Pauli,
[*Bézoutians and the A1-degree*](https://arxiv.org/pdf/2103.16614),
§§3--4, identify the divided-difference tensor with inverse
Scheja--Storch duality for finite complete intersections, including
nonreduced algebras. Its diagonal image is the Jacobian.
Elkadi--Mourrain,
[*Some Applications of Bezoutians in Effective Algebraic Geometry*](https://www3.risc.jku.at/research/theorema/Groebner-Bases-Bibliography/gbbib_files/publication_107.pdf),
Proposition 4.2, gives the residue transformation under actual changes
of equations. The [flat-transform application](../arguments/torus/chow_flat_transform_marked_duality.md)
uses the polynomial tensor and local freeness to extend a regular
marked map \(\mathscr Q^\vee\to\mathscr Q\) across the boundary.
This extension is our transfer; perfection on the special algebra is
not part of the cited theorem or the deduction.

In the actual exceptional quartic family, that map vanishes to exactly
the same order as the marked mixed Jacobian, while the corresponding
residue has the reciprocal pole. The comparison distinguishes a
degenerating source marking from a non-Gorenstein algebra, and rules
out requiring an extra numerator order for every balanced source.
It does not produce a new relation forcing the moment to vanish.

## Research decision

### The actual cusp graph and its divisorial Fitting ideal

The [intermediate carrier and actual graph](../arguments/torus/quadric_residual_cartier_geometry.md#retaining-both-actual-equations-in-the-comparison)
give a finite graph module \(M\) over \(S=k[[s^2,s^3,Y]]\). Put
\(\bar S=k[[s,Y]]\) and \(E=\prod_i(Y-q_i s)^{n_i}\).
[Hartshorne's \(S_2\) divisor formalism, Remarks 1.8–1.9 and Proposition 2.1](https://arxiv.org/pdf/math/0301162)
gives a direct comparison with the pure Cartier question:
\[
          (\operatorname{Fitt}_{0,S}M)^{**}=(E)\bar S\cap S.
\]
Away from the conductor the height-one orders of the Fitting ideal are
the actual generic lengths in DVRs. At the generic conductor the graph
is absent. The pure contracted ideal is \(S_2\) and locally free in
codimension one, so agreement there determines its reflexive ideal.
This uses the full weights, including colliding spectral marks.
[Hartshorne–Polini, Theorem 3.1 and Example 6.9](https://arxiv.org/pdf/1301.3222)
identify the conductor contribution as a principal part on the doubled
conductor. Here the coefficient of \(s\) in \(E/Y^m\) is
\(-M_1/Y\). Dualizing \(M\) preserves the height-one lengths and the
same class. On the projective carrier the additive conductor-unit
quotient is \(\mathcal O_{\mathbf P^1}(-1)\), as seen from the
[graded conductor quotient](../arguments/torus/spectral_carrier_genus_and_limits.md#the-missing-gap-changes-the-genus-by-exactly-one).
Both its first cohomology and its space of global sections vanish, so an
arbitrary principal part at the marked point extends uniquely over the
punctured conductor line. Global extension on that line supplies no
reciprocity constraint on this simple pole.

For the actual graph, the [square-presentation criterion of Kleiman–Lipman–Ulrich, Lemma 2.3](https://www.math.purdue.edu/~jlipman/papers/m-point.pdf)
is equivalent to freeness over \(R=k[[s^2,s^3]]\). If \(M\) has
finite projective dimension over \(S\), flatness of \(S\) over \(R\)
gives finite flat dimension over \(R\). Auslander–Buchsbaum for the
finite torsion-free \(R\)-module gives \(R\)-freeness. Conversely an
\(R\)-basis yields \(YI-T\), where \(T\) is multiplication by \(Y\).
The [actual powered quartet](../arguments/torus/marked_cusp_trace_modules.md#fixed-chow-fiber-powered-equations-and-nonfree-summands)
has a balanced nonfree graph, so the entire graph cannot supply this
presentation in general. Any determinant or duality approach must
explain why the original two equations give Cartier descent despite
that control.

The [conductor construction](https://perso.imj-prg.fr/olivier-debarre/wp-content/uploads/ferrand-pub/Conducteurs.03.pdf)
gives a finite jet on which to test a marked comparison. For \(B=M[s]\)
and \(J=(M:B)\), the quotient \(J/s^2B\) is the maximal
\(k[s]/(s^2)\)-submodule of \(M/s^2B\). In a cusp-module decomposition
it is the normalization block modulo \(s^2\). The linear coefficient
of the trace of \(Y\) on this canonical submodule is \(M_1\). A source
comparison can target that trace directly, without requiring a free graph
or an identification of stable summands at both endpoints.

### Self-linkage retains the missing marked presentation

For an all-double actual cycle, the reduced support is self-linked. The
[residue/spectral comparison](../arguments/torus/self_linkage_spectral_pairing.md)
identifies the finite cokernel of residue duality with a shifted dual of
its Rao module. Generic duality preserves the same spectral values, so
it supplies no sign cancellation in the weighted determinant.

[Casnati–Catanese, *Quadratic sheaves and self-linkage*](https://arxiv.org/pdf/math/0106104),
Proposition 2.3, Theorem 2.4 and Remark 0.4, supplies a symmetric **vector
bundle** presentation and a bordered determinant retaining the actual
equation pair. In \(\mathbf P^3\) no extra dimension-parity condition is
needed. A split presentation exists exactly when the corresponding
quadratic sheaf is ACM; here this means the reduced-support Rao module
vanishes. The nonsplit bundle, border and first normal derivatives are
therefore the useful transferable data. The owner gives the precise
degree-dependent border term and allowed generator change.

The [signed-socle pairing](../arguments/torus/marked_pairing_rao_socle.md)
already proves vanishing in the split case and in some weaker module
conditions. The [annihilator cross-pairing](../arguments/torus/higher_nilpotent_marked_pairing.md#2-the-annihilator-cross-pairing-is-a-head--socle-map)
now identifies its residue with twice a socle-to-head evaluation
(HP6–HP8). In the square-zero case a relevant signed socle lying in
\((z,w)Q_Y\) suffices even when that socle is nonzero; no equivariance
of the source residue frame is inferred. The unresolved comparison is
whether the nonsplit actual presentation and its marked classes satisfy
this condition or another identity forcing the pairing to vanish outside
the covered range.

The [auxiliary sign linkage](../arguments/torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
shows how classical graded Rao duality can force the marked pairing.
For coprime \(F,\tau F\) at \(b=2a-2\), the actual all-double source
self-links \(Y\), and the auxiliary \((a,a)\) CI links \(Y\) to a residual
\(R\) of degree \(a\). Composing the two graded liaison isomorphisms
identifies the graded modules through \((Q_R)_d\simeq(Q_Y)_{d+a-2}\).
The argument uses the module actions and leaves the sign actions
unspecified. The auxiliary pair cuts a length-\(a\) scheme on the
projection line, which misses \(Y\). Degree exhaustion makes every
general plane in the pencil cut that same scheme on \(R\). The ratio
of two plane equations is then a global unit on \(R\). The resulting
section calculation either makes the marked degree-zero class vanish
or puts both marked classes in a single cyclic module, where the
alternating pairing vanishes. This gives
[vanishing for all actual simple/double sources with \(b\ge2a-2\)](../arguments/torus/marked_pairing_rao_socle.md#the-square-zero-range-bge2a-2)
after treating sign eigenfactors and adding the remaining factor cycles.
Below this range the auxiliary residual can have degree greater than
the line section, so the pencil argument supplies no global unit.

### Higher layers retain compatible conormal maps

Bănică–Forster, [*Multiplicity Structures on Space Curves*](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf),
§§3.6–3.8, especially Proposition 3.7, reconstructs the next
quasi-primitive CM extension from a conormal epimorphism
\(\beta_j:\nu_{Z_j}|_C\to L^{j+1}(D_{j+1})\). Its composition with the
natural map from \(L^{j+1}\) must be the prescribed inclusion. The
epimorphism and this compatibility retain embedded information not
specified by the layer line bundles or their degrees.

The [higher-nilpotent marked pairing](../arguments/torus/higher_nilpotent_marked_pairing.md)
uses actual annihilating ideals and a homogeneous generator adjustment
to reach its head–socle map. The [two-support quartic reduction](../arguments/torus/two_support_quartic_source_reduction.md#the-remaining-row-change-is-global-interpolation-of-a-cofactor-jet)
makes that adjustment a global cofactor-jet interpolation problem. At a generic
component of multiplicity \(n_i\ge3\) with an order-one marking,
the same ambient multiplier must supply the first \(n_i-2\) cofactor
orders. The [residual plane cuts](../arguments/torus/two_support_residual_conics.md)
exclude the exact one-character locus in bidegree \((4,5)\). Keeping the compatible
conormal epimorphisms is a way to retain the data needed for this
comparison. The cited extension
theorem gives conormal extension under its stated hypotheses. The
ambient interpolant and common two-equation presentation remain separate
source conditions, with the scopes recorded by their proof owners.

### Resulting research use

The [whole-cycle cofactor comparison](../arguments/torus/whole_cycle_cofactor_transfer.md)
now makes the extension issue precise on integral carriers regular at the
supported generic points. Generic divisibility leaves a finite-point
section class and then a cohomology class of \(J:(I_Y\tau F)\).
Under generic order-one marking this is \(J:I_Y^2\). The critical
functional can annihilate the actual class without the full lift existing;
the conormal-extension literature does not force either vanishing.

The [spectral annihilator comparison](../arguments/torus/annihilator_spectral_endomorphisms.md)
uses the trace section in [Stacks, Lemma 49.12.4](https://stacks.math.columbia.edu/tag/0BWH)
and its base-change-compatible dualizing identification in
[Proposition 49.13.2](https://stacks.math.columbia.edu/tag/0FKD).
For the actual finite free CI projection the relative Jacobian represents
ordinary trace under the residue duality. Together with the project's
whole-cycle identity this gives the regular section \(qJ_{xy}=2J_{zw}\).
The project deduction is its link to the marked cofactor functional and
the exact global \(q\)-stability boundary for the annihilator. Classical
norm/characteristic constructions recover the weighted Chow cycle, while
ordinary traces erase the nilpotent products retained by that functional.
The cited primary statements were checked directly; they supply the
duality construction, not a theorem forcing the central section to vanish.

The reviewed transfers clarify different maps: wonderful models and boundary
valuations recover character-incidence geometry; the CGK and FM comparisons
identify degeneration data retained by forgetful maps; sparse elimination
explains why invariant spectral images vary with carrier degree. The actual
Sylvester module, endpoint lattices and source fibers retain embedded
information beyond these cycle projections. Conductor and nilpotent-flag
calculations remain resources under their recorded stopping decisions.

The [actual-source comparison](../arguments/torus/actual_ci_chow_deformation_geometry.md)
now proves that the embedded structure changes the full Chow differential
over a fixed cycle, while the first coefficient is quadratically critical
at the displayed sources. The [endpoint comparison](../arguments/torus/opposite_endpoint_moment_compatibility.md)
separates a minimal spectral scheme from its characteristic multiplicities.
The [open mathematical interfaces](../investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces)
asks what the same global two-equation extension imposes on the Chow image
at generic points of realization components. The
[weighted Hilbert–Chow form](../arguments/torus/chow_spectral_directional_filtration.md#the-fixed-cycle-directions-are-exactly-the-null-directions)
descends along the fixed-cycle directions to the weighted configuration
form. The [Hamiltonian comparison](../arguments/torus/chow_hilbert_symplectic_form.md#4-weighted-chow-configurations-and-hamiltonian-nullity)
identifies nullity of the simultaneous paired-scaling field as the exact
condition on the actual image. This can hold without isotropy of the
entire image. The fixed-cycle directions are already null on the larger
stratum, so their presence supplies no condition on the horizontal scaling
field. The [fixed cubic calibration](cuspidal_periods_relative_classes.md#an-actual-mate-gives-a-line-including-at-a-collision)
exhibits a source-imposed relation. The restriction of the actual mate
supplies the line section with the actual root lengths even at a tangency. A generalization needs an equation-derived section or
trivialization with those lengths after the fixed carrier is lost.

The [Hilbert–Chow graph transfer](../arguments/torus/chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration)
uses projectivity and equivariant resolution to retain the actual full
Rees algebra as a finite-flat cyclic quotient on a modified base. Its
trace two-form still records the original moment. Ordinary exceptional
vanishing holds for every scalar, and the marked inverse-duality quartic
test shows that balanced sources can attain this order with a pole in the
residue frame. The
[first-order multiplication comparison](../arguments/torus/chow_section_parity_defect.md#5-only-the-first-order-pairing-needs-to-vanish)
reduces the free-filtration condition to equality of two trace pairings.
An actual filtration with traceless subquotients could also replace a
single depressed divisor with proportional lengths. Both routes still
need a relation derived from the actual equations in the uncovered
range. The auxiliary sign linkage above supplies such a relation on the
square-zero range \(b\ge2a-2\) and gives a concrete example of what global
source geometry adds.
