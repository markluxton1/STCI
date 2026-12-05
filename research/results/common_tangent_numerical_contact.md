---
id: STCI-R-0138
type: result
title: "Marked numerical contact and adjunction at an integral tangent cone"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "point blowup and numerical pullback"
    at: "research/arguments/torus/translated_arrangement_endpoint_geometry.md#mixed-correction-at-a-common-tangent"
    using: [STCI-R-0126]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Marked numerical contact and adjunction at an integral tangent cone

## Scope

Let a normal hypersurface surface germ have reduced integral plane tangent cone of degree \(r\), and let smooth marked branches meet it at a common smooth tangent direction. Write \(k_{ij}\) for their ambient scheme-theoretic local contact length.

## Statement

Their numerical mutual intersection at the original point is \(k_{ij}-1+1/r\). The local self-square and canonical correction in marked adjunction is \(r-2+1/r\). The smooth case is \(r=1\).

## Proof

See the [proof owner](../../research/arguments/torus/translated_arrangement_endpoint_geometry.md#mixed-correction-at-a-common-tangent) and its mathematical premises.

## Limitations

These are numerical identities and do not imply Cartierness of the individual branches. Applications to actual weighted translated cycles use the full Cartier sum and its global polarization.

## Review

The #210 reconstruction and #214 local intersection review checked the drop in contact under blowup, numerical exceptional correction and discrepancy. These are numerical identities, not actual Cartierness of the individual branches. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
