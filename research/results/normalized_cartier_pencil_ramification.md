---
id: STCI-R-0136
type: result
title: "Local Cartier indices constrain special-fiber pencil ramification"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "actual local power relation and valuation divisibility"
    at: "research/arguments/carriers/sextic_normalization_ramification_indices.md#cartier-indices-on-a-nonnormal-fiber-constrain-the-reduced-pencil-ramification"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Local Cartier indices constrain special-fiber pencil ramification

## Scope

Let a normal general carrier have marked Cartier index \(s\mid m\). Suppose the special pencil member has an actual local presentation \(H=u^{m/s}+AF\), up to a unit, where \(u\) cuts \(sC\) on \(F=0\), and \(F\) cuts \(mC\) on \(H=0\). On the normal special fiber (or its normalization with smooth unique reduced inverse mark mapping isomorphically to \(C\)), assume the pullback of \(F\) cuts precisely \(m\) times that mark. Let \(r\mid m\) be the actual Cartier index. Assume \(e=\operatorname{ord}_P(A|_C)\) is finite at the marked point \(P\).

## Statement

Then
\[
\frac{m}{\operatorname{lcm}(r,s)}\mid e.
\]
In the given reduced first-symbol presentations \(e\) is the local degree of that pencil map.

## Proof

See the [proof owner](../../research/arguments/carriers/sextic_normalization_ramification_indices.md#cartier-indices-on-a-nonnormal-fiber-constrain-the-reduced-pencil-ramification) and its mathematical premises.

## Limitations

This uses the actual local equations and units, not merely numerical Cartier indices of an arbitrary limit. It requires the stated normalized marked Cartier support.

## Review

The #210 reconstruction and #214 geometry review checked the actual Cartier quotient and valuation divisibility. The corrected scope specifies the normalized multiplicity and the pointwise restriction order. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
