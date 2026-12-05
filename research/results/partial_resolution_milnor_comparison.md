---
id: STCI-R-0125
type: result
title: "Milnor negative-index comparison on partial resolutions"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "Steenbrink formula on the two resolutions"
    at: "research/arguments/carriers/marked_surface_modification_lemmas.md#negative-index-comparison-on-a-partial-resolution"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Milnor negative-index comparison on partial resolutions

## Scope

Let \(S\) be an isolated complex normal hypersurface surface germ. Let \(X\to S\) be a proper normal Gorenstein modification, isomorphic away from the distinguished point, with connected exceptional reduced curve \(D_{\rm red}\) having \(c\) irreducible components and isolated hypersurface residual singularities \(R_i\). Work over a small Stein base and put \(p=h^1(X,\mathcal O_X)\).

## Statement

With numerical self-intersection for the relative canonical divisor,
\[
\mu_-(S)=10p+K_{X/S}^2+c-b_1(D_{\rm red})+\sum_i\mu_-(R_i).
\]
This comparison is additive under the indicated partial resolution, whether or not the modification arises from a compatible smoothing.

## Proof

See the [argument](../../research/arguments/carriers/marked_surface_modification_lemmas.md#negative-index-comparison-on-a-partial-resolution) and its linked premises.

## Limitations

Requires the stated residual hypersurface and Gorenstein hypotheses. The full exceptional scheme affects the cohomological and canonical terms; component count and Betti number use its reduced space.

## Review

The #208 reconstruction and #214 correctness/literature review checked the signature comparison via resolution invariants and the residual singularities, including the reduced exceptional topology. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
