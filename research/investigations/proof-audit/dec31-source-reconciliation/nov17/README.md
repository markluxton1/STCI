# November 17 source recovery

Three historical commits supplement the December 31 collection. Their 21 file changes and four helper files have individual entries in the [source manifest](../source-manifest.tsv). They leave the research status and the original cutoff unchanged. The directories named in the old manuscripts refer to their original trees.

| Historical source | Recovered here | Limits to carry into review |
| --- | --- | --- |
| [393c26bb](https://github.com/markluxton1/STCI/commit/393c26bbca2d907e7daa0f5e9c2381e1f850c143) · frontier assessment | [Octic comparison](octic.md) and [calculator](octic_order_three_slice_kernels.py) | Only the 24 smooth first-compatible roots of one four-parameter slice. The two explicit rational pairs have generic length eight and residual degree 32. The algebraic orbits use a further perturbation argument. Sole support would require length sixteen. |
| [24a844f9](https://github.com/markluxton1/STCI/commit/24a844f944c9e20bda244c64122274b94d07aabe) · attracting strata | [Existing manuscript](../earlier/translate_incidence_and_attracting_strata.md) and [Macaulay2 companion](translate_incidence_checks_2026_11_05.m2) | The **original** saved manuscript matches this Git blob byte for byte. Its opening status and its dependency note after Corollary 5b disagree. Preserve both. The latter assigns the provisional bound to 5b. Proposition 5 assumes finite overlap and coprimality. General overlap, recursion and the converse in (R) remain unverified here. |
| [1fd85da1](https://github.com/markluxton1/STCI/commit/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9) · audit worktree | [Sextic contact and liaison](sextic.md), [surface pairs](vgit.md), [symbol deficits](symbols.md) and their programs | **Read the [withdrawal and counterexample](../git-passages.md) first.** The extended versions match the reported 26,061 and 13,480 bytes. The stated exhaustive classification and the general intersection argument remain disputed. |

## What the recovered checks cover

Four scripts ran to completion under Python 3.12.16 with assertions enabled. The statements below describe the replay and the historical record. Mathematical assessment is deferred.

- **Octics.** The calculator reported kernel dimensions 12 and 10 at the two rational roots, 12 and 11 on the orbits of sizes 4 and 18, and degree-one multiplication rank 18 in each case. Its only edit is the repository depth on line 30. Both imported source prefixes come from unchanged files in `research/computations/`. The historical [frontier entry](https://github.com/markluxton1/STCI/blob/393c26bbca2d907e7daa0f5e9c2381e1f850c143/research/FRONTIER.md#L100-L111) leaves quartic remainder cancellation modulo \(f\) and \(K_2\) open. The independent review mentioned in the manuscript is a reported review. No separate certificate for it accompanied the commit.
- **Translates.** Macaulay2 was unavailable. The source prints selected ranks in degrees 2–7, character determinants and one four-translate decomposition over the rationals. These are finite diagnostics.
- **Sextics.** The [longer script](verify_sextic_triple_toric_vgit.py), lines 442–488 and 543–574, computes multiplication ranks and weight bases and examines selected pencils. Its final message overstates the scope. There is no full 153-pair enumeration or explicit verification of the five syzygies. Keep the [parent's separate 31-block check](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/computations/verify_sextic_triple_toric_vgit.py#L268-L304). The [matching helper](audit_sextic_triple_spaces_2026_10_31.py) has a different return signature from the later copy.
- **Surface pairs.** In the [extended verifier](verify_vgit_surface_pairs.py) the rank-drop test for \(e=1,\ldots,5\) is separate from the two blowup examples for \(e=4,5\) in degrees 6–13. Use the [original helper](verify_toric_quotients_and_residual_limits.py). The text corrects the earlier use of the ACM property by requiring saturation of the raw degreewise limit. The objection to §8.3 concerns a different step, the claimed height-three implication.
- **Symbol deficits.** The [shortened script](verify_toric_jet_deficits_and_unequal_vgit.py) reports the sextic and octic weight counts. Its filename still mentions the removed unequal-degree tests.

From this directory in the complete checkout, run the following to repeat the Python checks.

```sh
python3 -B octic_order_three_slice_kernels.py
python3 -B verify_sextic_triple_toric_vgit.py
python3 -B verify_vgit_surface_pairs.py
python3 -B verify_toric_jet_deficits_and_unequal_vgit.py
```

## What the audit revision removed

The [parent tree](https://github.com/markluxton1/STCI/tree/a8a734139ad9cbf39b3f08c3fe71136ab2732f05) is already in the history of the baseline. These links preserve revisions in both directions. The historical deletions and changes to project navigation were not applied to the review tree.

| Historical material | Source and later qualification |
| --- | --- |
| Orbit splitting, conductor and endpoint weights | [Deleted verifier](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/computations/verify_toric_conductor_and_endpoint_defects.py), [removed orbit section](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/supplements/FROBENIUS_POWER_LIFTING_PRECISION.md#L392-L420) and [removed quadratic-cover section](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/synthesis/projected_thickening_section_defects.md#L288-L311). Compare the grading hypothesis in [Frobenius lifting](../../../../arguments/arithmetic/frobenius_power_lifting_precision.md), lines 466–502, and [projected defects](../../../../arguments/linkage/projected_thickening_section_defects.md), lines 134–195. |
| Unequal degrees and double surfaces | [Jet tests](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/computations/verify_toric_jet_deficits_and_unequal_vgit.py#L102-L163), [parameter table](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/synthesis/global_equation_jets.md#L572-L583) and [quadric restriction](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/synthesis/vgit_surface_pairs_and_full_limits.md#L464-L486). Read alongside [rank and weights](../../../../arguments/torus/equation_pair_rank_and_weights.md), especially lines 235–237 and 278–299. |
| Earlier integration assessment | The [deleted ranking, lines 73–150](https://github.com/markluxton1/STCI/blob/a8a734139ad9cbf39b3f08c3fe71136ab2732f05/research/synthesis/toric_integration_evaluation_and_ranking.md#L73-L150) contains mathematical proposals and status claims for all five strands. Keep its ordering separate from the evidence. |
