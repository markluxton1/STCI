---
id: STCI-R-0121
type: result
title: "Projective hypersurface negative Milnor-index budget"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "disjoint Milnor neighborhoods and Hodge index"
    at: "research/arguments/carriers/milnor_negative_index_budget.md#global-bound"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Projective hypersurface negative Milnor-index budget

## Scope

Let \(S\subset\mathbf P^3_{\mathbf C}\) be a normal degree-\(b\) hypersurface. Write \(\mu_-(P)\) for the negative index of the real local Milnor intersection form.

## Statement

The local negative indices satisfy
\[
\sum_{P\in\operatorname{Sing}S}\mu_-(P)\le b(b^2-4b+6)-3-2\binom{b-1}{3}.
\]
Take the binomial coefficient as zero for \(b<4\). More generally the sum of local negative indices is bounded by that of a simultaneous smooth projective fiber containing their disjoint Milnor neighborhoods.

## Proof

See the [complete argument](../../research/arguments/carriers/milnor_negative_index_budget.md#global-bound) and its linked premises.

## Limitations

The negative-definite summands, not necessarily the radicals or whole Milnor homology, inject. No ADE or compatible marked-cycle smoothing assumption is made.

## Review

The #207 reconstruction and #214 correctness/literature review checked disjoint Milnor neighborhoods, the intersection pairing and Hodge/Chern calculation. No injectivity on radicals is required. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
