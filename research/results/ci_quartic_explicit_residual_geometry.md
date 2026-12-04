---
id: STCI-R-0023
title: "Explicit quartic residual geometry"
kind: theorem
scope:
  characteristic: "0"
  curve: "fixed C0"
  hypotheses:
    - "The explicit quartic pairs in the cited audits"
statement: "The (2,3) pair has a smooth degree-12 genus-16 residual; the (1,1) pair has a line and smooth degree-11 genus-12 residual."
dependencies:
  - STCI-R-0021
evidence:
  - "research/arguments/residuals/explicit_quartic_residuals.md#the-two-certified-residual-configurations"
independent_audits: []

proofs:
  - name: exact residual linkage and geometric certification
    at: "research/arguments/residuals/explicit_quartic_residuals.md#the-two-certified-residual-configurations"
    using: 
      - STCI-R-0021
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/residuals/explicit_quartic_residuals.md#3-why-the-computations-imply-geometric-smoothness-and-irreducibility"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Specific examples only"
---
# Explicit quartic residual geometry

## Statement
For the exact pair f_a=F+QH0+a*x0*A and g_b=G+QH1+b*x3*D3 defined in the linked audits, the (2,3) complete intersection is the scheme union of the fixed rational quartic C and a smooth geometrically integral degree-12 genus-16 residual D. Their intersection is 18 distinct transverse points avoiding both marked endpoints.

At (1,1), the residual is L union E, with L a line and E smooth geometrically integral of degree 11 and genus 12. There are five reduced transverse L-E attachments, seventeen C-E attachments and one C-L attachment, with no triple intersections.

## Hypotheses and quantifiers
Only the displayed rational equations and their algebraically closed characteristic-zero extensions.

## Proof outline
The [two residual configurations](../arguments/residuals/explicit_quartic_residuals.md#the-two-certified-residual-configurations) use exact ideal unions, saturation, Hilbert polynomials, Jacobian smoothness, geometric connectedness and transverse attachments over the rationals. Along the local moving-ruling divisor ab=1, each of the five residual-node smoothing parameters is a unit multiple of ab-1.

## Dependencies
The reference quartic forms appear in R-0021.

## Evidence and verification
The source retains the exact verifier scripts and explains why the Jacobian and cohomology certificates prove geometric integrality, rather than just rational-point smoothness.

## Consequences
Provides a concrete smooth residual and a five-node line degeneration.

## Limitations
No universal statement about quartic pairs or STCI.
