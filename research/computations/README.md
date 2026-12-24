# Exact mathematical computations

Begin with the [mathematical approaches](../INDEX.md) and the
[cataloged Result](../CATALOG.md) or focused proof named below.
The proof explains the object being computed, the hypotheses, and the
implication supplied by its output. A script name, successful run, or recorded
rank does not by itself establish those bridges.

Run the commands from the repository root. Python programs use either the
standard library or SymPy; the explicit SymPy requirement is **1.14.0** for the
checks that specify it. Macaulay2 programs use `M2 --script`. The independent
R-0025 matrix builder also requires a C++ compiler. Read a program's header
before running it. Some programs regenerate saved mathematical data, and
some are bounded exploratory models rather than certificate checkers.

## Mathematical entry points

For the [quartic–quintic Chow fiber](../results/quartic_quintic_ideal_fiber.md#the-tangent-space-to-the-chow-fiber),
run `python3 research/computations/verify_quartic_quintic_chow_fiber.py`.
The specified projective differential minor is \(326\bmod1013\).
This certifies rank at least 84 over the rationals in the 85-dimensional CI space.

For the short-graph diagnostic of the same pair, run
[verify_quartic_quintic_normal_jets.py](verify_quartic_quintic_normal_jets.py)
with standard Python. It reconstructs and checks the \(196\times91\)
normal-jet matrix over \(\mathbb F_{1013}\), rank 84 and seven independent
kernel vectors, and checks rational first- and second-jet identities.
The accepted Result uses the full projective Chow differential instead;
the short-jet calculation does not establish a comparison theorem.

For the [quartic–quintic counterexample](../results/quartic_quintic_nonzero_first_moment.md),
run `sh research/results/quartic_quintic_nonzero_first_moment.support/check.sh` with Singular.
It computes the homogeneous primary decomposition over \(\mathbb Q\) and
\(\mathbb F_2\). The rational fiber has the two parametrized supports with
multiplicities three and two. In characteristic two the replay identifies
one degree-twenty primary component with radical \(I_{C_0}\). The proof
also treats arbitrary odd characteristic and flatness over \(\mathbb Z\).

For the residue and paired-spectrum examples, run
`python3 research/arguments/torus/residue_cycle_and_scheme.support/compute.py`.
The [cycle/scheme proof](../arguments/torus/residue_cycle_and_scheme.md)
owns the binary top-degree algorithm and its exact scope; the
[mixed-spectrum proof](../arguments/torus/residue_moments_and_joint_spectrum.md)
owns the actual quartic controls. The standard-library calculation checks
rational binary residues, Newton sums and a finite Laurent extraction;
it does not prove universal moment vanishing or the general layer theorem.

The equations-to-residue continuation has two exact replays:
`python3 research/arguments/torus/first_jet_source_compatibility.support/verify.py`
and
`python3 research/arguments/torus/second_layer_source_compatibility.support/verify.py`.
Their [first-layer](../arguments/torus/first_jet_source_compatibility.md) and
[second-layer](../arguments/torus/second_layer_source_compatibility.md) proof
owners distinguish general proofs from the checks. The programs independently
reduce multiplication matrices and evaluate binary residues, including a
sextic residual control with the required sole-support scalar and all five
specified trace values. No full-support realization follows from those checks.

| Mathematical question | Proof and computation | Exact scope |
|---|---|---|
| The curve, conormal geometry, and positive-characteristic constructions | [Curve geometry](../arguments/curve/fixed_quartic_geometry.md), [positive-characteristic proofs](../arguments/arithmetic/positive_characteristic_constructions.md); `verify_c0.py` and the [quartic specialization checks](../arguments/quartic_specialization_and_symbols.md#finite-quartic-replay-evidence) | The stated parametrizations and transitions. The positive-characteristic construction and optimality arguments are proved directly in the mathematical home. |
| Quartic carrier mechanisms | [Quartic carrier proof](../arguments/carriers/quartic_carrier_proof.md); primitive obstruction/factor programs, normal-carrier programs and genus-one/genus-two exact checks linked there | Complete arguments require the classification/coverage and descent steps in their proof homes. A determinant or denominator compression alone is not a carrier exclusion. |
| The separate filtered quartic-pair calculation | [Quartic-pair account](../arguments/normal-geometry/quartic_pair_obstruction.md), [R-0022 and its evidence](../results/quartic_44_filtered_exclusion.md#evidence-and-verification); [filtered-contact verifier](verify_44_filtered_contact_2026_10_23.py) | The stated filtered-contact cases; inherited primitive-direction coverage remains a separate mathematical input. The [actual quartic source spaces](../results/quartic_actual_symbols.md) have a separate proof. |
| Filtrations, cancellation, and marked embedding | [Filtration account](../frameworks/formal-normal-geometry/normal_filtration_boundaries.md); `verify_ideal_filtration_*.py`, `verify_delta_conormal_annihilator_2026_10_24.m2`, `verify_delta_rees_equation_module_2026_10_24.m2`, `verify_delta_singular_families_2026_10_24.m2` | Explicit identities, counterexamples and displayed Rees/initial ideals. Finite samples do not establish global equation realization or a general STCI consequence. |
| Prescribed characteristic-two arithmetic lifting | [Arithmetic lifting and exact support](../arguments/arithmetic/z4_lifting_and_deformation.md#exact-computational-support-and-scope), [R-0012](../results/prescribed_z4_arithmetic_nonlifting.md) | The prescribed embedded structure and its integral congruence. The raw-source decomposition checks the corrected residues. |
| Local-cohomology tensor and actual family certificates | [Local-cohomology proof homes](../arguments/local-cohomology/local_cohomology_conormal_geometry.md), [full tensor and finite direction replays](../results/quartic_ancestor_direction_reduction.md#evidence) | The named actual top and seed families, complete affine lower-lift fibers and full tensor identities. A zero of an older denominator is not an existence witness. |
| Degree-fifteen exceptional factor | [Exact dual proof and archived replay](../arguments/local-cohomology/degree_fifteen_obstruction.md#direct-original-tensor-verification) | The saved normalized dual annihilates all 18 original-tensor columns modulo the entire degree-15 polynomial and has target coordinate 72 equal to one for every affine lower lift. |
| Explicit residual curves and fixed-boundary smoothing | [Residual examples](../arguments/residuals/explicit_quartic_residuals.md), [smoothing proof](../arguments/residuals/fixed_boundary_smoothing.md); exact residual/line M2 programs and `verify_ci_fixed_boundary_node_smoothing_2026_10_25.py` | The displayed quartic pairs, geometric smoothness/connectedness, and five independent node parameters in the specified fixed-boundary family. |
| Fixed sextic: geometric theorem and legacy degree-sixteen replay | [R-0025 full proof](../results/ci_fixed_sextic_jet_rigidity.md); [maintained verifier](../results/ci_fixed_sextic_jet_rigidity.support/verify.py) | The sharp all-degree theorem now uses three boundary valuations, not this matrix. The retained independent order-twelve replay still needs its 23-dimensional normal quotient, 969 constants, 286 multiples, good samples and rank 683. |
| Finite generic jets at fixed degrees | [Finite-jet theorem and controls](../arguments/residuals/finite_normal_jets.md) | The Nakayama and degree proof applies to singular integral curves and weighted reducible curves in arbitrary characteristic. The archived program supplies examples and source-coefficient controls. |
| Residual constructions and equation spaces | [Actual global models](../arguments/residuals/residual_global_models.md), [reverse liaison](../arguments/residuals/residual_liaison.md) | The proofs give the sheaf cohomology, attachment maps and stated linkage resolution. |
| Toric quintic centers | [Full inverse-support proof](../arguments/carriers/quintic_toric_center_incidence.md); [exact remaining-center verifier](quintic_toric_remaining_centers.py) | Projection resultants and all specialized fibers on the last exceptional finite locus. The proof combines this with the marked-source classification and other boundary checks. |
| Elliptic double inverse | [Characteristic-zero line proof and replay](../arguments/carriers/elliptic_double_inverse_construction.md#the-characteristic-zero-center-line), [finite-field candidate search](#elliptic-double-inverse-candidate-search-over-f5) | Every geometric parameter on the stated characteristic-zero line and, separately, 1,250 rational parameter tuples in the reduction at \(i=2\) over \(\mathbf F_5\). |
| Projection and elliptic gluing | [Projection proof and evidence](../arguments/carriers/projection_and_elliptic_gluing.md) | Exact incidence, local contact, inverse-image and Picard gates for the stated targets. |
| Mixed contact and additional sextic ranks | [Mixed-sextic contact](../arguments/residuals/residual_contact_cycles.md#mixed-sextic-contact-exact-family-and-residual-consequences); archived [Macaulay2 contact checker](https://github.com/markluxton1/STCI/blob/0a35730b2f5e046705b8a7570ebc52c2a726da52/research/computations/stci_mixed_contact_2026_10_29.m2) and [sextic jet calculations](https://github.com/markluxton1/STCI/blob/5484e6f7760cee5f5512c01529856910007151e7/research/computations/stci_search_sextic_jets_2026_10_28.py) | Uniform polynomial matrix arguments and named finite sextic-source ranks are distinct. The archived Python program imported the historical R-0025 arithmetic implementation. |
| Root pencils and collision scales | [Geometric pencil](../arguments/torus/root_pencil_geometry.md), [arithmetic collision](../arguments/arithmetic/arithmetic_root_collision.md); root-pencil, eight-component and root-collision verifiers | Displayed actual families, contact/conductor controls and residue-sensitive valuation calculations; no invariant of every containing pair is asserted. |
| Embedded quotient descent and full sextic toric limits | [Quotient image proof](../arguments/torus_embedded_quotients.md), [sextic configurations](../arguments/torus_sextic_residuals.md); [Argument-owned verifier](../arguments/torus-sextic-controls.support/verify.py) | Standard-library exact endpoint ranks in the stated characteristics, homogeneous source ranks, polynomial identities and cycle/HP checks. The general image, purity, flatness and full-initial-ideal arguments are proved in the mathematical homes. |
| Moving quadratic conductor | [R-0078](../results/moving_quadratic_conductors.md), [homogeneous jet map](../arguments/linkage/moving_quadratic_covers.md#the-homogeneous-jet-test); `moving_quadratic_conductor.py` (SymPy 1.14.0) | The explicit osculating cone and the conductor length three and unique moving linear kernel for the ribbon \(2C_0\subset Q\). This control does not itself realize a supported CI. |

For a supplied proper pair over \(\mathbf Q\), the [Macaulay2 endpoint line test](../arguments/torus-sextic-controls.support/endpoint_line_test.m2)
computes the first-layer kernel length and the full flat cycle coefficient
at the generic point of the disjoint coordinate line in either direction.
That coefficient bounds the moving residual degree. [Proof and usage](../results/endpoint_equation_torsion.md#test-on-supplied-equations).

The focused proof homes identify further companion programs where they supply
an independent construction, a separate argument, or necessary exact support.
This table is an entry route, not a proposed all-program execution suite.

## Checking important saved certificates

The fixed-sextic independent builder reconstructs its finite matrix and
checks every known carrier multiple:

```sh
python3 -B research/results/ci_fixed_sextic_jet_rigidity.support/verify.py
```

The verifier prints the prime, good samples, rank, kernel dimension and
matrix hash. The [Result's evidence section](../results/ci_fixed_sextic_jet_rigidity.md#exact-evidence-and-independent-verification)
records the proof linkage and the historical and consolidation replays.

The fixed-boundary smoothing check reconstructs the actual quartic source,
its gradient node functional and all five tangent witnesses:

```sh
python3 -B research/computations/verify_ci_fixed_boundary_node_smoothing_2026_10_25.py
```

The [saved witness JSON](ci_fixed_boundary_node_smoothing_2026_10_25.json)
contains the global monomial basis, exact rational perturbations, pivots and
ranks. The formal/étale-local smoothing interpretation additionally uses the
node-family argument in its proof home.

### Elliptic double-inverse candidate search over F5

The [finite-field search](../investigations/stci-equation-search/elliptic_centers.m2)
reduces the [four section rows](../investigations/stci-equation-search/elliptic_rows.m2)
at \(i=2\) over \(\mathbf F_5\). It tests both smooth rational parameters
\(\mu=2,3\) and all \(5^4\) lift tuples on each quadric. For each tuple a
Gröbner basis tests whether the full inverse ideal (7) contains one in the
specialized ring. Every off-curve geometric projective point has a
representative on \(Q_0=1\) after rescaling over the algebraic closure.
On this chart the four inverse equations also vanish at a basepoint.
All 1,250 ideals were proper, so every tested tuple fails the combined
basepoint-free and full inverse support requirement. The calculation
gives no exclusion for characteristic-zero parameters or for nonrational
parameter tuples in the reduction. [Proof of the support requirement](../arguments/carriers/elliptic_double_inverse_construction.md#5-fiberwise-support-and-actual-descending-equations).

```sh
M2 --script research/investigations/stci-equation-search/elliptic_centers.m2
```

## Marked character and collision controls

```sh
python3 research/computations/verify_STCI_characters.py
python3 research/computations/verify_STCI_collision_moments.py
python3 research/computations/verify_collision_smoothing.py
```

These exact rational/algebraic checks verify the explicit weighted
character example (including Hilbert vectors and plane degrees), the
two sextic--octic group comparisons, and separation of the twelve marks
under the displayed smoothing. General claims use the proofs in
[marked characters](../arguments/torus/marked_character_and_residual_tests.md),
[framed restrictions](../arguments/torus/framed_collision_restrictions.md),
and [actual smoothing](../arguments/torus/actual_collision_smoothing.md).
The checks do not establish unrestricted realization.

## Historical computation artifacts and current scope

Some proof homes cite exact data or certificates at pinned commits rather
than carrying a second copy. A pinned reference preserves the source, but
does not supply a replay environment in the current tree. A reference to a saved witness, dual coefficient,
Taylor array, or other validation export in an older research note is historical
unless its current availability is separately confirmed.

The [H2 monic ODE account](../arguments/carriers/extracted_quintic_h2_monic_ode_and_open_incidence.md)
records the export construction. Replaying it requires the historical
coefficient inputs, including the seventeen-equation and domain-polynomial
exports, or their regeneration.

The distinct H3 multiplicity-four and support32 coefficient certificates were
also retired. Their identities, hypotheses, and qualifications remain described
in the [H3 argument](../arguments/carriers/quintic_h3_support_exclusion.md), but the large saved columns and the former
multiplicity/support32 generator program paths are not available in the current
tree. Treat computer-certified identities as historically verified claims, not
as newly established independent symbolic proofs.

Retained mathematical methods and statements should be distinguished from
historical execution evidence. The project does not require retaining every
saved coefficient or certificate to preserve the mathematical research.

## Structural checks

The repository's existing validators check records and navigation, not
mathematical correctness:

```sh
python3 -B research/computations/validate_records.py
python3 -B research/computations/validate_result_records.py
python3 -B scripts/check_markdown_links.py --anchors
```

Both record commands require the pinned PyYAML dependency in
`scripts/requirements-research.txt`; `validate_records.py` is the compatibility
entry point for the shared legacy/new-schema engine. Verification status belongs
with the mathematical statement: distinguish a proof, a saved exact witness,
a source inspection and an actual rerun. None implies an unrestricted STCI
answer or an unperformed computation.

For the [moving resultant proof and controls](../arguments/torus/moving_orbit_resultant.md#actual-pair-controls-and-exact-replay), run `python research/computations/verify_moving_orbit_resultant.py` (SymPy, exact rationals). It checks the quartic–quintic moving factorization at four points and its slice line resultant, cubic lifts for mate degrees 4, 8, 12, and the equal-degree scalar formulas at two specializations with distinct log-zero counts. These are bounded replays, not the general factorization proof.

For [sharp arrangement generator degrees and bounded generic counts](../arguments/torus/sharp_arrangement_generator_degrees.md#exact-bounded-minimal-generator-counts), run `python3 research/computations/verify_arrangement_generators.py` (Python 3.8+, standard library). It checks evaluation and coordinate-multiple ranks modulo 1,000,000,007 for all 96 partitions of lengths 1 through 9; the nonzero minors justify generic characteristic-zero rank for the specified model. The all-m generator bounds have a separate written proof.

For the [pooled coefficient gap theorem](../arguments/torus/pooled_equation_gap_certificates.md#exact-rank-window-certificate),
run `python3 research/computations/verify_stci_equation_spaces.py`
(SymPy). It regenerates [the 82 exact rank-window certificates](STCI-equation-space-rank-certificates.json)
for the powered quartic–quintic example with nonzero shear. The
computation checks nonzero monomial minors and the augmented larger
minor ranks; it does not recover the withdrawn exact splitting tables.

The [geometric Chow tangent proof](../arguments/torus/quartic_quintic_relative_chow_tangent.md) independently proves the characteristic-zero scheme-fiber result using the necessary full-Chow-fixed plane section and dual-number linkage. The short-graph replay remains its own diagnostic, not a general comparison theorem.

### Embedded triple and weighted fivefold controls

Run from the repository root:

```sh
python research/computations/verify_triple_quartics.py
python research/computations/verify_fivefold_trace.py
```

Both original SymPy verifiers replay exact arithmetic. The
[triple interpolation proof](../arguments/residuals/triple_quartic_interpolation.md)
uses the rank/nullity and norm certificates on its specified strata.
The [weighted trace proof](../arguments/residuals/fivefold_weighted_trace.md)
uses the moving-direction ideal equality, resulting cubic through order
two and constant-direction mixed residue. These are bounded proof-bearing
calculations, not arbitrary-degree evidence.
