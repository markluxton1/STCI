# Universal first moment across the research frameworks and literature

**Scope.** Cross-framework synthesis of the reviewed source/residue results
and their integration with the current homogeneous Chow-geometric direction. The [inherited Result crosswalk](universal_first_moment_result_crosswalk.md)
is a historical inventory, not the present proof boundary. Frameworks and
catalogs located the mathematics; comparisons below follow the actual proof
owners. This is neither a line-by-line audit of every historical proof nor
an exhaustive originality assessment. New deductions have their independent
reconstruction scopes at their owners.
The [Chow realization framework](../../frameworks/chow-realization/index.md)
routes to the exact realization conditions and first-moment results.
The [connected source/Chow synthesis](chow_source_compatibility_synthesis.md)
reconciles these formulations through their actual maps: weighted Hamiltonian
geometry, homogeneous Hilbert extension, filtered linkage classes, and the
same multiplicity-bearing determinant. Use it to read the mechanisms below
as interacting descriptions of one source, rather than independent programs.

For an actual proper homogeneous pair with entire cycle
\[
 [V(F_a,G_b)]=\sum_i n_i[C_{[w_i:u_i:v_i]}],\qquad ab=4\sum_i n_i,
\]
use the homogeneous Chow form \([\prod_i R_{C_i}^{n_i}]\) as cycle
coordinates. The residual paired presentation is
\(\prod_i(w_iX+u_iY+v_iW)^{n_i}\); its spectral projection is
\(\mathcal H_\sigma(A,B)=\prod_i(v_iA-u_iB)^{n_i}\).
UM1 asks whether \(h_1=[A^{m-1}B]\mathcal H_\sigma=0\) in
characteristic zero, equivalently \(M_1=-h_1/h_0=\sum_i n_i u_i/v_i=0\)
on the translated interior. The affine residue comparisons below use this
established interior chart.
UM1 would exclude sole support, where \(M_1\) is the multiplicity
times the nonzero spectral mark.

The [proved coverage](universal_first_moment_proof_boundary.md#target-and-proved-coverage)
includes reduced cycles, sign-eigen generators, and substantial
simple/double and low-collision ranges. The common gap is how the same
two global equations constrain the weighted Chow image on the remaining
incidence components. The cusp expresses this as a marked descent
condition. The [parity-family comparison](sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
shows that some natural deformations are too restrictive to test the
general question: when the cycle has no nonempty balanced subcycle,
the reduced translated incidence in the parity slice is finite.

A major changed interface concerns **homogeneous generation and its actual
presentations**. This does not replace exact fixed-carrier existence criteria
by a new universal generation problem: on the accepted Hodge/APic locus,
descent and source lifting are already discharged by that theorem. The same generic cycle can have a free section hull while
the retained ambient coordinates fail to generate that hull. Several
constructions now give exact presentations of this failure. Their defect
modules are not interchangeable, and merely exhibiting a nonzero defect
is generally insufficient.

## I. Three candidate mechanisms and their missing inputs

### 1. Source trace and Chow norm

Every center-avoiding homogeneous CI gives a finite flat algebra
\(E=k[z,w,x,y]/(F,G)\) over \(B=k[z,w]\). Its graded module is fixed
by the degrees; its multiplication is not. On the entire translated-cycle
locus,
\[
 \operatorname{Tr}(xy)=4M_1zw,
 \qquad \operatorname{Tr}(dX\wedge dY)=2M_1\,dz\wedge dw.
\]
Outside that locus the two coefficients are different invariants. The
[integral first-jet identity](../arithmetic/integral_first_jet_lifting.md)
expresses the second as \(\operatorname{Res}_{f_0,g_0}(ps-qr)\) for
**every** center-avoiding pair, and puts it in the product of the two
first-normal-jet coefficient ideals. Its actual-trait consequence excludes
unramified lifts of the specified non-eigen \((16,p)\) sources. It does
not give an all-degree support detector: the
[fixed-depth controls](../../results/fixed_depth_determinant_incidence.md)
retain their actual residual examples.

The [sign theorem](chow_acm_parity_vanishing.md) is a generation obstruction:
standard central generation fixes generator parity and kills the matrix
differential. It covers invariant ACM schemes without CI or Gorenstein
hypotheses. The [one-sign-eigen-carrier norm](sign_symmetry_and_actual_sources.md)
further forces vanishing for a pair with only one sign-eigen generator,
including entirely thick carriers. Equal-degree nonzero-moment sources
must project injectively to both parity spaces of the reduced support;
[residual speciality at most one](chow_moment_residual_speciality.md)
therefore already forces vanishing in equal degrees.

There is a direct actual-source presentation, without first degenerating.
Put \(J' =\tau J\), \(U=J\cap J'\), \(K=J+J'\),
\(A=S/J\), \(A'=S/J'\), \(Q=S/K\), and \(T=H^0_{\rm irr}(Q)\).
Then
\[
 S/U=A\times_Q A',\quad
 (S/U)^{**}_B=A\times_{Q/T}A',\quad
 D_U\simeq(K^{\rm sat}/K)\otimes\mathrm{sgn}.
\]
The [source-defect theorem](../../results/sign_symmetrized_source_defect.md)
retains the actual algebra inclusions and the character twist. Sole support
forces this saturation torsion to be nonzero, but that fact may be cheap:
if \(K^{\rm sat}=I_C\), its low-degree equations already supply torsion.
The useful question concerns the full presentation and multiplication,
not just existence, length, or an abstract Rao module.
The [filtered linkage comparison](sign_symmetry_and_actual_sources.md#linkage-and-the-filtered-parity-generated-inclusion)
now identifies the map to the first-jet detector: the parity-generated
submodule lies in \(I_Y/J\), whose graded pieces are residual cohomology
duals; its first filtered image contains the two marked classes paired by
the residue. Saturation of that same inclusion gives the union defect.
This is a fixed-source comparison, not an arbitrary collision base-change
theorem or an identification of the different modules.

Actual sign-breaking repeated CIs also exist: for an exceptional even
quartic pair and a nonzero odd quartic \(H\),
\((F^2+HG,G^2)\) has four times its cycle and is not sign invariant.
Thus breaking symmetry is not itself a new realization frontier.
A [homogeneous cyclic Hilbert lift](chow_hilbert_symplectic_form.md)
with central binary CI already gives the global prescribed-degree pair;
there is no further generator gate once those hypotheses hold.

### 2. Supported divisor cycles and class-group relations: a distinct route

The distinction concerns mathematical objects, not an independent research
program. Their norm and modulus comparison below joins them to the source
residue; the [spectral module determinant](opposite_endpoint_moment_compatibility.md)
also retains actual collision weights without cyclicity.

On a specified generically regular carrier, actual downstairs almost-Cartier
relations and the normalized Hodge kernel give an exact mate monoid.
Normalization indices or numerical equality alone do not replace that test.
The full conductor criterion also retains all inverse branches in the
entirely thick setting. These remain independent all-degree mechanisms.

The [marked-boundary calculation](spectral_boundary_modulus.md) identifies
\(M_1\) with the class in \(J(\mathbf P^1,2\infty)\), but ordinary
rational equivalence forgets its first jet. An actual pair already supplies
an ordinary norm relation **universally**. Replace one generator to avoid
the four pencil-base lines, factor it, and take normalized general
hyperplane curves on its integral factors. On each curve the mate is an
actual downstairs section, so normalization preserves its Cartier cycle;
no surface-normality or generic-order-one hypothesis is needed. The
product of the normalized norms is
\[
 \prod_j\operatorname{Nm}(g_j)^{e_j}
 =H_\sigma(T)^4/T^{ab}.
\]
The aggregate boundary trace is \(-4M_1=-2\Theta(F,G)\), where
\(\Theta=\operatorname{Res}_{f_0,g_0}(ps-qr)\). Evaluating the norm
jet again therefore gives the same detector, not independent evidence.
The missing assertion is a geometric condition forcing its cancellation.
Conductor descent remains essential when constructing a mate from
upstairs data; it is not a missing correction to the norm of a section
already defined downstairs. Pointwise modulus congruence remains a stronger
sufficient condition.

The [classified cuspidal carrier](fixed_carrier_chow_arrangements.md)
shows what a full gluing group can retain beyond \(M_1\):
\[
 (1+zk[z]/z^6)/\{1+b_3z^3+b_4z^4\}.
\]
Its first additive quotient is the moment; its deeper classes explain the
exact characteristic-dependent powers. This is a carrier-specific group
with actual polarized descent, not a universal replacement for source
conditions. Other cubic controls retain polarization-frame obstructions.

### 3. Normal structures, multiplication and global realization

For a full intrinsic limit \(L\), keep both its projective embedded
correction \(T_{\rm end}\) and its pure hull's vertex section defect
\(D\). Contact tests the former; sign parity and multiplication in the
free section hull test the latter. The
[full cohomology profile](boundary_section_cohomology.md) constrains the
pure hull independently of either scalar length. It excludes diagonal
\(9C\) and \(10C\) as endpoint hulls in types \((6,6)\), \((5,8)\),
even with their required endpoint corrections.

The [actual-family specialization sequences](../normal-geometry/source_specialization_and_linkage.md)
already compare full-limit Rao classes with \(D\), and identify the
once-linked special-colon error as an Ext parameter-torsion module.
Thus there are concrete maps to analyze. Their existence does not imply
that a required parity class vanishes; weighted-parameter character
shifts and embedded corrections remain part of the maps.

Formal-normal comparison \(\Delta\), residual attachment \(Q_1\),
vertex Rao \(D\), and root/conductor gluing record different failures.
Actual controls separate their vanishing directions. On the
[normal-flat generic-initial-CI locus](../../results/normal_flat_comparison_specialization.md),
the formerly open punctual \(\Delta\) subcase closes; outside normal
flatness its question remains. Attachment duality describes actual
residual support, and does not force universal positive attachment.

## II. Framework-by-Framework assessment

The table compares all ten frameworks. The source/residue statements retain the independent review scopes at their owners; later geometric comparisons retain their own stated review status.

| Framework | Revised role and exact remaining question |
|---|---|
| [F-0001 Torus boundaries](../../frameworks/torus-supported-boundaries/index.md) | In the simple/double range both full limits retain a flat quotient of the fixed conormal sheaf. The two non-ACM pure-hull controls show why the actual quotient and endpoint corrections matter. The new vanishing proof uses a different residual in a proper auxiliary CI. |
| [F-0002 Embedded quotients](../../frameworks/embedded-torus-quotients/index.md) | Mixed residues recover the paired cycle, while embedded multiplication can still vary over it. On each used quadric in smaller degree at most five there is one generic spectral block per supported curve. The reduced top layer still can have a nonzero moment. |
| [F-0003 Formal normal geometry](../../frameworks/formal-normal-geometry/index.md) | At a doubled component one transverse intersection survives the first blowup. It specifies the generic ribbon direction. The disjoint-line jets instead give the marked pairing, and simultaneous extension of those directions at shared endpoints is a separate condition. |
| [F-0004 Arithmetic](../../frameworks/arithmetic-supported-lifts/index.md) | Integral first jets constrain non-eigen unramified sources; conductor-group depth, polarized descent and strong-root precision remain distinct. |
| [F-0005 Carrier normalization](../../frameworks/carrier-normalization/index.md) | Exact downstairs mate monoids persist; ordinary source-derived norm relations exist for all actual pairs, and their boundary trace is the same source residue; fixed-carrier Hodge/APic criteria remain independent. |
| [F-0006 Global realization](../../frameworks/global-equation-realization/index.md) | Complete fixed-Chow lower pencils force the higher generator to be a power on the fiber. At the critical all-double degree a wider complete family can also force a square at an integral carrier. The full realization locus has other sources, including ones without a complete orbit. |
| [F-0007 Residual construction](../../frameworks/residual-construction/index.md) | The successful use of liaison is a two-link comparison retaining the marked Rao module and a fixed divisor on the auxiliary residual. The older once-link specialization and the cofactor interpolation concern different residuals and keep their own extension requirements. |
| [F-0008 Spectral roots](../../frameworks/spectral-roots/index.md) | Full-root Picard torsion includes conductor gluing and still needs ambient source lifts; elliptic contact strata separate these conditions and saturation. |
| [F-0009 Local cohomology](../../frameworks/local-cohomology/index.md) | The marked Tor module is the socle of the finite reduced-support Rao module. The new linkage computes enough of two degrees of that socle. The bounded quartic-ancestor pair whose residual leaves the translated locus tests a different ambient source condition. |
| [F-0010 Chow realization](../../frameworks/chow-realization/index.md) | The full-Chow fiber is described pointwise by embedded generic ideals and finite quotients. The spectral projection forgets the longitudinal position and has scheme fibers with collision nilpotents. The central length and socle test recognizes a specified CI lift. The generic image of the actual CI locus in arbitrary degree remains open. |

## III. Relevant literature, strongest applicable statements and non-implications

**Direct primary algebra for the proposed proof.**

* Cattani–Dickenstein–Sturmfels,
  [*Computing Multidimensional Residues*](https://arxiv.org/abs/alg-geom/9404011),
  gives a rational global-residue expression for traces of
  finite-dimensional complete intersections. It applies to the
  zero-dimensional fibers of the finite cover when the leading
  fiber forms remain a regular sequence. It **calculates** (T), but
  Euler–Jacobi vanishing on lower residue numerators does not imply
  vanishing of the **trace**, whose numerator includes the Jacobian.
* D'Andrea–Jeronimo,
  [*Rational Formulas for Traces in Zero-Dimensional Algebras*](https://arxiv.org/abs/math/0503721),
  expresses the trace of a multiplication map via generalized Chow
  forms, including sparse resultant formulas for suitable torus CIs
  over characteristic zero. This verifies the trace/Chow
  coefficient dictionary; it does not make its value zero.
* Eisenbud–Ulrich,
  [*Duality and Socle*](https://www.math.purdue.edu/~bulrich/papers/Duality-and-Socle-180119.pdf),
  Theorems 8.1, 8.3 in the referenced manuscript, relate
  the relative CI different and trace duality for finite-free
  presentations. PR #171 uses them for endpoint different lengths.
  They constrain **trace lattices**, not the particular mixed
  trace without a source identity.
* Eisenbud–Schreyer,
  [*Resultants and Chow Forms via Exterior Syzygies*](https://arxiv.org/abs/math/0111040),
  produces the cycle Chow form from a determinant of a Chow complex.
  The proper two-surface pair supplies the Sylvester resultant.
  Factorization or a perfect-power Chow target still requires an
  actual pair and does not establish a vanishing coefficient.
* Vaccarino,
  [*The ring of multisymmetric functions*](https://www.numdam.org/articles/10.5802/aif.2111/),
  controls the coefficient algebra of the full transverse
  Chow product, in characteristic zero especially through mixed
  power sums. It yields an invariant-theory dictionary, not
  additional necessary CI relations.

**Strong geometric and arithmetic input.**

* Hartshorne–Polini,
  [*Quasi-cyclic modules and coregular sequences*](https://arxiv.org/abs/1907.05472),
  Theorem 3.1 under its regular-sequence and higher-local-cohomology
  hypotheses, gives an equivalent local-cohomology criterion for
  a set-theoretic complete intersection. It is the strongest
  **abstract all-degree criterion** in the corpus, but there is no
  established map from its simultaneous coregularity defect to M1.
  Their [*Divisor class groups of singular surfaces*](https://arxiv.org/abs/1301.3222)
  supplies a fixed-carrier almost-Cartier criterion when the
  marked curve meets the singular locus only finitely; not when
  it is generically singular along the carrier.
* Česnavičius–Scholze,
  [*Purity for flat cohomology*](https://annals.math.princeton.edu/2024/199-1/p02),
  Corollary 7.2.3, and Cotner–Zavyalov,
  [*Lefschetz theorems in flat cohomology and applications*](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64),
  Theorem 1.1.8, supply strong Picard-saturation and
  numerical-Picard triviality for projective complete intersections
  under their stated hypotheses. PR #172 uses these to sharpen
  **fixed-carrier** divisor-class realizability; neither provides
  a class-group functional whose values are the torus positions.
* Bănică–Forster, [*Multiplicity Structures on Space Curves*](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf),
  and Ferrand's doubling construction give the primitive and
  quasiprimitive extension framework. Their hypotheses concern
  specified conormal quotients, not all finite-free CI trace algebras.
  Goto–Heinzer–Kim's
  [leading-ideal theory](https://www.sciencedirect.com/science/article/pii/S0021869307001202)
  classifies local initial-form phenomena for height-two regular
  parameter ideals; the global homogeneous lift remains a separate
  problem.
* Kapranov–Sturmfels–Zelevinsky, *Quotients of toric varieties*
  (Math. Ann. 290 (1991)), gives the normalized toric Chow quotient
  and fiber-polytope fan. PR #173 computes its special four-ray
  fan. Chow quotient geometry controls **cycles and limit strata**,
  not proper-CI preservation.
* Benoist, [*The resultant divisor is negative*](https://arxiv.org/abs/2601.11474)
  (2026), gives a tower of blowups for gcd strata of **binary**
  forms and identifies a normal cancellation map in its setup.
  This is a promising algebraic template for the pair restricted to
  \(L\), but its theorem is not an all-dimensional blowup of the
  \(\mathbf P^3\) equation-source incidence.
* Brevik–Nollet,
  [*Noether–Lefschetz theory and surfaces containing a multiple curve*](https://doi.org/10.1017/nmj.2026.10139)
  (published 19 October 2026), Theorem 1.1: over \(\mathbb C\),
  for a smooth projective threefold \(X\) with \(H^1(O_X)=0\),
  smooth connected \(C\subset X\), \(m\ge2\), and very general
  sufficiently high-degree surface \(Y\) containing the **ordinary
  infinitesimal neighborhood** \(I_C^m\),
  \(\operatorname{Pic}(X)\to\operatorname{Pic}(Y)\) is an isomorphism.
  In particular very general such thick surfaces in \(\mathbf P^3\)
  have Picard generated by \(O(1)\). This is relevant to the
  *entirely-thick* carrier locus, but neither controls **special
  carriers** chosen by a mate nor identifies the generally
  non-Cartier class of \(C\) with an invertible sheaf.
  It therefore supplies no UM1 theorem.
* Ferrand–Szpiro/Forster's affine lci STCI theorems do
  not preserve the projective boundary or split the projective
  bundle into two prescribed homogeneous equations. The
  characteristic-positive binomial construction (Barile–Morales–Thoma)
  relies on Frobenius and does not imply characteristic-zero UM1.

**Literature status.** Craighero–Gattazzo's classical \((4,4)\)
and cubic-carrier exclusions, together with Eisenbud–Harris (2024)
and Murayama's April 2026 notes, still leave the unrestricted
characteristic-zero rational-quartic STCI problem unresolved on the
checked sources. No located theorem states UM1 for arbitrary
non-invariant proper Chow-matched pairs. This conclusion has the
ordinary limits of a literature search.

## IV. Upward iteration: what newly changes

**The cycle base is known more precisely than the realization image.**
The [product Chow isomorphism](marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power)
identifies the reduced product image with \(\operatorname{Sym}^m S\) in
characteristic zero, including repeated and toric boundary factors. It
resolves the normalization-only question for this cycle space. Ordered
deletion and unordered subcycle correspondences can therefore be compared
on the cycle base itself. Their compatibility with actual CI source spaces
is a further question: recovery of factors supplies no embedded lift.
The [spectral closure degree tests](spectral_closure_degree_tests.md)
(independently reconstructed at their stated scope) distinguish the full balanced
spectral locus from the reduced/invariant \((4,b)\) image closure for
\(b>4\), whereas the known \((4,4)\) image fills the balanced locus.
No balanced non-invariant counterexample for \(b>4\) follows from that
comparison. Thus spectral closure in a fixed invariant family is a stronger
condition than UM1 and cannot replace its actual-source hypothesis.

**Three kinds of source and limit data must remain distinct.** First jets
at the disjoint projection line compute the scalar \(\Theta\), and
suitable two-jets at every regular binary center pass the specified low
trace/Jacobian tests with arbitrary \(\Theta\). Characteristic coefficients
from containing surfaces have a separate coefficient-weight filtration and
fixed-depth residual controls. Finite jets of an opposite block-action
degeneration are jets in its parameter, with degrees growing with the
prescribed depth; they are not the normal layers along \(C\). None of
these comparisons identifies the full, source-dependent translated-support
incidence with its truncation, and fixed-rank whole-support tests retain
their stated scope. The independently reconstructed
[two-slot control](spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
shows that the low trace/Jacobian targets and arbitrarily deep opposite
block-action jets can hold simultaneously with arbitrary \(\Theta\): for
each \(N\), use \(D=4(2N+4)\). Thus adding those tests to each other
does not determine the residue uniformly in degree. The remaining cycle has
nontranslated residual components; this comparison says nothing against exact
bidegree-dependent support tests.

**Endpoint reconstruction and carrier descent answer different questions.**
The [homogeneous endpoint coverage map](chow_homogeneous_endpoint_conversation_coverage.md)
routes to the actual Sylvester quotient, liaison filtrations and ideal-core
criteria for recovering homogeneous generator spaces. The endpoint core
criterion is not conductor descent for a mate on a normalized carrier.
Likewise, the nilpotent quotient flag on a blown-up projection base is not
the conormal filtration along \(C\). The final endpoint dualizing-frame
comparison is adjunction, and its logarithmic scalar criterion is again
\(h_1=0\). The November 30 decision parked further endpoint and
corner-conductor calculations that reproduce this criterion. Quotient flags
and isotrivial limit calculations are also parked as independent programs.
Their source information remains available for a specified realization or
collision question. The [actual-equation comparison to cusp descent](#chow-fibers-and-the-all-cases-cusp-comparison)
remains open.

**Embedded structure changes the source map, but its moment can be critical.**
The [actual CI deformation calculation](actual_ci_chow_deformation_geometry.md)
strengthens the fixed-cycle comparison: the square and sheared sources
have different full Chow differential images, detected by an actual
homogeneous degree-eight perturbation. Thus even the source-map germ is
not recovered by the paired cycle. The calculation also tests its own
relevance to UM1: the perturbation violates the full translated-cycle
trace identity, and all these sources have zero first normal layers.
The first-moment residue has zero differential there and an explicit
quadratic leading term. This derivative in equation parameters is distinct
from the derivative in the projection parameters in the Hilbert-symplectic
identity. That identity and the central-CI converse supply no missing
restriction on the new source tangent. The earlier arbitrary-residue
containing-pair controls likewise preclude a vanishing argument based only
on the unrestricted quadratic form; exact whole-cycle incidence is essential.

**The endpoint rank test loses a specific factor.** The
[missing-coefficient determinant](opposite_endpoint_moment_compatibility.md)
is \(M_1\) times the cyclicity determinant. The actual fixed-cycle family
has evaluation ranks twelve and fifteen, so this identifies the source
of extra rank loss in the old endpoint-slope comparison. Replacing the
characteristic polynomial by the minimal polynomial instead loses the
generic lengths. Proportional root lengths transfer balance from an
independently depressed polynomial; uniform finite flatness is sufficient
but unnecessarily strong for the numerical implication. Neither the
joint-recovery liaison map nor opposite-chain equivalence constructs that
polynomial or its multiplicity comparison. This closes the proposed use
of raw rank loss as evidence for balance, while preserving the full
embedded endpoint systems as resources for a specified source map.

**Generation is the common issue, not a common defect module.** A free hull,
a quotient second relation, a divisor class, and an upstairs section can all
exist while the marked ambient coordinates fail to realize them. The exact
fiber-product, specialization and conductor maps explain different instances
of this phenomenon. They cannot be identified by matching lengths or names.
Even \(D(C_{u,v})\simeq k(-1)\) with its sign is unchanged as \(u/v\)
varies; it does not recover the value of the moment. The embedding and
extended multiplication must be retained.

**Finite sign symmetry is more relevant than full torus symmetry, but
asymmetry is also easy to manufacture.** The exceptional quartic family is
already sign invariant. Its ramified equation thickenings give genuine
sign-breaking repeated CIs with zero moment, including a degree-sixteen
pencil transverse to both parity spaces. In the sector \(K^{\rm sat}=I_C\),
even the signed generator profile of the free hull is already forced by
the CI degrees. Along the parity homotopy, the full parity-part quotient
algebra is fixed away from zero while the source differential varies. A useful new constraint must
survive such sources and the known projected-image defects. It cannot stop
at noninvariance or nonsaturation. Nor does merely escaping all sign-eigen
members of a source plane suffice: the explicit degree-sixteen control
does so with zero moment.

**The new identities change old tests.** The first-jet differential has an
integral product-of-source-ideals constraint and rejects a known ramified
trace-matching residual control. It also reaches a specified non-eigen
unramified source family. Conversely fixed-depth residual controls still
prevent promoting these necessary conditions to complete support criteria.
Endpoint cohomology supplies restrictions before any unknown Rees map,
while actual source specialization now has explicit correction modules.

**The carrier and entirely thick routes retain independent force.**
A minimal-degree-product nonzero-moment counterexample can have integral
carriers: factor additivity would otherwise yield a smaller nonzero
translated subpair. This does not force normality or generic order one.
The [elliptic comparison](../carriers/elliptic_contact_and_spectral_comparison.md)
retains every contact/conductor stratum and the nonsaturated normal-relation
alternative. Its [conjugate-carrier intersection](../carriers/elliptic_conjugate_sources.md)
is an actual generic normal CI of type \((2,2)\), with marked length four
and residual degree 48. Actual source cancellation has prescribed poles on
the vertical divisor; normalized global sections already exist in every
degree and cannot alone settle descent. Its birational carriers break the relevant sign symmetry,
so the norm exclusion does not dispose of this constructive family.

## V. Bounded source questions and geometric alternatives

The selected direction is UM1 through birational geometry of homogeneous
Chow configurations, their forgetful maps and the actual realization locus.
The following reviewed equations-to-residue results give complementary
information about the source fibers and the data those maps forget. The
[monomial-center source gate](first_jet_source_compatibility.md) gives
quadratic first-jet conditions unaffected by higher layers. The
[second-layer response](second_layer_source_compatibility.md) identifies
their rigidity with the central ideal's linear symmetries: the quadratic
response has rank two at powers of independent linear forms and rank three
elsewhere, whereas the distinguished \(xy\)-response vanishes only for
ambient-axis powers. For every regular center and \(a,b\ge5\), compatible
choices of first and second layers yield actual global containing equations
with arbitrary \(\Theta\), all five specified linear/quadratic trace values,
and the equivalent leading Jacobian class. Choosing \(\Theta=ab/2\)
does not change that conclusion. For \(a,b\ge6\), the reviewed affine-coset
Bertini argument gives reduced complete intersections with residual curves
and normal integral carriers, smooth along \(C\). Full translated support
is not imposed; at nonzero \(\Theta\), these reduced controls cannot have it.
They do not have the generic multiplicity required for sole support. They delimit
this finite set of source tests; they do not realize arbitrary \(M_1\).

The [residue/cycle comparison](residue_cycle_and_scheme.md) and
[joint residue tower](residue_moments_and_joint_spectrum.md) sharpen which
information a source test retains. The reduced whole-cycle case forces zero
skew residue; the identity \(\Theta=2M_1\) itself extends to odd
characteristic. In characteristic zero, mixed residues recover the full
paired cycle, including spectral collisions. Separate marginal spectra
lose pairing even among actual reduced quartic CIs. Yet an actual flat
\((8,8)\) family has constant entire cycle and central binary CI while its
generic nilpotent algebra changes. The weighted residue forms have precisely
the nilradical as radical; the unweighted residue pairing is perfect.
Even a perfect bilinear form alone does not determine multiplication, as
the explicit local constant-Gram family shows. Thus the actual Frobenius
algebra or full ambient-marked residue functional must be distinguished
from its scalar and spectral probes. The same actual family also crosses
the [endpoint slope-cyclicity condition](residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family):
the minimal polynomial changes from \((T^4-1)^3\) to \((T^4-1)^4\),
while the characteristic polynomial remains \((T^4-1)^4\). Its degree
is therefore twelve at the noncyclic fiber and sixteen at the cyclic fibers.
Full paired-cycle recovery leaves this embedded realization hypothesis open.

The new [differential-image comparison](actual_ci_chow_deformation_geometry.md)
answers the retained request for an informative globally homogeneous
deformation of this fixed-cycle source: its embedded dependence affects
the full Chow map. The separate [endpoint factorization](opposite_endpoint_moment_compatibility.md)
explains the associated evaluation-rank change. The control distinguishes
integrable directions in reduced exact translated incidence from
unrestricted CI tangents. At zero-first-layer
sources, the residue quadratic is a local test of such directions. The
generic Chow images of realization components still require a source
argument. The family's passage from entirely thick to generically
curvilinear structure gives no universal smoothing theorem; the existing
normal-replacement hypothesis is still needed.

This does not weaken the existing
[full unweighted perfect-residue support criterion](sole_support_first_jet_gate.md#full-exact-stci-jet-criterion-ideal-powers-and-the-perfect-residue-pairing):
that criterion tests actual products against the full algebra. The
[fixed-depth characteristic-coefficient theorem](../../results/fixed_depth_determinant_incidence.md)
compares tests of total coefficient weight at most \(L\) once
\(a,b\ge L+3\); its reduced normal-carrier controls require even
\(a\ge L+4\) and \(b\ge L+4\). The low-trace theorem above instead
fixes an arbitrary binary center and the specified two-jet targets. These
are different finite-test limitations. Neither imposes the entire translated
cycle or a prescribed higher multiplicity on \(C\), and neither rules
out source-dependent, growing-depth support criteria. The full residue tower
supplies no new universal vanishing theorem here.
It offers a concrete way to study source fibers
and collisions without requiring an immediate obstruction.

The [strategic queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
sets UM1 as the sole active objective through the birational geometry of Chow-coordinate moduli and forgetful maps. The actual-source comparison recorded here remains a resource for that investigation. It retains the actual
source presentation of \(J\), \(\tau J\), their sum and intersection,
including both Koszul maps, the induced multiplication and first-normal
coincidence loci. These distinguish the geometry of source presentations
from their cycle images. Known sign-breaking zero-moment thickenings show
why saturation torsion, a nonstandard class or a free replacement alone
does not distinguish the unknown nonzero-moment realization locus. The original universal UM1 assertion remains open.

Other retained mathematical comparisons, to use when they clarify the
active Chow-geometric question, include:

- Test a surviving endpoint algebra by its full two-lattice interpolation,
  section splitting, actual multiplication, contact correction and fixed-involution movement,
  rather than only its total index. The diagonal examples above are closed.
- On a named source family, seek a geometric cancellation condition for the
  existing norm jet. Its equality with the source residue is already known
  for all actual translated-cycle pairs. Computing that same scalar again
  or forgetting actual polarized descent adds no obstruction.
- Test the whole elliptic inverse-support algebra across every contact/Jordan
  stratum, retaining root gluing, saturation and actual section descent.
  Smooth-root torsion alone is not the whole-family question.
- Use the actual filtered flag and its specialization maps on a marked
  absorption control. Normal-flat generic-CI comparison is no longer an open
  test; non-normal-flat behavior and global source lifting remain genuine.

The [cycle-first geometric synthesis](transverse_coefficient_realization_synthesis.md),
[focused endpoint coordinate geometry](chow_endpoint_coordinate_geometry.md)
and [literature discovery comparison](../../literature/chow_realization_connections.md)
provide different ways to study these maps: the full plane-CI family and its
generator bundles, conormal and marked-boundary geometry, wonderful models
of character incidence, and source-sensitive limiting sectional discriminants.
The cyclic section hull, a plane-family completion, stable extension of
markings and an embedded CI limit retain different data and hypotheses.

The [selected-block actual CI family](intrinsic_limits_linked_rao_defects.md)
gives balanced sources with the same non-ACM pure hull in both intrinsic
directions and a nonstandard-parity Rao head. The full initial ideals
make the difference in the finite endpoint corrections explicit. Thus
neither the Chow cycle, the source Hilbert function, nor the shared
pure hull determines their distribution. The intrinsic action preserves
the entire cycle and its moment. The unresolved comparison concerns
the restrictions the original equations impose on marked multiplication
in the full degeneration. The
[minimal degree-product reduction](universal_first_moment_proof_boundary.md#minimal-degree-product-and-irreducible-generators)
shows why these examples, with a reducible generator, do not test the
narrower minimal-counterexample class.

The [common projection graph](spectral_translation_projection_graph.md)
puts the marked tangent directions and the exceptional line at the
spectral origin in the same pencil. The binomial quartet shows directly
that the spectral shear changes how branches are glued at one endpoint.
The generic algebra, its commuting operators, and the numerical
exceptional cycle leave the projected genus undetermined.

The [connected source/Chow synthesis](chow_source_compatibility_synthesis.md)
reconciles the completed probes with the Hilbert, linkage and boundary
descriptions. The weighted configuration form makes UM1 equivalent to one
Hamiltonian null direction on the actual image; the filtered linkage map
identifies the marked jets carrying the same scalar. Punctured cyclic lifts
and their free hulls locate the remaining extension conditions at the
projection origin. Spectral Fitting modules and boundary norms retain the
same determinant with its actual multiplicities. Source-derived traceless
subquotients suffice without proportionality to one smaller divisor.
These are connected parts of one source-compatibility question.
The [relative first-jet theorem](relative_chow_source_jets.md) and
[actual quartic collision](relative_chow_collision_control.md) now carry
that comparison through specialization. They distinguish a Tor kernel
from the additional special-reduction layer; the latter has a nonzero
quintic jet and exactly the spectral weight lost by reduction. The marked
equation residue and actual Hilbert extension remain compatible.

### Spectral-collision coverage and remaining source incidence

The target remains \(R_{a,b}\subseteq V(M_1)\), without a converse or
complete image classification. Spectral collision excess zero is covered. The
[paired endpoint bound](paired_residual_endpoint_bound.md)
covers spectral collision excess at most three for \(b\ge8\).
The [paired conormal refinement](paired_conormal_endpoint_separation.md)
gives the sufficient bound \(4b\ge7e+8\) for spectral collision excess
at most \(e\), including excess at most four for \(b\ge9\). The
[low-degree simple/double reduction](chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree)
retains its separate hypotheses. The known symmetric-power base and degree-specific spectral images do not determine
the remaining source incidence. The [equal-degree Chow morphism](chow_source_parameter_geometry.md#source-parameter-space-and-equal-degree-chow-fibers)
is affine on the proper-pencil locus. A nonconstant map from a connected
reduced complete curve at fixed Chow must leave that locus. The general
fixed-point question in proper Chow fibers and the universal smoothing
question within the translated-cycle locus remain open. The [strategic queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
prioritizes geometric relations from the same two equations at generic
points of realization components. The selected-block family tests whether
a proposed relation retains the marked attachments.

### Chow fibers and the all-cases cusp comparison

The actual embedded CI, its full Chow form and its spectral polynomial
determine successively less. The
[full-Chow classification](full_chow_scheme_fibers.md) is at the level
of geometric points and retains generic embedded ideals and finite
quotients. The [spectral fiber](spectral_chow_fibers.md) is a scheme
fiber of the symmetric-power projection. Its nilpotents can occur with
distinct full Chow factors. The
[central length and socle criterion](chow_fiber_ci_recognition.md)
recognizes a specified pure lift as a homogeneous CI. It can identify
actual sources for testing a proposed mechanism, but the criterion gives
no additional constraint on their moment. The spectral polynomial already
fixes \(h_1\), so comparisons within a fixed spectral fiber only test what
source data the proposed mechanism retains. The necessary question starts
with an actual CI and asks what forces \(h_1=0\).

The [finite correspondence to the intermediate carrier](quadric_residual_cartier_geometry.md#retaining-both-actual-equations-in-the-comparison)
adds an actual-source model to the all-cases cusp formulation. The
[normalized cusp period](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)
and the local Cartier equation detect the same first gap. The original
CI gives a finite graph, whose [whole-order multiplication trace](marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint)
descends exactly at zero moment. A power family shows that descent
can hold on a nonflat graph. The [genus comparison](spectral_carrier_genus_and_limits.md)
shows on the pure representative that the first gap changes arithmetic
genus by one. The source argument still has to force trace or Cartier
descent; the graph and genus computation by themselves give no such
forcing.

The [normalization torsion calculation](marked_cusp_trace_modules.md#ordinary-normalization-pullback-cancels-the-marked-first-jet)
shows that the first jet cancels on ordinary normalization pullback
because the removed torsion has the opposite marked action. The
[first gap of the strict order](strict_cusp_graph_gap.md) varies within
a single \((8,8)\) Chow fiber. In one of those sources its length stays
constant under spectral shears although the trace changes. This retains
the distinction between the marked operator and the size of the quotient.

The [normal-motion image calculation](normal_motion_endpoint_restriction.md)
is exact but image membership for the prescribed class already amounts
to zero moment. The [higher-order attachment calculation](quadric_higher_order_attachment.md)
retains the way the same equations restrict at used quadrics, including
when first-order departure is insufficient.
[Local attachment types allow arbitrary positions](quadric_attachment_positions.md#the-ambient-source-imposes-the-positional-relation)
until an ambient equation condition is imposed. A proposed general
comparison should give a source map from those restrictions to the
cusp trace and explain how it retains the generic weights. The
[plane Poisson control](residual_plane_poisson_boundary.md)
also shows why retaining data on a single cut cannot substitute for
coupling across the actual equation pencil. The
[marked residual complex](marked_residual_complex_comparison.md)
exhibits the source-dependent correction lost in an unmarked central
homotopy. These are tests of a proposed common-source relation, and
supply no further class of proved moment vanishing.

### Synthesis coverage and stopping judgment

The combined November 30 integration examined all ten framework accounts
conceptually through the map, catalog and framework statements, following
proof owners where a changed comparison depended on exact hypotheses.
The six independent review perspectives covered correctness, geometry,
generality, literature, explanation and the research picture; their precise
reconstruction scopes remain at the owning arguments. Existing review was
reused for unchanged mathematics rather than treated as a fresh proof audit.

The integrated account includes the symmetric-power cycle-base isomorphism,
source-to-endpoint recovery and its cyclicity hypotheses, spectral closure
degree tests, all-center low-jet compatibility, and the two independently
verified deductions from comparing them: the simultaneous two-slot
boundary/low-trace control and fixed-cycle variation of endpoint slope
cyclicity. The latter required new proof review before being used here.
The reviewed reduced-quartet blowup control also retains its collective
gluing: an individual no-lift conclusion cannot be applied componentwise.

The synthesis preserves the independent carrier/APic, arithmetic, residual,
root-lift and ancestor questions. It distinguishes normal filtrations along
\(C\), nilpotent quotient flags, disjoint-line source jets and toric
boundary-parameter jets; it does not identify their defect modules.
For UM1, what full translated support of the same actual pair forces on the
first coefficient remains the gap left by finite tests and cycle recovery.
Recovering all embedded realizations is a separate question. Provisional
plane-family, moving-neighborhood and source-parameter comparisons retain the status of
their owners; stable log-family extension, general collision lifts and claims
of external novelty remain unproved where stated.

The final synthesis tested the new differential and cyclicity results against
the first-jet product identity, unrestricted residual controls, the
Hilbert-symplectic lift and central-CI converse, joint endpoint liaison and
opposite-chain equivalence, and the curvilinear normal-replacement boundary.
These comparisons distinguish the source-map germ from the cycle, isolate
the lost multiplicity factor, and show why none of those older maps supplies
the remaining whole-cycle constraint. A further full framework pass supplied
no additional justified implication. Carrier/APic, arithmetic, residual and
root-lift questions retain their distinct hypotheses and owners.
The [resolved conic-pencil comparison](../../literature/cuspidal_periods_relative_classes.md#transferable-argument-2-relative-koszul-classes)
shows that its supported relative Koszul class is already equivalent to
the known framed norm before pushforward. Even the exact weighted
plane-section pattern of a sole translated support can have nonzero
additive class in an actual plane CI. A comparison across planes needs
compatibility from one fixed global pair. The
[marked cusp class](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)
is defined for every weighted Chow spectrum. The actual equations give
a norm on the normalization in all cases. Descent across the cusp is the
missing source relation. The fixed cubic construction tests one route:
the mate produces a disjoint divisor, with successive contact blowups at
a double mark. The universal formulation also permits a source argument
through a modulus-compatible norm or an independent torsion relation.
The [pole and coalescing modulus comparison](spectral_cusp_pole_and_addition.md)
identifies this class with the pole residue on the actual graph and
retains it as a divided difference when two spectral marks merge.
The fixed longitudinal node records the actual fourth-power norm
of the framed transition. Known actual norms generate the ordinary
cusp ring after completion. Higher logarithmic coefficients can
all be nonzero on the same actual pair.
The [framed torsion comparison](framed_norm_torsion_coalescence.md)
rules out a torsion section for a fixed nonempty cycle when one
spectral mark is fixed. Moving both marks yields a finite
correspondence, and a non-diagonal branch through coalescence
is equivalent to ramification of the actual norm. The endpoint
algebras of a balanced cubic–quartic source can have different
embedding dimensions even though its framed determinant has
that ramification.
The [moving-cut calculation](spectral_cusp_pencil_descent.md) gives
the exact fixed-base-point correction to the carrier norm. It also
provides ramified slices through the crossing for every actual pair.
For the binomial quartet, pointwise descent fails on general transverse
slices and holds on those ramified slices. The aggregate norm is the
same in both calculations. Ordinary descent of the full pencil or even
the full endpoint intersection is a separate, stronger condition.
The [fixed-cut identity and normalized divisors](ramified_slice_norm_and_endpoint_divisors.md)
show that the normalized ramified norm is unchanged by carrier row
replacement to all orders. The carrier divisor can have both signs
over one endpoint, and fixed pushed endpoint divisors allow nonzero
individual mixed jets. The [two-endpoint contraction](spectral_cusp_endpoint_contraction.md)
has a different cusp period from the weighted Chow divisor of an actual
balanced pair. The [residual separator](paired_residual_endpoint_bound.md)
uses the two actual thick attachments to force an eigen-equation
when its conormal degree bound holds. That gives zero mixed jet in
this range from the original ideal.
The [separated longitudinal cut](separated_longitudinal_cusp_cut.md)
constructs the actual disjoint-branch model by ordinary blowups
and pushes both strict endpoint cuts to the weighted spectral divisor.
Their relation compares that divisor with itself. The two original
endpoint Cartier ideals recover the weighted period upon keeping the
frames of the factorable pencil; an unmarked first-order pencil shift
preserves the ideals and changes the framed norm. The
[paired conormal argument](paired_conormal_endpoint_separation.md)
uses a different feature of the same attachments, the complementary
directions of the shared cubic, to improve the actual eigen-equation
range.
The [embedded endpoint comparison](two_endpoint_cut_frames.md)
shows that the two static embedded cuts already determine the
framed first moment. Thicker cuts by \((zw)^\ell\) determine the
first \(\ell\) power sums. One-end scaling symmetry forces descent
without a residual degree bound. The [joint endpoint exchange](matched_endpoint_exchange.md)
forces all \(\ell\) moments through the opposite-end residue sign.
There are actual high-residual examples with this joint exchange and
trivial diagonal stabilizers on both plane cuts.
The [middle-coordinate reflection](framed_cusp_middle_reflection.md)
acts on the residue of the first normal rows and fixes the two
endpoints. The example has different normal-row ranks at the
two cuts and has no block-monomial symmetry.
The [nilpotent endpoint comparison](nilpotent_endpoint_reflections.md)
identifies local covariance sufficient to kill the linear ambient
Jacobian response. It gives an actual two-endpoint framed lift
over the first-order base and a balanced control without any such
bare lift. A proper quotient of the special algebra erases the
socle carrying the residue. The [mixed Jacobian transfer](endpoint_jacobian_transfer.md)
computes the marked residue on that control without a reflection.
The two local responses follow by transferring the ambient minor
from the smaller binomial complete intersection. For nested
translated complete intersections with uniform multiplicity ratio,
relative trace gives the same transfer for all ambient minors.
Compatible cuts on a common proper pair can have a nonzero mixed
residue at every thickness if the entire translated-support hypothesis
is dropped.
The [intrinsic eigen-cut comparison](intrinsic_eigen_cut_precision.md)
uses a transverse determinant to sharpen determination to
\(3\ell-1\) moments, with actual examples attaining the bound.
The [single-factor shear](factorable_frame_shear.md)
cannot yield a flat first-order image of an actual source:
the plane-cut derivation test is incompatible with its endpoint
lengths \(m,3m\). The [tilted endpoint jet comparison](tilted_endpoint_conormal_jets.md)
uses the actual common-normal directions to force additional
degree-eight and higher-index residual cases.
In the [\((6,8)\) simple/double profile with seven supports](paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68),
the original residual is the reduced union of the five doubles.
If neither endpoint has four collinear doubled marks, two joining
lines at each end force residual-cohomology vanishing and \(M_1=0\).
On the remaining configurations, the [coprime sign-conjugate link](marked_pairing_rao_socle.md#the-auxiliary-plane-cut-dichotomy)
has general off-line length two or zero. The line section is Cartier
and the plane ratio is a unit along it in the length-two case. In the
length-zero case there is one excess root, where the line section is
non-Cartier and the ratio is nonregular. The even degree-two Rao
socle-to-head image and the actual mate's effect on any surviving
class remain open, as does realization of these configurations.

The [relative invariant carrier audit](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
identifies a normalized quartic-carrier mate chart with the
Picard-zero locus, including nonreduced parameter directions.
The [Cartier boundary calculation](../../literature/cuspidal_periods_relative_classes.md#cartier-limits-in-the-invariant-mate-chart)
shows that Hilbert limits in this fixed divisor class stay Cartier
and computes the allowed local orders at the conductor. The fixed
class comes from the invariant mate proof for this chart.
The [exact crossed-parity incidence](sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
has fixed reduced support throughout its translated locus. At a
nonzero-moment source, each curve component of that locus is a whole
fixed-Chow hyperbola and forces an actual balanced subcycle. Without
a balanced subcycle the reduced incidence is finite in this family.
In the sole-support case there are at most \(a+b\) geometric
parameters. The bound concerns scalar rescalings of the two
nonstandard parity rows. The general source incidence and cusp
descent remain open.

The [marked residual complex](marked_residual_complex_comparison.md#central-specialization-is-not-recomputation-of-the-cycle-module)
and the [Rao-socle pairing](marked_pairing_rao_socle.md) concern the same
\(\operatorname{Tor}_1^{k[z,w]}(S/I_Y,k)\). The former locates that module
as the kernel of specialization of the actual Koszul cycles and lifts
the two equation markings into it. The latter explains when the
determinant of the lifted first jets factors through that module.
The square-zero hypothesis kills products with the nilradical in the
first layer, which makes the class independent of representatives.
At higher nilpotence the same specialization kernel still exists,
and the [restricted products](higher_nilpotent_marked_pairing.md#5-the-exact-failure-for-general-marked-nilpotents)
measure exactly what can survive a change of representative. The direct
colon sequence explains the underlying module. The differentiated
identities earn their place by exhibiting the actual markings and the
central multiplier that a surviving source argument must control.

The [quartic support-space result](quartic_three_support_vanishing.md)
turns an equation-space restriction into a proper full invariant limit
while preserving the entire original cycle. This applies in every mate
degree when there are at least three distinct supports. The
[two-support reduction](two_support_quartic_source_reduction.md) retains
the exceptional common-cubic forms, where the same conclusion from an
extreme component is unavailable. The quartic proof therefore explains
why spanning enough distinct full Chow marks matters to the *actual
equation*, even when the multiplicities are large. The cubic and
quartic conclusions cover simple/double sources of smaller degree
at most four. The
[sign-linked projection-line proof](marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
covers the whole range \(b\ge2a-2\), including every simple/double
source of smaller degree five. Two classical links are essential:
they put the marked classes in degrees \(0,a-2\) on the auxiliary
residual, and the projection-line length makes the two planes cut
the same divisor there at equality. Their ratio either annihilates
the smaller socle or places both marks in a cyclic module.

Fixed-Chow source curves explain a different feature.
[The complete-pencil comparison](chow_source_parameter_geometry.md#what-a-complete-moving-pencil-forces-on-every-mate)
uses the negative degree of the mate line to determine the fixed
base of the lower system. When the lower image is a pencil, the
exceptional divisor and the resultant degree force the mate to be
a power of another member. The related square extraction recovers
the embedded ideal under the all-double and complete-family hypotheses.
The plane-ratio argument applies without a complete family.
Revisiting their apparent quintic test yields a stronger elementary
conclusion: [an actual quintic generator can have at most four supports](chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports),
with arbitrary multiplicities. Five supports force either a forbidden
reduced \((4,5)\) CI or an irreducible extreme quintic whose invariant
limit has a plane factor by the vertex test. Thus the entire quintic
simple/double locus is empty. This uses the older bidegree-specific
exclusion in the small-degree geometry while leaving the general
complete-family and liaison conclusions in force.

The [cofactor comparison](whole_cycle_cofactor_transfer.md) now gives a
geometric limit to a stronger proposed explanation. On an integral
carrier regular along the supported generic points, the fixed-cycle mate
space is at most a line and generic cofactor division always holds.
The local failure is confined to the singular locus of the conjugate
carrier. If that failure vanishes, liaison identifies the lifting
group at twist \(2a-4\) on a linked scheme. Under generic order-one
marking it is the pure truncation to multiplicities at most two.
The independently reconstructed balanced \((12,16)\) control has a
nonzero local cofactor defect. It separates vanishing of the marked
evaluation on the actual class from regular interpolation of that class.
A classical divisor-existence theorem on the chosen carrier addresses
the original mate and gives no such interpolation theorem.

The [divisorial Fitting comparison](../../literature/chow_realization_connections.md#the-actual-cusp-graph-and-its-divisorial-fitting-ideal)
gives a second local extension problem, on the intermediate spectral
carrier. It takes the actual graph to the ideal of the pure weighted
divisor, including all collision weights. Its local invertibility and
the marked residue on the original CI detect the same scalar.
The two extension objects are different. The cofactor defect depends
on a chosen carrier and marking and can be nonzero even at a Cartier
cusp image. The cusp Fitting class is fixed by the weighted spectrum,
and duality of the graph preserves it. The paired comparison therefore
needs a relation from the original equations before either local
description supplies vanishing. The [collision control](marked_cusp_trace_modules.md)
with opposite nonzero kernel and quotient traces tests whether a
proposed relation retains the extension between pieces.

The [current research choice](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
starts with a possible relation between the cusp conductor and actual
quadric attachments over moving Chow configurations, in all
multiplicities. The simple/double conormal and sign-link comparisons
provide bounded tests of what a more general relation would retain.
Full intrinsic degenerations
retain different objects again. The quartic proof gives a situation
where an actual limit stays in the proper CI locus. The non-ACM
pure-hull controls give one where even fixing the pure curve and
Chow cycle leaves endpoint corrections to be retained. Results about
normal orders, inverse root support and integral traits enter through
their precise hypotheses available on a proposed source, with no
general identification of their defects. UM1 and unrestricted
characteristic-zero STCI remain open.

In the final cross-framework pass, the successful sign-link was
compared with both the fixed-conormal Quot of the full intrinsic
limits and the cusp Fitting class. The limits retain a quotient and
its embedded corrections but supply neither of the two graded
liaison identifications. The cusp graph retains the weighted
divisor class but has no constructed map to the marked Rao pair.
Conversely, the plane-ratio proof uses equality of the residual degree
with the length of its intersection with the projection line.
Below the critical mate degree, a general plane can have additional
intersection length and the ratio need not extend. This is a
geometric failure of the argument, rather than a missing
re-evaluation of the scalar. Higher nilpotence also changes the
pairing before this comparison could be used.

The independent correctness and geometry passes reconstructed the
linkage, the critical degree and the complete-family proofs. The
editorial pass kept the weighted Hilbert–Chow and actual equation
residue arguments for the different information they explain.
The literature pass compared the conductor and resultant inputs
with the actual objects, including the limits of a square
presentation. The connections and research-picture passes traced
the changed coverage to the affected frameworks and reassessed the
bounded source question against the broader cusp alternative.
The subsequent pass through those relationships changed neither
coverage nor the choice of question. Earlier proof and exact-replay
evidence remains scoped to its owners.

The December 2 deep dive used the six review perspectives to compare
both new bounds with the actual source incidence. The one-plane
Koszul class, fixed-cycle Chow differential and cusp attachment
divisor provide no extension to arbitrary source directions. The
Cartier limit argument uses the line bundle supplied by the invariant
mate. These comparisons narrow the available probes while leaving
the general same-equation implication as the leading question.
