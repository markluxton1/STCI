# Finite determinacy, uniqueness, and the distinct root-tower positivity regimes

Two different positivity regimes occur in the root literature. For a moving pure power m^r with direction line M of degree -e, the first-relation correction bundle is Q_k=H^(-k)⊗M^(-(r+k+1))⊗Sym^(r-1)V. On P1 it is O((r+k+1)e−lambda*k)^r. Vanishing of H1 constructs compatible **first-principal-relation** jets, but the final truncation ideal has extra generators and need not be Gorenstein or two-generated. The later coprime relation has a separate degeneration cost. This is a constructive formal mechanism, not evidence that all first relations are obstructed.

For a fixed finite-type family of full roots of class(epsilon,r), the [uniform tower proof](../../arguments/spectral/uniform_root_towers_and_inseparable_bridges.md#2026-10-15-generalization-uniform-root-tower-finite-determinacy) instead uses lambda>3epsilon to make every H0 correction space zero, even on singular/nonreduced roots. Here epsilon is the coefficient-map degree of the whole first relation; for a pure power it equals r*e. Uniqueness lets every obstruction stage be a closed subscheme of **one** finite-type coefficient space. Noetherian stabilization then gives an existential finite stage for that fixed family. It does not produce its value, and one equality of adjacent stages does not prove there are no later equations. For C0 and epsilon=r=2 the obstruction ranks are12m−8, so ranks4 and16 are the first two stages of this single tower.

The [intrinsic finite-family proof](../../arguments/spectral/finite_root_families_and_smooth_obstructions.md#2026-10-15-generalization-intrinsic-finite-root-family) removes a split-normal presentation by using a smooth proper family Z/S of connected Cartier root curves and the actual line N_(Z/E)⊗O_E(-mE)|Z. If nu=deg O_E(E)|Z exceeds max(Z²_E,0), its degree Z²_E−m*nu is negative for allm≥1. Relative perfect cohomology then retains uniqueness over nonreduced parameter bases. Smoothness is essential to that degree argument; it is a different sufficient hypothesis from the balanced rational theorem that permits nonreduced roots.

The common mechanism is uniqueness of **embedded ideals**, with equation units treated as presentation changes. A formal stable locus can be nonempty; to exclude it one needs a further argument such as smooth-root algebraization and incompatible degree bounds. To construct an STCI one still needs actual global two-equation realization and sole support. These are separate uses of the finite-tower result, so both constructive and obstructive directions remain visible.

The prime-to-p root restriction is proved directly in [the full spectral owner](../../arguments/spectral/spectral_torsion_and_syzygy_splitting.md#prime-to-characteristic-spectral-descent-excludes-repeated-moving-components). It implies that an actual saturated moving-pure-power generic-CI presentation on the rational base, if it exists in characteristic \(p\), must have its later initial-generator degree s divisible by \(p\). The [distinct apolar shortcut](../../arguments/spectral/moving_power_second_relation.md#positive-characteristic-reach-of-the-pure-power-mechanism) applies to arbitrary smooth projective base curves when \(p>s\). These are reviewed source-level extensions, not changes to R-0009/R-0011 scope.

The [intrinsic arithmetic owner](../../arguments/arithmetic/arithmetic_root_collision.md#embedded-primitive-towers-gluing-arithmetic-variation-and-actual-pairs) connects this discussion to three broader embedded mechanisms: the primitive-stage obstruction hierarchy with its fixed lower ideal, comparison of two marked quadratic neighborhoods by their actual derivations/transition difference, and defect-twisted vanishing forced by an actual equation pair. Its counterexamples show that generic primitivity need not globalize and that the same conormal bundle can support different embedded obstruction classes. These are comparisons of marked neighborhoods and actual source maps; the conormal splitting alone is not their entire input. The arithmetic divided-power interpretation retains its stated comparison hypotheses.

## Which roots come from actual pairs?

For the fixed quartic over an algebraically closed field of characteristic
zero, [R-0005](../../results/smooth_root_formal_obstruction.md)
combines finite stabilization with the all-order obstruction. For each
fixed \(r\ge2\) some finite stage of the smooth \((2,r)\) family
is empty. There is no effective stage here. A sufficiently large gap
is excluded for a **proper sole-support pair** by
[R-0006](../../results/actual_ci_smooth_root_bridge.md) when

* both forms have order \(r\) and their symbols jointly generate the
  saturated first relation everywhere,
* the **full** generic ordinary initial ideal is a CI of coprime
  binary forms of degrees \(r,s\) with \(\ell=s-r\ge2\), and
* the full \((2,r)\) Cartier root is smooth.

The strict ideal \((h,t^\ell)\) with \(t\) exceptional gives embedded
lifts through order \(\ell-1\). This leaves smaller prescribed gaps
undecided by the all-order obstruction alone. Compare
[finite realization for a different root class](../equations/exceptional_tower_degree.md#realizing-a-given-finite-tower),
where the tower is **supplied** and the equations are chosen afresh.

### Two hypotheses for the strict-carrier rank argument

For the [comparison with the other carrier tests](../carriers/singularities_and_exceptional_cuts.md#two-hypotheses-for-the-strict-rank-argument)
keep the following normal hypotheses explicit.
The [strict-carrier argument](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md)
and its [independent local review](../../investigations/contact-and-singular-carriers/review/strict/review.md#strict-transforms)
remain investigation-level. For a proper sole-support pair of degrees
\(a\le b\) there are two routes to its rank comparison.

1. Both orders are at least two and the **whole scheme cut** of the
   two individual strict transforms on \(E\) is integral.
   [R-0153](../../results/integral_exceptional_cut.md) gives equal
   orders and the local power description, even on a singular cut.
2. The full generic ordinary initial ideal is a CI of coprime binary
   **forms** of degrees \(2\le e<s\), and the actual degree-\(e\)
   kernel is a line subbundle. [R-0093](../../results/local_exact_order_normal_flatness.md)
   gives fiberwise coprimality. Local lifts of initial generators
   generate by initial reduction and Krull intersection. Divide both
   pullbacks by \(t^e\). The higher generator divided by \(t^s\) is
   a unit along the first root, leaving \((h,t^{s-e})\). Positivity
   of both multiplier degrees and joint generation force both displayed
   orders to be \(e\). The [Picard criterion](../../results/spectral_root_picard_criterion.md),
   [moving-root obstruction](../../results/moving_nonreduced_spectral_root_obstruction.md)
   and [doubled-divisor test](../../results/doubled_divisor_picard_injectivity.md)
   on \(E\) give reducedness for positive movement. At zero movement
   the [constant-relation obstruction](../../results/constant_first_relation_lifting.md)
   applies since \(s-e\ge5e/4\). The full root can be reducible.

In either case the proposed conclusion is \(a<b\) and a
positive-dimensional singular locus of the smaller strict carrier
through a multiplier zero, with a singular curve downstairs distinct
from \(C\). The [vertical-component comparison](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md#where-a-nonisolated-singularity-must-go)
is needed for the last assertion. The second route gives no automatic
extension of separate signature, repeated-multiplier, singular-cut
or equal-degree derivative estimates.
