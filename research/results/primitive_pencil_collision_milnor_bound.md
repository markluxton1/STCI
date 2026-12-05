---
id: STCI-R-0132
type: result
title: "Negative-index cost of an isolated primitive pencil collision"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "transverse Morse perturbation"
    at: "research/arguments/carriers/sextic_pencil_ramification.md#a-collision-at-a-primitive-point-adds-negative-directions"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Negative-index cost of an isolated primitive pencil collision

## Scope

Let a complex surface pencil have actual sole smooth base branch of multiplicity \(m>1\) near a point where one generator is smooth. In primitive coordinates the isolated special member is \(F=uA(t,u,v)+v^m\), with \(\operatorname{ord}_t A(t,0,0)=e\ge2\). The point is outside the fixed first-symbol divisor.

## Statement

Then \(\mu_-(F)\ge me-1\). Relative to \(e\) separated primitive \(A_{m-1}\) points the collision costs at least \(e-1\) additional negative directions.

## Proof

See the [proof owner](../../research/arguments/carriers/sextic_pencil_ramification.md#a-collision-at-a-primitive-point-adds-negative-directions) and its mathematical premises.

## Limitations

The perturbation and comparison are local, not a deformation of the global equations. Fixed-symbol collisions and nonisolated special germs are not included.

## Review

The #210 reconstruction and #214 geometry review checked the isolated primitive collision and critical values, including the explicit multiplicity-two calculation. The proof is local. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
