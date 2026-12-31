# Disposition of the December 24 independent investigations

December 28, 2026. Comparison against main at
[bfb735e](https://github.com/markluxton1/STCI/tree/bfb735e83569eb6e7afdfbfacae59179a65707e3)
after the [conversation-source reconciliation](dec28-source-reconciliation/README.md).
Both completed investigations diverged independently from
[1132587e](https://github.com/markluxton1/STCI/tree/1132587e7c8522d30556664d9b88dfd2c5e3aec1).
They share the historical identifier STCI-I-0009; that identifier does not
identify a single integrated investigation.

**Disposition (updated after the source-preservation review): retain both
complete investigations in the working tree as provisional investigations,
with the following selective reading and integration guide.** Neither branch establishes unrestricted STCI. The following
is a source comparison and prioritization, not an independent reconstruction
of every proof. Branch-local verification records are valuable but do not
constitute an acceptance review on main. The recovery itself changed no theorem status. For what was
subsequently reconstructed, use the [mathematical comparisons](unrestricted-comparisons.md)
and the linked proof owners. The comparison below records the initial
disposition of the source material.

## Complete sources

| Original branch | Immutable source and review |
| --- | --- |
| `codex/mathematical-simplification` | [Investigation index](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/index.md), [selection rationale](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/selection.md), [paper source](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/quartic.tex), [proof review](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/review.tex), [replay guide](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/checks/README.md); [complete tree](https://github.com/markluxton1/STCI/tree/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification) |
| `codex/independent-contact-study` | [Investigation index](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/index.md), [selection rationale](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/choices.md), [synthesis](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/synthesis.md), [verification and replay guide](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/verification.md); [complete tree](https://github.com/markluxton1/STCI/tree/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers) |

The first branch adds 62 investigation files; the second adds 158. Both
also edit the generated catalog independently. The original commits, with
every file and the original catalog at each tip, are retained as parents
of the reconciliation commit. Their complete research trees are now also
restored on main: [mathematical simplification](../mathematical-simplification/index.md)
(STCI-I-0009) and [contact and singular carriers](../contact-and-singular-carriers/index.md)
(STCI-I-0010, renumbered to resolve the historical collision). Pinned
links remain the provenance for the unmodified source trees.

## Keep in the active mathematical reading path

### Mathematical simplification: actual equations, before special cases

- **One homogeneous rank.** [Rank and biliaison](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/rank.tex)
  proposes an exact recognition test: for a nonzero dualizing section of
  twist \(4-a-b\) on the \(m=ab/4\) thickening, the annihilator in degree
  \(b\) must have dimension \(\binom{b-a+3}{3}+1\), with \(a\le b\).
  Its explanation via elementary biliaison identifies excess rank with
  smaller equations; it is not merely a minor-vanishing condition. Compare
  the accepted [marked binary apolar criterion](../../results/marked_apolar_realization.md)
  (different input/test, same actual CI recognition target) and the new
  [kernel graph and boundary note](dec28-source-reconciliation/equations/STCI-kernel-graph-and-boundary.md).
  Review the rank equality, repeated-factor argument and relative kernel
  graph before substituting this simpler homogeneous test for the existing
  one. In the equal-degree case examine the gap between the exact rank-two
  stratum and its determinantal closure; no claimed nonemptiness or closure
  identification follows just from this reformulation.
- **One auxiliary curve on an integral carrier.** The
  [marked generic quadric pencil](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/curve.tex) claims a
  degree-preserving mate correspondence, retaining the marked local ring
  and the conductor away from it. It could replace many normalization
  case distinctions. Compare the [carrier normalization framework](../../frameworks/carrier-normalization/index.md).
  The [surface replacement](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/surface.tex) allows changing
  degrees under its own hypotheses; do not infer a fixed-bidegree reduction
  or a realizable carrier from a numerical relation alone.
- **Sharp source cutoff.** [Compatible homogeneous jets](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/jets.tex)
  claims that restriction of degree-\(d\) forms to order \(r\) jets is an
  isomorphism precisely for \(4r\ge3d\) in the fixed characteristic-zero
  embedding. The [applications](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/jetuses.tex) connect this with
  exact sextic and octic sources. Compare
  [global equation jets](../../arguments/equations/global_equation_jets.md);
  distinguish simultaneous compatible jets from independent graded pieces,
  or from two endpoint restrictions. This is worth checking in arbitrary
  degrees because it would give a finite homogeneous-source detection
  bound for the moduli and endpoint work.

### Independent contacts: geometric descriptions of the same source

- **Marked-plane potential.** [The potential on marked plane sections](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/projection/hyperplane-potential.md)
  realizes dualizing sections as homogeneous trace-free functions with a
  controlled odd order at tangencies, and their homogeneous annihilator
  as constant-coefficient differential annihilators. It retains the
  requirement of two *coprime* annihilators of the desired total degree
  and makes no generic order-one assumption. Compare
  [marked apolar realization](../../arguments/torus/marked_apolar_realization.md)
  and the one-rank proposal above. This is a geometric presentation of
  actual-equation incidence, not an independent exclusion. Keep the
  discriminant regularity and pole condition when comparing it with the
  recent [moment-minima work](dec28-source-reconciliation/moments/README.md);
  moment values alone are not a substitute for that potential.
- **Contact on an actual pair.** [Proper polar cut](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/polars/01-polars.md)
  and [finite correction at shared singularities](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/polars/shared-polar-correction.md)
  distinguish the pure curve from the full polar base, and express the
  correction through saturated multiplication layers in the generic
  order-one situation. Compare the accepted relative socle calculation in
  [actual-pair top socle and colength](../../arguments/carriers/actual_pair_top_socle_and_colength.md)
  and [curvilinear genus and defects](../../arguments/normal-geometry/curvilinear_genus_and_defects.md).
  The [symbolic contact index](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/indices/03-contact-index.md),
  [cumulative restriction estimate](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/review/indices/cumulative-bound.md)
  and [normalized contact](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/carriers/normalized_contacts.md)
  give distinct handles on the downstairs local index, conductor and
  ambient normal order. Keep the generically regular premise where used;
  an arbitrary-multiplicity extension is not established by these estimates.

## Retain as scoped controls, not the main route

| Topic | Why retain; limit |
| --- | --- |
| Sign interpolation | [Curvilinear bound and noncurvilinear counterexample](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/motion.tex) and [orthogonal argument](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/rigidity.tex). The strict colength bound for curvilinear singletons cannot just be carried to arbitrary generic algebras. Preserve the counterexample and different pairing hypothesis. |
| Torus-fixed finite correction | [Biliaison of sextic flat limits](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/biliaison.tex) proposes correction lengths 13, 20, 52 for the stated flat limits, with existence open. These are not restrictions on all generic supported schemes. |
| Line-swept carriers | [Line-scroll exclusion](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/scrolls/all-scrolls.md) is scoped to a single carrier factor swept out by embedded lines. Do not extrapolate to general ruled surfaces. |
| Higher generic normal order | [Strict rank](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/exceptional/strict_rank.md) needs an integral whole exceptional cut; [horizontal derivative alternatives](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/review/strict/horizontal_derivatives.md) have equal degree and a specified full binary initial CI. Neither is an arbitrary-order global exclusion. |
| Shorter quartic proof | [Alternative proof](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/quartics.tex) is worth keeping next to the accepted [quartic-carrier result](../../results/quartic_carrier_exclusion.md); the branch review does not warrant replacing the accepted proof. |
| Sextic computations | [Simplification branch](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/sextic.tex) leaves a conditional reduction, with degree-four gluing and degree-one trace coverage outstanding. [Contact branch](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/sextics/moving/continuation.md) leaves the length-nine, first quotient \(\mathcal O(-6)\), positive second defect/moving direction problem, including special rank strata of a 66-by-50 linear system. Its modular experiments do not exclude a characteristic-zero stratum. Compare [the existing sextic reduction](../../arguments/carriers/sextic_pair_reduction.md) rather than combining branch-local exclusions as though the hypotheses coincided. |

The remaining source files, exact calculations, failed arguments and
supporting notes are accounted for by the two full trees and their
indexes above. They are not discarded or claimed redundant. In particular,
the separate verification programs have not been replayed here.

## Recommended handoff

The [equation and jet comparison](../../arguments/equations/branch_jet_comparison.md)
now relates the homogeneous rank, binary pairing and marked potential.
The [predecessor comparison](../../arguments/equations/predecessor_residue_comparison.md)
adds the role of the global residue. The [shared singularity proof](../../results/shared_singularity.md)
includes the finite polar contribution. The [general mathematical comparison](unrestricted-comparisons.md)
uses these together with [surface replacement](../../arguments/carriers/general_surfaces_and_deep_jets.md)
and [the marked generic pencil](../../arguments/carriers/branch_conductor_and_pencil.md).
The review does not extend to every later correction or local index
estimate in either investigation.

## Recovery

From a checkout of main, the full original investigation directories
can be extracted for review without modifying the active research tree:

```sh
git archive 33144f07f2f8fe1fd03837c5a890d3700d2b70a0 research/investigations/mathematical-simplification | tar -x -C /path/to/review-directory
git archive 13f7ceb8b962563b3742e2341a15ae3d15c9865c research/investigations/contact-and-singular-carriers | tar -x -C /path/to/review-directory
```

For replay with relative paths into the original corpus, instead use a
detached Git worktree at the corresponding source commit. The provenance record itself is not a new investigation.
