# December 31 · STCI review baseline

**Step 0 ends with source reconciliation.** Start with the [mathematical map](../../../MAP.md), the [earlier audit](../README.md) and the [December 28 collection](../dec28-source-reconciliation/README.md). This directory supplements the whole tree at [9aae3453](https://github.com/markluxton1/STCI/tree/9aae3453b66baee2fcf25b3a172071c17afa7037). The cutoff is **December 31, 2026 at 11:09 a.m. EST** (16:09 UTC).

The fixed curve is $[s^4:s^3t:st^3:t^4]$ in projective three-space, primarily in characteristic zero. Read the actual hypotheses, counterexamples and corrections. No claim, ranking or proof status changes here. A source can contain superseded claims and speculative steps.

## Where to look

| Material | Entry points |
| --- | --- |
| December 28–31 | [24 saved working notes](notes), including [signed limits](notes/STCI-signed-triples-and-CI-extensions.md), [homogeneous multiplication](notes/STCI-depth-of-homogeneous-multiplication.md), [pointed carriers](notes/STCI-pointed-curves-and-residual-classes.md), [moving axes](notes/STCI-moving-axes-universal-base-scheme.md) and [filtered gluing](notes/STCI-filtered-ideal-gluing-and-cancellation.md) |
| Corrections, unfinished work and stopping points | [Dated conversations](chat-coverage.md), [attachments and Drive comparisons](additional-passages.md), [earlier investigations and pasted reports](early-notes.md), [local revisions and withdrawals](prose/local-prose.md) and [Git differences](git-passages.md) |
| Shared geometry notes | [Valuations and adjunction](pages/valuations-and-adjunction.md), especially §§10–11, [formal geometry](pages/explorations.md), [obstruction framework](pages/obstruction-framework.md), [degenerating groups](pages/group-laws.md), [Chow forms](pages/chow-and-cross-ratios.md), [symmetry](pages/symmetry.md) and [quartic control](pages/exploration.md) |
| Earlier collections | [Four August studies](august), [historical manuscripts and corrections](earlier), including [formal neighborhoods DR01–05 and DR16](earlier/december-4-9-recovery-supplement.md), [translate incidence](earlier/translate_incidence_and_attracting_strata.md), [the defect trisecant](earlier/trisecant.pdf) and [the reduced quartic–quintic support](earlier/ACM-45.md) |
| November 15 retirement ledger | [Source comparison and corrections](nov15/README.md), [894 decisions](nov15/historical_disposition_ledger.json) and the [four-single-blowup proposal](nov15/four-single-blowups.md). Use paths and check qualifications. |
| November 17 recovery | [Three revisions and their limits](nov17/README.md), including the octic kernel calculator, translate-incidence companion and extended sextic and VGIT verifiers. Read the withdrawal with the code. |
| Calculations | [Support and replay limitations](support/README.md). Inspect dependencies and scope before relying on any output. |
| Prior evaluations | [Historical extracts](reviews). For independent topic summaries, read these last. Check the mathematics unique to them, especially formal review §2, linked plan §3 and reassessment §§2–3. |

## Provenance and handoff

The [source manifest](source-manifest.tsv) gives original locators, versions, hashes and dispositions. The [Git inventory](git-objects.tsv) and [archive comparison](archive-members.tsv) cover historical objects. The [audit](audit.md) explains verification, material gaps and how to add a later export. The [checksum list](SHA256SUMS) covers this directory except itself. Run `sha256sum -c SHA256SUMS` from this directory in a clean checkout.

Use the **review commit** in the external handoff to pin this entire collection. A historical ID by itself can be ambiguous. For example, the [simplification study](../../mathematical-simplification/index.md) and [contact and singular carriers](../../contact-and-singular-carriers/index.md) were both once called STCI-I-0009.
