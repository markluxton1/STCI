---
id: STCI-R-0154
type: result
title: Pure fixed sextic singleton schemes cannot be complete-intersection limits
scope: "#scope"
statement: "#statement"
proofs:
  - name: two endpoint flags and section cohomology
    at: "#proof"
    using: [STCI-R-0037, STCI-R-0070, STCI-R-0115]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Pure fixed sextic singleton schemes cannot be complete-intersection limits

## Scope

Characteristic zero; the fixed rational quartic and its intrinsic one-dimensional torus.
A pure torus-fixed scheme supported on the quartic has polynomial \(36d-144\); its generic length is nine.

## Statement

Up to endpoint reversal, the interior transverse algebras of all such fixed schemes are
\[
 B_A=k[u,v]/(u^2,uv^2,v^7-Au-((41A-270)/8)uv).
\]
The full pure schemes are their schematic closures, with the endpoint jump sums 94 and 59. All have \(H^1(\mathcal O_X(8))=0\). Consequently no such scheme is a flat limit of a proper sextic complete intersection. Both full intrinsic limits of a hypothetical sole-supported sextic CI must be impure. Their pure hulls have total jump sum strictly greater than 153 and embedded length equal to the excess over 153.

## Proof

The [complete flag classification](../arguments/torus/supported_endpoint_weights.md#3-classification-for-the-sextic-polynomial)
enumerates length-nine cost staircases and tests the opposite flags, leaving precisely the displayed family. On it, the opposite constant fills the only missing section directions in twist eight, so first cohomology vanishes. Semicontinuity contradicts the nonzero first cohomology of a sextic CI. Finite embedded structure cannot change first cohomology; its length is computed by the polynomial difference with the pure hull.

## Review

The [classification proof](../arguments/torus/supported_endpoint_weights.md#3-classification-for-the-sextic-polynomial) was independently reconstructed, including the noncurvilinear case and all staircase exclusions. The two exact verifiers were replayed; see [evidence and scope](../arguments/torus/supported_endpoint_weights.md#evidence-provenance-and-scope). This excludes pure fixed limits even of families whose generic CI is not sole-supported. Neither impure fixed limits nor their attracting families are classified by this result.

## Limitations

The full incidence on impure limits remains open.
