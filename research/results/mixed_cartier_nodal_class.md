---
id: STCI-R-0127
type: result
title: "Mixed Cartier classes at a marked A-type node"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "cyclic local class group and marked graph"
    at: "research/arguments/carriers/marked_surface_modification_lemmas.md#the-combined-cartier-class-at-a-marked-node"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Mixed Cartier classes at a marked A-type node

## Scope

In the complex local normal form \(UV=t^n\), \(n\ge2\), let \(C'\) be a smooth marked graph over \(t\) with orders \(p,q>0\), \(p+q=n\), in \(U,V\). Put \(D_U=(U,t)\), \(D_V=(V,t)\). Let \(m>0\) and \(a,b\) be integers.

## Statement

The full mixed divisor \(mC'+aD_U+bD_V\) is Cartier exactly when \(n\mid a-b-mp\). Its marked intersections with the axes use \(C'\cdot D_U=p/n\) and \(C'\cdot D_V=q/n\).

## Proof

See the [argument](../../research/arguments/carriers/marked_surface_modification_lemmas.md#the-combined-cartier-class-at-a-marked-node) and its linked premises.

## Limitations

This does not assert that the strict marked multiple is separately Cartier. The sextic-specific normal-generator and socle calculation is retained as an application.

## Review

The #208 reconstruction and #214 correctness review checked the local divisor calculation and class congruence. The mixed divisor, rather than separately Cartier branches, is the input. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
