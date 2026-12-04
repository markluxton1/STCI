---
id: STCI-R-0024
title: "Independent residual-node smoothing at fixed boundary"
kind: theorem
scope:
  characteristic: "0"
  curve: "fixed C0"
  hypotheses:
    - "The (1,1) quartic pencil and five residual nodes of R-0023"
statement: "The fixed-boundary Grassmannian fiber is smooth of dimension 14 and admits five independent formal and etale-local residual-node smoothing parameters."
dependencies:
  - STCI-R-0023
evidence:
  - "research/arguments/residuals/fixed_boundary_smoothing.md"
  - "research/computations/verify_ci_fixed_boundary_node_smoothing_2026_10_25.py"
  - "research/computations/ci_fixed_boundary_node_smoothing_2026_10_25.json"
independent_audits: []

proofs:
  - name: restriction interpolation and formal node smoothing
    at: "research/arguments/residuals/fixed_boundary_smoothing.md#independent-node-smoothing-with-the-marked-boundary-fixed"
    using: 
      - STCI-R-0023
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/residuals/fixed_boundary_smoothing.md#6-formal-interpretation-kept-separate-from-the-tangent-calculation"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "No explicit polynomial coefficient arc"
  - "Local statement for the specified pencil"
---
# Fixed-boundary smoothing of five residual nodes

## Statement
At the (1,1) pencil in R-0023, the affine boundary, node, and joint tangent maps on the 36-dimensional ordered quartic source have respective ranks 19, 5, and 24. After passing to the Grassmannian of pencils, the projective boundary rank is 18, so the fixed-boundary fiber is smooth of dimension 14 at the specified pencil (after the stated étale localization). After splitting and labeling the five nodes, its completed local ring is k[[tau1,tau2,tau3,tau4,tau5,z1,...,z9]], with tau_i independent node-smoothing parameters.

## Hypotheses and quantifiers
The specified characteristic-zero pencil, after splitting the geometric nodes and etale localization.

## Proof outline
Quadratic multiples of the common quadric fill all boundary directions vanishing at the attachment point and do not move the residual nodes. Restriction of global quartics to the residual line and interpolation in the five-node algebra then give the remaining boundary value and every node direction independently. This proves the ranks (19,5,24) without matrix elimination. The GL2 quotient removes one scalar boundary direction without affecting node smoothing. Standard flat nodal-family charts and formal inverse-function theory lift these independent tangent classes to formal and étale-local smoothing coordinates.

## Dependencies
R-0023 supplies the residual geometry and five nodes.

## Evidence and verification
The [geometric proof](../arguments/residuals/fixed_boundary_smoothing.md) gives the tangent ranks by interpolation. The Python verifier and saved JSON retain explicit homogeneous tangent witnesses and the exact rank calculation; they are not premises of the surjectivity argument.

## Consequences
Residual nodes can be smoothed independently with the attachment divisor exactly fixed, locally.

## Limitations
No explicit polynomial or rational coefficient arc, nor universal theorem for all quartic pairs.
