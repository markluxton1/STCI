# What I chose, what I set aside, and why

## Starting point

I would teach the problem from three proofs. I would start with the multiplication rank for an unspecified pair, the generic marked curve for a specified first equation and the lifting order for an unspecified homogeneous form. I would then develop the quartic exclusion as the first substantial geometric application. I would introduce sign symmetry and degeneration when trying to explain why the original pair has to move. I would keep the long local analyses as references for the statements that actually use them.

This judgment concerns the shortest route back to the mathematics. It does not revise the project’s strategic priorities. I made the selection by examining the mathematical questions and their proof owners independently of the concurrent reassessment.

I asked the same questions of each proposed shortcut.

* Given the output, can one recover homogeneous equations? In which degrees, on which carrier and with which support?
* What does one lose under the operation used to simplify the problem? Can an actual example detect the loss?
* Does the proof work before prescribing a normal direction, a singularity type or a number of components?
* If a computation survives, what specific mathematical inference would fail without it?

I favored an exact equivalence over a longer list of necessary conditions. I retained a necessary condition when it controls an actual source, rules out a whole family or explains a concrete failure of an equivalence. No estimate of the fraction of the repository that could be deleted follows from these choices. A proof with a short corollary may be the only source for a stronger theorem.

## Where simplification paid for itself

### Recovering an ideal from a single line

The [marked dualizing-section theorem](../../results/marked_apolar_realization.md) already contains a decisive insight. One should look for a single functional whose annihilator is the ideal. It has the benefit of requiring actual graded multiplication. Its original test also asks for a binary middle rank and local length bounds. For a singleton I wanted to know what was left of these checks once one retained the full space of homogeneous annihilators.

The key observation was to lift the section on its least surface. Minimality makes the lifted multiplier a unit at every generic point of that surface, including a repeated factor. Its image is an ideal of a smaller curve. The dimension of the annihilator in degree \(b\) now has two contributions, the multiples of the least equation and the sections of the smaller ideal. Strict convexity of the dimensions of polynomial spaces forces the smaller curve to be empty at precisely the required rank. This is why I chose [biliaison](proofs/rank.tex). The same proof gives an explanation of the excess, works on smaller neighborhoods and returns in the analysis of both boundaries.

For equal degrees the numerical question becomes particularly simple. Does the degree-\(n\) kernel ever have dimension two? A class with an equation of degree \(n-1\) already has four independent multiples. Looking only for a rank drop would include those classes. I would keep the original binary pairing for interpolation and the individual lengths for several components. An exponent bounding nilpotence need not bound length by that exponent. A finite rank criterion also gives no bound on the degrees over which one must search.

I retained a [two-target check](checks/ancestor/proof.md) from local cohomology because it tests the simplification on an existing concrete obstruction. Duality turns the remaining quartic-multiplier question into chart moments. Ten necessary rows suffice in place of a larger multiplication tensor, with all exceptional charts kept. This is an application of the method to [the specified direction reduction](../../results/quartic_ancestor_direction_reduction.md). A search over further fixed targets would still leave arbitrary simultaneous ancestors and arbitrary degrees to be explained.

### Keeping the first equation

For a specific carrier the rank theorem can obscure a simpler divisor problem. I chose a [generic pencil](proofs/curve.tex) because the base field \(k(t)\) retains the generic local ring of the marked curve exactly. The pencil has to have integral members everywhere. On the smooth containing quadric a generic plane section admits the required divisor even though the two ruling degrees forbid the mate. A proof that simply restricts to a general plane therefore fails on the first example one would try.

A pencil of cubics follows from a general theorem. I spent the extra argument on quadrics because the cone calculation gives a uniform small cut for **every nonplane integral surface**, including singular carriers, and explains the plane counterexample. There is no degree-dependent choice of sufficiently ample cut. The vertical correction has total degree zero because of a base point. This is what recovers a mate in exactly the original degree. A geometric generic curve over an algebraic closure would allow branch choices over a larger field.

For existence in any degree, positivity on every inverse branch allows taking powers into the conductor. The same shortcut applied to an off-mark unit can be wrong in characteristic zero. The [normalization examples](proofs/torsion.md) retain that distinction. A [general replacement](proofs/surface.tex) removes irregularity and makes numerical equivalence sufficient for the unrestricted problem. Its cost is real. Taking a factor or a power can change the CI and the two degrees. The theorem for a general surface of degree strictly above both original degrees even shows how a mate can disappear when one insists on the original base scheme. I therefore kept the fixed-carrier and free-choice questions separate.

### Recovering an actual form from jets

The [formal geometry program](../../frameworks/formal-normal-geometry/index.md) treats several kinds of neighborhood. Its basic issue is the difference between a section of a graded layer and a compatible system of sections. I chose to compute the least order at which the whole degree-\(d\) section space agrees with the ambient polynomial space. An upper bound without a witness would still leave open whether costly intermediate computations were needed.

The [polar calculation](proofs/jets.tex) uses the rank-three kernel of a first-order map on the dual projective space. Exterior square and duality reduce the unresolved cohomology to an earlier range with elementary vanishing. The section \(x^{d+1}/z\) witnesses the last failure. In the [sextic application](proofs/jetuses.tex) the cutoff gives the final space without the full order-five elimination. I kept four small minors because the final space alone does not locate the first nonzero obstruction. That question has a different answer from eventual lifting.

I did not replace the intrinsic, embedded and surface neighborhoods by a single normal bundle. The [punctual defect of length nine](../../results/minimal_punctual_equation_defect.md) survives even when both individual slices look correct. The [smooth-surface obstruction](../../results/smooth_surface_model_obstruction.md) also has stronger hypotheses than smoothness at the generic point. Both prevent a tempting simplification of the global problem.

### Why the quartic proof belongs in the core

An all-mate exclusion tests whether a simplification survives singularities and the quantifier over the second degree. The [fixed quartic theorem](../../results/quartic_carrier_exclusion.md) is established. [Djaljapayan’s quartic preprint](https://arxiv.org/pdf/2612.26121) addresses every smooth rational quartic. The objective here was a shorter explanation, with no claim to a new exclusion.

The [proposed proof](proofs/quartics.tex) uses the omitted fifth coordinate twice. On a normal quartic and in sectional genus two, it forces irregularity on a cyclic cover. A second character on the normal quartic and a degree-two pencil in genus two give separate contradictions. In genus zero an actual root of the mate gives one extra embedding coordinate. In genus one it is the projection of the doubled curve that bounds the defect. The same conormal calculation appears in three of these steps. This is a reason to keep the sectional genera, even when one can avoid much finer singularity and contact classifications.

I did not extend this argument by claiming a quintic theorem. The numerical features used here depend on degree four. For example, the normal surface has trivial dualizing sheaf and the residual curves through a double line have degree at most two. Neither inference survives unchanged in degree five. The [quintic literature comparison](../../literature/quintic_preprint_comparison.md) explains the stronger reported result and the limits of the existing checks. I used the section-count idea on a specific low-degree equation. Rechecking the entire computer-assisted classification would have been a separate project and is unnecessary for these arguments.

### What the source still tells us after taking a limit

I chose [interpolation of functionals](proofs/motion.tex) because averaging equations can change the support. Keeping one binary pairing fixed proves freeness. A bound on the transverse ranks then gives two actual equations throughout the interpolation. The sign-fixed midpoint forces the first moment to vanish. This explains why an insufficiently moving curvilinear singleton cannot occur. For more general transverse algebras the length of the common quotient alone fails, as the pair \((x^3,y^5),(x^5,y^3)\) shows. The Gorenstein quotient bound has a purpose precisely there.

I also chose to [follow the whole flat limit](proofs/biliaison.tex). The [three-generator example](../../results/sextic_three_generator_full_limit.md) retains the CI Hilbert series while losing a two-generator presentation. Semicontinuity still supplies a critical class on the pure quotient. Its smaller residual curve is non-ACM by the sign obstruction. The resulting bound simultaneously counts length lost on taking the cyclic quotient, losses among factors and residual degrees. This is a second use of the very same biliaison proof.

For sextics the two endpoint filtrations then force a finite correction of at least thirteen. The only determinant retained in that part separates the exact possibilities. The proof permits arbitrary nearby support. I kept the [actual-source refinements](proofs/corrections.md) separate, since they invoke the original pairing and saturated flag. An isolated functional, the pure quotient and a complete flat limit answer different questions. The [existing pure-limit proof](../../results/pure_fixed_sextic_exclusion.md) also contains finer tests not needed to obtain this numerical bound.

## Why other topics did not become starting points

| Topic | What I kept | Why I stopped there |
| --- | --- | --- |
| [Arithmetic and lifts](../../frameworks/arithmetic-supported-lifts/index.md) | The exact semigroup criterion for arbitrary mates on the cuspidal quartic and the distinction between fixed and varying degrees. | The general equivalence with bounded minimum degrees at infinitely many primes is valuable. An obstruction to lifting one prescribed special pair leaves all other special pairs available. The known constructions have degrees growing with the prime. Further Witt calculations for those sources would not control that minimum. |
| [Spectral roots](../../frameworks/spectral-roots/index.md) | The difference between a Picard relation, a compatible embedded lift and a proper pair. | In the conditional \((6,16)\) setting one already assumes specific normal orders and a movement relation. The [four-parameter calculation](../../arguments/spectral/order_three_roots_and_sextic_lifts.md#5-completion-of-the-four-parameter-slice) has 24 first-compatible smooth roots and no actual compatible sextic in that slice. More root tables would need a new reason why arbitrary sources enter them. |
| [Residual construction](../../frameworks/residual-construction/index.md) | The smaller residual produced by duality and the [interpolation lemma with a common residual](proofs/residue-interpolation.md). | A residual is useful when one controls its attachment to the original scheme. The [octic example](../../arguments/spectral/actual_octic_root_lift_comparison.md) gives actual equations with transverse length eight and residual degree 32. A positive construction of that kind still needs a proof that the remaining cycle can be removed while preserving the source. |
| [Chow realization](../../frameworks/chow-realization/index.md) | The [opposite two-mark example](../../results/quartic_quintic_nonzero_first_moment.md), [its ideal fiber](../../results/quartic_quintic_ideal_fiber.md) and the [relative three-product test](proofs/families.tex). | The moment is nonzero for a realized cycle. The fixed cycle has a whole multiplicative group of ideals. Even holding geometric lengths and untilted plane sections fixed can miss a quadratic nilpotent motion. More conditions on the spectrum alone cannot recover the forgotten data. |
| [Embedded torus quotients](../../frameworks/embedded-torus-quotients/index.md) | The sign comparison, actual endpoint valuations and the [first differing lift](proofs/first-difference.md). | A common quotient of every translate can be smaller than the quotient common to two. A fixed coefficient algebra still needs its homogeneous extension, as in [the minimal envelope](../../results/minimal_constant_envelope.md). I found no justification for requiring a singleton to have the large overlap that would finish the sign argument. |
| Further degree-by-degree searches | The sextic tests and the specified common-ancestor problem, each as a bounded application. | These were already yielding exact tests of the general mechanisms. Adding another degree would multiply the exceptional cases without giving a uniform bound. A useful extension would need a new argument that controls the source across degrees. |

## Why keep the longer sextic calculations at all?

The all-degree results use none of these calculations. I kept them because the short arguments made a very specific remaining issue visible. At length nine the first quotient, its second defect and the next multiplication divisor can be compared with actual quartics and the CI trace. The [two cuts](proofs/cuts.md) apply even when no global pencil member has order two. The [degree-three residue](checks/constant/three.md) recovers an obstruction directly on the original CI. The [smaller neighborhood](proofs/spaces.md) reduces one fixed-triple search from generic length 45 to 18.

The long calculations are evidence for precisely delimited exclusions. They distinguish an open subset from an entire parameter family, and a matrix identity from the assertion that every actual pair supplies a vector in that matrix. The [replay guide](checks/README.md) records this distinction. The full proposed reduction to three numerical cases still needs independent review. Publishing the calculation here preserves the work without changing the accepted sextic frontier.

## The decision I would make today

Begin with the exact rank test and the marked generic cut. Use the jet theorem when the proposed input is a section of a neighborhood. Use motion and the saturated flag to constrain the same source from different sides. Return to the long singularity, root, arithmetic or residual calculations only when the new argument genuinely needs the extra information they preserve.

The central unsolved issue is whether an actual homogeneous class can land at exactly the required rank in any degree. The equivalent surface question still asks for a *realizable* surface with a positive relation on all its inverse curves. The simplifications identify what would suffice and where power changes are allowed. They do not turn individual local solutions, a numerical pattern or two separately admissible ends into a global pair.
