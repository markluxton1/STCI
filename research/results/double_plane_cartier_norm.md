---
id: STCI-R-0128
type: result
title: "Double-plane norm parity and Cartier power compression"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "quadratic norm on discriminant branches"
    at: "research/arguments/carriers/double_plane_cartier_norm.md#a-local-double-plane-cartier-test"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Double-plane norm parity and Cartier power compression

## Scope

Work in a completed complex normal rank-one-Hessian hypersurface germ \(x^2=g(t,y)\), with squarefree discriminant and a smooth marked graph over \(t\) projecting to \(y=0\). Suppose an actual local equation \(h=P+xQ\) cuts precisely \(mC\). In the nonramified case normalize the norm to \(P^2-gQ^2=y^m\) by absorbing a unit.

## Statement

A ramification mark has Cartier index two. For a nonramified mark and odd \(m\), every normalized discriminant branch meets the projected mark in even order. For \(m=2k\), if the signs \(P/y^k\) agree on all discriminant branches then \(kC\) is already Cartier; in particular this holds for irreducible discriminant. The weighted version of the norm parity says the total pushed-forward intersection with each discriminant branch is even, provided no projected support component lies in the discriminant.

## Proof

See the [argument](../../research/arguments/carriers/double_plane_cartier_norm.md#a-local-double-plane-cartier-test) and its linked premises.

## Limitations

The even-index compression requires the common sign hypothesis. Neither parity nor the norm alone supplies a global ambient mate. This is a distinct use of the rank-two norm from R-0104, which compares contact on the two lifts of the cut.

## Review

The #208 reconstruction and #214 correctness/connections review checked the rank-two norm, discriminant parity and the common-sign compression. No global mate existence is inferred. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
