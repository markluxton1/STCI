---
id: STCI-R-0158
type: result
title: Paired endpoint log-adjoint compatibility and linked Rao defect
scope: "#scope"
statement: "#statement"
proofs:
  - name: shared homogeneous quotient and weighted section comparison
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Paired endpoint log-adjoint compatibility and linked Rao defect

## Scope

An actual proper homogeneous CI \(Z=V(F_a,G_b)\) having entire cycle a union of marked translated quartics with positive generic multiplicities, over an algebraically closed field of characteristic zero. Write \(A=S/(F,G)\), \(d=a+b-4\), \(Y=Z_{\rm red}\), \(R=Z:Y\), \(r,s\ge1\), \(\ell=r+s\). Use the [common-normalization determinant sections](../arguments/torus/endpoint_determinant_triples.md) and their moment spaces \(W_r^+,W_s^-,M_{r,s}\) defined in the [proof](../arguments/torus/endpoint_log_adjoint_gluing.md).

## Statement

Two balanced log-adjoint jets represented by \(L(c_+),L(c_-)\) on \(w^r=0,z^s=0\) have a common homogeneous degree-\(d\) lift precisely when \(c_+-c_-\perp M_{r,s}\). They have a common lift by a balanced log adjoint precisely when \(c_+-c_-\perp(W_r^+\cap W_s^-)\). The excess satisfies
\[
 (W_r^+\cap W_s^-)/M_{r,s}\cong H^1(\mathbf P^3,\mathcal I_Y(\ell))_{4r},
 \qquad \sum_{r+s=\ell}\dim (W_r^+\cap W_s^-)/M_{r,s}\le h^1(\mathcal I_R(d-\ell)).
\]
The right side uses complementary-degree linkage, without assuming torus equivariance on the actual pair. If every multiplicity is at most two, the excess vanishes at \(\ell\ge d\). Two embedded cuts already separately known to be proper homogeneous triples of the stated degrees glue precisely by equality of their ideals modulo \((w^r,z^s)\); this latter test does not impose the prescribed cycle.

## Proof

Regularity of \(z,w\) gives the common Artinian CI quotient with perfect socle pairing. In weight \(4r\), dividing an ambient monomial of degree \(\ell\) by \(z^sw^r\) gives precisely the simultaneous monomial-cost space. Normalization of the reduced union gives precisely the intersection of the two evaluation spaces before division by the ambient image. The residual Rao comparison follows from CI linkage and Serre duality. See [the common quotient and exact comparisons](../arguments/torus/endpoint_log_adjoint_gluing.md#1-the-common-quotient-of-the-two-endpoints).

## Review

Independent reconstruction checked the determinant frames, divisibility on the full thickening, perfect pairing, normalization and liaison arguments; the triple syzygies and representative cost tables were checked symbolically.

## Limitations

Restricted log maps forget the singleton in degree \(d\); the full endpoint ideals and their congruence supply stronger information but not sole-support realization.
