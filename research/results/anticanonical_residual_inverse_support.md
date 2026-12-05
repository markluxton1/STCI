---
id: STCI-R-0134
type: result
title: "Anticanonical projection residual inverse-support length"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "Gorenstein residual linkage and graph section"
    at: "research/arguments/carriers/anticanonical_residual_inverse_geometry.md#residual-inverse-support-in-arbitrary-degree"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Anticanonical projection residual inverse-support length

## Scope

Let \(X\) be an anticanonically polarized degree-\(a\) Gorenstein normal surface, finitely and birationally projected to a carrier of the fixed rational quartic, generically regular along the mark. Assume the occupied quadric has generic order one along the mark, with actual inverse divisor \(Y=C+R\) and ruling bundles \(A,B\), with degrees \((1,3)\) on \(C\).

## Statement

The CM residual curve satisfies \(p_a(R)=a-4\), \(\deg_R(A,B)=(a-1,a-3)\), and \(\operatorname{length}(C\cap R)=6\). The graph equation induces a generically nonzero section \(\mathcal O_R\hookrightarrow\omega_R\otimes A^2\) with finite cokernel of length \(4a-12\). Full inverse support is equivalent to this cokernel being supported on \(C\cap R\).

## Proof

See the [proof owner](../../research/arguments/carriers/anticanonical_residual_inverse_geometry.md#residual-inverse-support-in-arbitrary-degree) and its mathematical premises.

## Limitations

The actual order-one residual and the fixed ordered ruling class are necessary. Full inverse support does not imply conductor descent. The sextic case gives genus two and length twelve.

## Review

The #210 reconstruction checked residual liaison, ruling degrees, the length-six intersection and the residual graph cokernel. The #214 review requested the dedicated arbitrary-degree route and distinction between the zero scheme and meeting scheme; the corrected argument was read back. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
