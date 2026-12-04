# Translated-cycle frontier: candidate proofs and remaining questions

These notes track constraints on actual equations and cycles. The
unrestricted characteristic-zero STCI problem remains open, and the
established first-moment counterexample is unchanged.

| Question | Result in this pass | Still open |
| --- | --- | --- |
| Quartic–quintic cycle image | [(4,1) excluded; the cycle image is the known (3,2) orbit](low-degree-cycles.md#the-quarticquintic-profile-41-is-empty). | Classification of realizing ideals is separate. |
| Invariant degree types | [Existence criterion and reduced binomial constructions](low-degree-cycles.md#invariant-degree-types). | Non-invariant realization does not follow from this criterion. |
| 1. Sextic singleton | [The residual quadric gcd has degree at least ten](milnor-budgets-and-marked-cuts.md#ninth-pass-the-remaining-double-plane-also-fits-the-old-inequalities), without assuming Du Val singularities. | Gcd degree ten and higher; existence of \(9[C]\). |
| 2. Sextic arrangements | [Endpoint incidence and at most six distinct supports](sextic-pencils.md#an-endpoint-incidence-restriction-for-several-marks). | Centered cancellation on the surviving loci; the known [small-node Cartier charges](milnor-budgets-and-marked-cuts.md#what-a-crossing-can-distinguish-in-a-weighted-arrangement) generally see only total weight. |
| 3. Balanced binomial pairs | [All quartic carriers excluded](low-degree-cycles.md#no-quartic-carrier-for-the-balanced-binomial-pairs), as is [the invariant (6,8) case](low-degree-cycles.md#the-invariant-68-case-on-the-binomial-pair). | Higher degrees without invariance; the equal-weight (5,8) case [cannot have only smooth/node ends and Du Val private points](milnor-budgets-and-marked-cuts.md#mixed-correction-at-a-common-tangent). |
| 4. Quintic carriers | [A marked non-Du Val point with reducible or nonreduced tangent cone is necessary in the normal (5,8) singleton](milnor-budgets-and-marked-cuts.md#reduced-irreducible-tangent-cone); [conditional square test in the genus-one normalization](conductor-power-test.md#quintic-application-and-limits). | Unclassified conductor splitting and the other normal and nonnormal quintic lanes. |
| 5. Elliptic inverse construction | [Exact one-power test on a fixed full-inverse-support fiber](conductor-power-test.md#elliptic-octic). | Find or exclude such fibers. In the smooth, reduced residual lane, a [length-one meeting cannot be ramified](milnor-budgets-and-marked-cuts.md#coincidence-forces-a-length-one-elliptic-inverse-meeting-off-ramification). |
| 6. Broader routes | [A finite split-conductor power test under arithmetic hypotheses](conductor-power-test.md#the-local-test). | Presentation-independent arithmetic, full-limit/conductor, root lifts, and common ancestors. |

The sextic rank test is a reason to retire the specified lift example,
not to rule out a different pencil having the same residual lengths.
On the octic it is unnecessary to search increasingly high powers once
the branch ratios and the local conductor rings of a fiber are known.


## Quadratic and cubic surface tests worth reusing

These links point to the proof owners rather than duplicating them:

- [Global negative-index budget](milnor-budgets-and-marked-cuts.md#negative-directions-survive-arbitrary-bad-fixed-points): reserve the contribution of certified local vanishing cycles in an embedded smoothing; the smoothing need not preserve the marked cycle.
- [Actual mixed Cartier class at a residual node](milnor-budgets-and-marked-cuts.md#sixth-pass-the-combined-cartier-class-at-a-marked-node): track the strict marked divisor and exceptional components together before reading normal layers.
- [Weighted gradient lower bound](milnor-budgets-and-marked-cuts.md#weighted-gradient-cost-rules-out-the-nonnormal-blowup-as-well): pull the partial derivatives back by finite flat monomials and use ordinary local intersection inequalities.
- [Rank-two norm and individual discriminant branches](milnor-budgets-and-marked-cuts.md#a-local-double-plane-cartier-test): odd orders have a branchwise parity condition; for an even order the discriminant signs detect when the local equation is already a square.
- [Normalized plane blowup](milnor-budgets-and-marked-cuts.md#eighth-pass-the-remaining-double-plane-has-a-cubic-discriminant) and [weighted Weierstrass blowup](milnor-budgets-and-marked-cuts.md#ninth-pass-the-remaining-double-plane-also-fits-the-old-inequalities): compute the relative canonical square, local genus, and actual Cartier coefficient on the same modification.

For the singleton, the proof splits the nine moving (A_8) points
off first. They use 72 of the 85 negative directions. The subsequent
local analysis shows that the fixed points fitting in the other 13
cannot account for the required socle divisor. At gcd degree ten
there would be eight moving points and 21 available fixed negative
directions, so the local exclusion here does not transfer automatically.
