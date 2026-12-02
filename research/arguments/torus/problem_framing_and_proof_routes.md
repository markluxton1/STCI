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
the second locus from the actual image would suffice for STCI. UM1 excludes
the third. The extra content of UM1 is a balance law for the positions of
all translates cut out by the same two equations. A counterexample to the
balance law with several supports would refute UM1 and leave the original
sole-support question open. [Exact scope of the image and first coefficient](universal_first_moment_proof_boundary.md#target-and-proved-coverage)

There is evidence for a balance law on genuine families of sources. A
reduced entire cycle inherits sign symmetry on its embedded scheme by
purity. That symmetry also gives vanishing when only one actual generator
is a sign eigenform. Repeated cycles need not inherit the symmetry of
their reduced support, and there are balanced actual pairs without a sign
eigen-equation. This is where a geometric comparison stronger than
symmetry of the support has to enter. [Proved source classes](universal_first_moment_proof_boundary.md#target-and-proved-coverage),
[sign-breaking controls](sign_source_controls.md)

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

**Full-cycle balance needs a relation between different sections.** The
available residue, norm, Chow and cusp comparisons agree on the scalar
to be tested. Already on the one-mark stratum the actual-pair Jacobian
identities would give the nonzero value \(mq\). An ordinary norm relation
holds on the spectral normalization for every actual pair. To get
vanishing one needs a source condition across the first cusp neighborhood,
or a geometric comparison of the opposite embedded plane cuts in the
critical degree. In the successful two-link comparison the same actual
residual supplies both cuts as the same divisor. This gives a section or
ratio before taking the trace. A single plane allows the nonzero class,
and a deformation within one fixed Chow fiber keeps the coefficient
constant. The evidence therefore points to the geometry of the image
and to compatibility imposed by one pair across different slices.
[One-mark identities](full_translated_support_compatibility.md#one-spectral-mark-exposes-the-missing-existence-argument),
[geometric synthesis](geometry_of_translated_intersections.md#3-why-opposite-cuts-sometimes-glue)

## How to compare the remaining routes

- **For general balance, seek a section from the actual pair.** The most
  informative target is a geometric source of the missing comparison of
  opposite cuts, or a transfer of an actual mate to the marked cusp. A
  proof by deformation would also have to control the coefficient on
  each actual image component, with a reason that any limiting source
  still determines it. Flat extension of the cycle, a component merely
  meeting the zero locus, or constancy on fixed-Chow fibers supplies no
  such reason. The already-established norm and trace computations are
  tools to read the resulting section condition. The same source issue
  governs a constructive test of the balance law: every weighted cycle
  already has a lift over the punctured projection base. An actual
  nonzero-moment example must extend with the original coordinates
  generating the algebra and a binary CI at the origin.
  [The central extension requirement](geometry_of_translated_intersections.md#1-projection-separates-the-curves-before-it-asks-them-to-meet)
- **For direct exclusion, use the common quadric where it adds geometry.**
  The ruling argument is an all-degree starting point for understanding
  what worse singularities are forced by an actual mate. Normal
  replacement alone allows higher \(A\)-type points at simple moving zeros
  of the first symbol in the curvilinear regime. Entirely-thick sources
  require control of generically singular carriers. On powers of a smooth
  quadric the two rulings also give a Picard obstruction, but actual
  source modules can have both curve and finite-point defects. A useful
  next comparison would bound the contributions of the actual
  higher-index points to the weighted Cartier intersection, or show how
  the actual two-column ideal controls those defects. The exact intersection
  correction required by a single curve is larger at high degree than the
  minimum needed by a collection filling the ruling capacity. If estimating
  the correction becomes the decisive step, it can be worth returning to the
  singleton directly, where the existing index theorem already excludes
  normal integral carriers with every marked index at most four.
  [The required intersection correction](../carriers/quadric_rulings_and_nodal_carriers.md#consequence-for-actual-equation-families),
  [singleton low-index exclusion](../carriers/normal_carrier_symbolic_torsion.md#6-primitive-symbolic-triple-contradiction),
  [normal replacement and its moving zeros](../carriers/normal_carrier_divisor_geometry.md#47-all-degree-actual-normal-carrier-replacement),
  [punctual extensions on quadric powers](../normal-geometry/punctual_quadric_extensions.md)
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

These comparisons retain UM1 as the active question and give the one-mark
stratum a sharper role in testing actual carrier geometry. Neither generic
high-degree replacement nor another evaluation of the first coefficient
supplies a proof route on its own. The carrier route would move up if a
degree-uniform constraint controlled the worse singularities with their
actual mate, or covered the entirely-thick regime. A source-to-section
construction on the full translated locus would address the stronger
balance claim directly.
