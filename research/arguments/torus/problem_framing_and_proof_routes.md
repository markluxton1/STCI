# What the problem asks and where a proof could enter

The quartic STCI question asks whether two homogeneous hypersurfaces can
have precisely that curve as their common support. Every such pair yields
an actual embedded complete intersection with cycle \(m[C]\). The
translated family gives two larger loci of cycles to test:

1. Cycles \(m[C_i]\) supported on one translate. All translates are
   projectively equivalent.
2. Cycles supported on translates in one smooth quadric of the spectral
   pencil \(vxy-uzw=0\). One mark can carry several different translates.
3. Translated cycles with nonzero \(M_1=\sum_i n_i u_i/v_i\).

These loci are nested. In the second one the common mark \(q=u/v\) is
nonzero and \(M_1=mq\), which is nonzero in characteristic zero. Excluding
the second locus from the actual image would suffice for STCI. The
[quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) places the actual image in the third locus with two distinct
spectral marks. It refutes UM1 and leaves the one-mark and sole-support
questions open. [Exact scope of the image and first coefficient](universal_first_moment_proof_boundary.md#target-and-proved-coverage)

Balance holds on genuine families of sources. A
reduced entire cycle inherits sign symmetry on its embedded scheme by
purity. That symmetry also gives vanishing when only one actual generator
is a sign eigenform. Repeated cycles need not inherit the symmetry of
their reduced support, and there are balanced actual pairs without a sign
eigen-equation. The embedded symmetry of the source governs this positive result. [Proved source classes](universal_first_moment_proof_boundary.md#target-and-proved-coverage),
[sign-breaking controls](sign_source_controls.md)

In characteristic different from two, every quintic generator \(G+LF\)
of the explicit ideal has only the weight vectors \(j(3,2)\). A second
weight direction would give a singleton mate by division of sections.
Its restriction to the other quartic has forced endpoint orders which
exceed its degree. This rules out a singleton on any of these generators
and gives a contact test for other carriers through two translates.
[Endpoint contact proof](quintic_endpoint_contact.md)

## What the geometric comparisons change

**A shared quadric provides an independent constraint.** Its two rulings
give the same asymmetric class \((1,3)\) for each translate on it. A
degree-\(a\) actual carrier has room for at most \(a/3\) of these distinct
curves. The other equation makes the weighted sum into a Cartier divisor
of known degree on that carrier. If the carrier is smooth or nodal along
the support, the adjustments to the intersection numbers allowed by the
nodes and the gradient zeros fall strictly short of the Cartier requirement.
This excludes the one-mark stratum with such a carrier in every degree
and for every choice of multiplicities. It needs no formula for the
moment. In the singleton case the existing normal-carrier index theorem
already excludes ordinary nodes. The new point is the constraint on the
weighted sum even though its different curves can have different local
classes. [The ruling proof](../carriers/quadric_rulings_and_nodal_carriers.md),
[existing singleton index proof](../carriers/normal_carrier_symbolic_torsion.md#ordinary-nodes-along-c0)

For two sextics, the [one-mark result](../../results/sextic_single_spectral_quadric.md)
identifies the one-mark and single-support loci among entire translated
pairs, including singular carriers. On the marked locus the full
[Jacobian class](marked_first_moment_feasibility.md#what-the-equations-can-test-before-factoring-the-cycle)
detects precisely that fiber. Its scalar residue can lose the distinction
between different marked divisors under cusp addition.

**An auxiliary Cartier divisor can have the wrong class.** A general
high-degree carrier through an actual lci curve makes the curve Cartier.
The local reason is that there are two directions in the conormal fiber
and only a curve of points over which a section must avoid zero. For a
global pair \((F,G)\), a general carrier \(AF+BG=0\) also contains the
coefficient intersection \(A=B=0\), disjoint from the actual CI. Its
positive hyperplane degree shows that the CI divisor class is independent
of the hyperplane class. This separates the literal Cartier assertion of
Brevik–Nollet's Conjecture 5.9 from the polarized requirement on the
original mate. Their Picard rank-one theorem concerns the larger system
through an ordinary power of a curve ideal. The same authors' earlier
class-group theorem for a reduced base gives an independent support-class
basis on a very general carrier. Both generic theorems leave the special
mate-bearing locus to be studied. [The Cartier and polarization proofs](../carriers/general_carrier_through_lci.md),
[thick-base theorem](https://doi.org/10.1017/nmj.2026.10139),
[reduced-base theorem](https://arxiv.org/abs/0806.1243)

For a sole-support intersection on the fixed quartic, such an auxiliary
carrier must be singular somewhere on the curve. In fact the whole
multiple scheme cannot embed into any smooth quasi-projective surface, or
into a single smooth surface in its original ambient formal neighborhood.
[Intrinsic polarization and surface models](../../results/smooth_surface_model_obstruction.md).

**Full-cycle balance needs a relation between different sections.** The
available residue, norm, Chow and cusp comparisons agree on the scalar
to be tested. Already on the one-mark stratum the actual-pair Jacobian
identities would give the nonzero value \(mq\). An ordinary norm relation
holds on the spectral normalization for every actual pair. To get
vanishing one needs a source condition across the first cusp neighborhood,
or a geometric comparison of the opposite embedded plane cuts in the
critical degree. In the successful two-link comparison the same actual
residual supplies both cuts as the same divisor. This gives a section or
ratio before taking the trace. A single plane allows the nonzero class, and the quartic–quintic
counterexample realizes it with a global pair. A deformation within one
fixed Chow fiber keeps the coefficient constant.
[One-mark identities](full_translated_support_compatibility.md#one-spectral-mark-exposes-the-missing-existence-argument),
[geometric synthesis](geometry_of_translated_intersections.md#3-why-opposite-cuts-sometimes-glue)

The [cross-framework transfer comparison](actual_pair_to_chow_transfers.md)
follows this missing section through carrier, residual and Chow geometry.
The [relative spectral correction](spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect)
is visible at the coefficient divisor, but the
[actual graph indices](strict_cusp_graph_gap.md#comparing-the-actual-and-canonical-orders-when-the-spectrum-is-cyclic)
vary even with the cycle and the strict cusp gap fixed. This rules out
identifying the two comparisons by their defect lengths. A transfer
should carry the marked section or pairing, not just a numerical index.

## How to compare the remaining routes

For the unrestricted question the [general mathematical comparison](../../investigations/proof-audit/unrestricted-comparisons.md)
starts with the two equations even when their intersection contains
a residual. [Attachment equality](../../results/residual_attachment_and_socle.md)
detects a factorization on an integral carrier, and
[pencil variation](../../results/optimizing_the_socle.md)
bounds the excess attachment for a whole set of possible orders.
The comparisons below explain the roles of the other approaches.

- **Track the marked section when it exists.** Opposite-cut
  comparisons and an actual mate restriction can account for balance
  on particular source classes. The normalized norm and trace also
  apply to the quartic–quintic counterexample, which extends through
  the center with its original homogeneous equations.
  [The central extension requirement](geometry_of_translated_intersections.md#1-projection-separates-the-curves-before-it-asks-them-to-meet)
- **Retain the one-quadric exclusion as a reference.** The nodal
  theorem has uniform degree coverage within its carrier class. The
  proposed extension by enlarging the class has the same feasibility
  problem as the old carrier program. In degree four, normal quartics and
  the three nonnormal sectional genera provided a finite exhaustion. For
  quintics, excluding toric and Gorenstein normalizations still leaves
  cases open. Here a simple moving zero of one generator's normal symbol
  already gives a marked \(A_{m-1}\) singularity with one gradient zero and
  intersection correction \(1-1/m\), with \(m\) the length of the CI.
  The resulting gradient estimate has slack even for a singleton. The
  existing identities already recover the exact Cartier equality for a
  curvilinear singleton on a normal carrier. The local models on the
  fixed quadric have the same residual equations, and any fixed normal
  truncation can agree while the numerical correction varies. The
  [sign cross](crossed_endpoint_residue_geometry.md#moving-a-type-roots-can-be-residue-silent)
  can acquire a branch with zero endpoint residue at such a root, so
  it does not give a pointwise replacement for the ruling correction. This locus is parked: its moment is already known,
  and the residual-divisor comparison on its own gives no new
  condition on an actual source. In the
  entirely-thick case the normal calculation gives no comparison.
  [Feasibility of the correction estimate](../carriers/quadric_rulings_and_nodal_carriers.md#where-the-gradient-estimate-loses-its-force),
  [quartic exhaustion](../carriers/quartic_carrier_proof.md#7-exhaustion-useful-alternatives-and-what-remains-unproved),
  [remaining quintic cases](../../frameworks/carrier-normalization/open_carrier_cases.md#non-toric-non-gorenstein-quintic-normalizations),
  [global restrictions to the same quadric pencil](canonical_quadric_pencil_geometry.md)
- **Use the global reformulations where they supply another constraint.**
  Hartshorne–Polini's coregularity criterion asks for a simultaneous
  condition on the two sections. In the fixed quartic's usual model the
  quadric and a cubic contain an additional double line in their
  intersection, so checking each section in isolation misses the
  common base. In the affine approach, the Mandal–Zinna theorem gives
  two equations under its conormal and torsion hypotheses. The projective
  closure of an affine pair still needs coprime leading forms to avoid
  a curve at infinity. The complement formulation gives an equivalent
  pencil, and its fundamental group permits the coprime multiple fibers
  produced by degree equalization. These comparisons identify precise
  places a new construction could act. Present inputs give neither an
  arbitrary-degree exclusion nor a way to preserve all the imposed
  projective data. [Hartshorne–Polini](https://arxiv.org/abs/1907.05472),
  [affine literature scope](../../literature/README.md#mandal--zinna-published-2026),
  [projective boundary criterion](../equations/global_equations_and_constructions.md#p-007-an-exact-affine-to-projective-boundary-criterion),
  [complement pencil](../equations/global_equations_and_constructions.md#2-the-exact-complement-equivalence-and-its-topological-scope)

Keep the existing one-quadric statements at their proved scope.
The actual CI-to-Chow image on the full translated locus includes
balanced and unbalanced cycles. Transfer criteria retain their scope
on the source classes that supply the required section.
