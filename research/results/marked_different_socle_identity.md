---
id: STCI-R-0129
type: result
title: "The marked adjunction different measures the local socle defect"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "adjunction residue and actual power–socle identity"
    at: "research/arguments/carriers/marked_different_and_socle.md#pointwise-identity-by-the-residue-definition-of-the-different"
    using: [STCI-R-0034]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# The marked adjunction different measures the local socle defect

## Scope

Let a characteristic-zero normal hypersurface surface germ contain a smooth marked curve \(C\) with actual Cartier multiple \(mC\), \(m>1\). Let \(s\) be the order of its saturated first normal symbol, \(D_{m-1}\) the actual saturated top multiplication divisor (socle defect, not torsion of the top ordinary graded layer), and \(\delta\) the coefficient of the classical adjunction different of the marked pair.

## Statement

The pointwise identity is \(D_{m-1}=(m-1)s-m\delta\). Equivalently for a log resolution with \(\pi^*C=\widetilde C+R\), \(K_{\widetilde S}=\pi^*K_S+K_{\rm rel}\), one has \(\delta=(R-K_{\rm rel})\cdot\widetilde C\) over the marked point.

## Proof

See the [argument](../../research/arguments/carriers/marked_different_and_socle.md#pointwise-identity-by-the-residue-definition-of-the-different) and its linked premises.

## Limitations

The classical different exists because the marked divisor is Q-Cartier; the identity uses the actual power–socle theorem. It does not imply the remaining local Milnor inequalities. Other proposed estimates in the Argument remain deferred.

## Review

The #208 reconstruction checked the residue definition of the different and the power–socle identity; the #214 follow-up checked the anchor and saturated divisor terminology. The deferred alternative inequalities are not accepted by this route. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
