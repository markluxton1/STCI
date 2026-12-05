---
id: STCI-R-0131
type: result
title: "Transverse CI cut length constrains the quadratic pencil"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "transverse length and plane intersection multiplicity"
    at: "research/arguments/carriers/sextic_pencil_ramification.md#a-transverse-cut-test-and-a-general-rank-bound"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Transverse CI cut length constrains the quadratic pencil

## Scope

Over an algebraically closed field of characteristic zero, at a common singular point of an actual CI with sole smooth support and generic length \(m\), cut by a transverse slice \(t=0\) and by a smooth containing surface \(q=0\). Write \(e\ge4\) for the resulting zero-dimensional length.

## Statement

If the ambient quadratic pencil contains no member of rank at least two, then \(m\ge e+4\). If it is zero, then \(m\ge e+6\). In particular \(e\ge m-3\) forces a quadratic pencil member of rank at least two. If the general carrier germ has an isolated singularity at the marked point, it is Du Val there by the splitting lemma.

## Proof

See the [proof owner](../../research/arguments/carriers/sextic_pencil_ramification.md#a-transverse-cut-test-and-a-general-rank-bound) and its mathematical premises.

## Limitations

This is a necessary local slice estimate, not a construction. The subsequent odd-multiplicity cubic criterion retains its additional hypotheses.

## Review

The #210 reconstruction and #214 inline review checked the transverse Artin length and intersection multiplicity argument. The isolated-singularity condition on the Du Val implication is now explicit. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
