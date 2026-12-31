# Finding the right version of a claim

[Source guide](README.md) · [Recent working notes](recent.md) · [Open evidence questions](audit.md#what-remains-open-in-the-source-collection)

Start with the statement and proof in the [catalog](../../../CATALOG.md) when one exists. The comparisons below identify places where a filename, citation or printed conclusion can mislead. They preserve the status of the underlying work.

## Similar sources and different arguments

| Lookup | How to read the sources |
| --- | --- |
| STCI-I-0009 | [Mathematical simplification](../../mathematical-simplification/index.md) retains this ID. [Contact and singular carriers](../../contact-and-singular-carriers/index.md) now uses STCI-I-0010. Both used the first ID on their [original branches](../dec24-independent-branches.md). |
| ARTIFACT-20260821-005 | The identifier is local to each August collection. Cite [Sol high](august/sol-high.md), [Sol medium](august/sol-medium.md), [Terra max](august/terra-max.md) or [Terra medium](august/terra-medium.md) with the passage. |
| `normalization_residual_capacity.md` | Keep [residual capacity on normalizations](../../../arguments/carriers/normalization_residual_capacity.md) and [the corrected hyperplane test](../../../arguments/curve/normalization_residual_capacity.md) distinct. |
| Marked moduli | Read the [unpacked paper and checks](../dec28-source-reconciliation/moduli/paper/README.md) once. All 16 members of the [source ZIP](../dec28-source-reconciliation/moduli/STCI-moduli-source.zip) match those files. Read the [S12 counterexample](../dec28-source-reconciliation/moduli/STCI-S12-flatness-counterexample.md) with the [comparison of opens and compactifications](../dec28-source-reconciliation/moduli/README.md#december-27-synthesis-and-source-package). |
| Reduced quartic–quintic support | The [ACM draft](earlier/ACM-45.md) and [descent note](../source-recovery/dec07-17/notes/Quartic-quintic-descent.md) have different endings. Keep the [comparison](prose/local-prose.md#the-reduced-quarticquintic-support) with the [companion check](../source-recovery/dec07-17/checks/check_acm45.py). |
| STCI-R-0147 | The [generalization draft's broad return-link question](prose/local-prose.md#changes-at-integration) was narrowed by the later geometric proof. Check [what remains open](../../../results/quartic_quintic_ideal_fiber.md#limitations), including existence for a single support. |

## Corrections that change what can be cited

- **Moments and splitting.** Check the [quartic–quintic counterexample](../../../results/quartic_quintic_nonzero_first_moment.md) before citing universal first-moment vanishing. The [December 21 withdrawal](prose/local-prose.md#short-historical-digests) covers the nonzero-shear Smith tables and exact splitting degrees. The later [finite rank certificate](../../../arguments/torus/pooled_equation_gap_certificates.md#exact-rank-window-certificate) leaves that withdrawal in force.
- **Tropicalization.** The [December 29 correction](chat-coverage.md#the-december-29-tropicalization-correction) distinguishes valuation information from residue information. See the [dated passages](chat-coverage.md#late-additions-and-incomplete-matches) for incomplete definitions.
- **November 14–15.** Read the [retrieval corrections](nov15/README.md#corrections-to-retrieval-and-evidence) and [hypotheses](nov15/README.md#qualifications-to-keep-with-the-mathematics) alongside retired sources. The genus-one interface program has 42 checks by inspection despite a report of 67. Macaulay2 replay is outstanding. The [four-single-blowup proposal](nov15/four-single-blowups.md) has an unaudited global step.
- **November 17.** Keep the [three recovered revisions](nov17/README.md) with the [withdrawal and height-three objection](git-passages.md#november-recovery-records). The octic calculation uses one slice. The incidence manuscript has conflicting dependency statements. The sextic and VGIT checks cover selected cases, including two blowup examples. The 153-pair claim was withdrawn.

## Computational evidence

The [computations index](../../../computations/README.md) and the cited argument give the scope of a check. The [executable appendix](../executable-evidence.md) describes an older revision. Check the [subsequent changes](../README.md#current-integration-delta), [November replays](nov17/README.md#what-the-recovered-checks-cover) and [historical dependencies](support/README.md) before using an output. The separate investigations also have [simplification checks](../../mathematical-simplification/checks/README.md) and a [contact verification record](../../contact-and-singular-carriers/verification.md).

| Earlier name or source | Evidence and limits |
| --- | --- |
| `verify_r0147_jets.py` | The [archived copy](../source-recovery/dec18-24/checks/verify_quartic_quintic_normal_jets.py) matches this name in the manifest. The [current diagnostic](../../../computations/verify_quartic_quintic_normal_jets.py) warns about its scope. For the [Chow tangent calculation](../../../results/quartic_quintic_ideal_fiber.md#the-tangent-space-to-the-chow-fiber) use the proof and [full differential check](../../../computations/verify_quartic_quintic_chow_fiber.py). |
| `verify_STCI_apolarity.py` | The [adjunction note](pages/valuations-and-adjunction.md) cites the old name. Use the identical [marked apolarity script](../../../computations/verify_marked_apolar_realization.py) with the [finite checks and singleton question](../../../arguments/torus/marked_apolar_realization.md). |
| `c4_root_collision.py` | Follow [Terra max](august/terra-max.md) to the [carrier calculation](../../../arguments/carriers/carrier_complement_and_collision_controls.md), which links the historical script and its [conormal dependency](../../../computations/c4_conormal.py). |
| Quintic and sextic versions | The early Vahlen script matches lines 1–190 of the [longer version](../../../computations/vahlen_quintic_exact.py). The [source dispositions](../source-recovery/source-disposition.tsv) identify the [stronger rational Smith check](../../../arguments/torus-sextic-controls.support/verify_positive_smith_Q.py). The [November sextic helper](nov17/audit_sextic_triple_spaces_2026_10_31.py) returns five values where its [namesake](../../../computations/audit_sextic_triple_spaces_2026_10_31.py) returns seven. Use each with its own callers. |
| Workspace 21 | Compare the [historical equation-space check](support/other/check_equation_space_gaps.py) with the separate [repository check](../../../computations/verify_stci_equation_spaces.py) and the finite rank certificate above. |
| Workspace 27 | `old.py` matches [stci_moment_minima.py](../dec28-source-reconciliation/moments/stci_moment_minima.py). For `c = 16` one [run](support/moments/out51.txt) fails, while [another](support/moments/out5116.txt) reports rank two with uncertain provenance. See the [missing tail and curvilinear sources](support/README.md#moments) before interpreting the output. |

For an unlisted name, search the [source manifest](source-manifest.tsv) by old or new filename, workspace number or hash. For example, from the repository root run

```sh
git grep -inF 'verify_r0147_jets.py' -- research/investigations/proof-audit/dec31-source-reconciliation/source-manifest.tsv
```

Read the [column conventions](audit.md#reading-the-records). A match can indicate an exact copy, a selected passage or a description of a missing variant. For further dependencies see [endpoint ranks](support/README.md#marks-and-endpoint-ranks), [translated intersections](support/README.md#frames-and-translated-intersections), [polar minors](support/README.md#cubic-and-polar-minors), [quartic and quintic checks](support/README.md#quartic-and-quintic-calculations) and [other scripts](support/README.md#additional-files).
