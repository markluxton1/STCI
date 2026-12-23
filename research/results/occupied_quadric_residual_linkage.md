---
id: STCI-R-0167
type: result
title: Complementary occupied-quadric residual schemes via the torsion linking pairing
scope: "#scope"
statement: "#statement"
proofs:
  - name: self-adjoint normal multiplication on a finite free DVR algebra
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Occupied quadric residual linkage

## Scope

Actual proper homogeneous CI in characteristic zero with entire cycle
of translated rational quartics. Fix an occupied quadric \(Q\) with
equation \(\kappa\). The \(j\)-th colon restricts as
\(s_j\mathcal I_{W_j}\), where \(s=s_0\) is the initial common
divisor equation and \(h_j=s/s_j\) in local frames. The pure part
\(X_i\) of the ordinary \(iQ\) cut restricts through its ideal
as \(s\mathcal I_{U_i}\) for \(i\ge1\). Allow arbitrary block lengths
and components off \(Q\).

## Statement

Inside the finite complete intersection \(W_0\), the ideals corresponding
to \((\mathcal I_{W_j}:h_j)\) and \(\mathcal I_{U_{j+1}}\)
are mutual annihilators. In the one-block singleton case, with
\(H=\mathcal O_{W_0}\) and \(J_j=\mathcal I_{W_j}/\mathcal I_{W_0}\),
\[
                    J_{m-1-j}=\operatorname{Ann}_H J_j .
\]
The same symmetry with \(N\) holds if all generic blocks have the
same length \(N\) and there are no other marks.

## Proof

The [torsion linking pairing](../arguments/torus/occupied_quadric_residual_linkage.md#complementary-residual-schemes)
pairs the torsion of the quadric cut against itself via division by
\(\kappa\) over a DVR fraction field and the perfect relative
Gorenstein pairing. Orthogonality of a saturated image is computed
using self-adjointness and lattice duality. Cancellation by the common
divisorial equation identifies precisely the indicated residual
ideals in the initial finite CI.

## Review

Independent reconstruction checked perfectness and balance of the
torsion linking pairing, the saturated kernel/image orthogonal,
and identification of both ideals, including off-quadric components
and varying divisorial parts.

## Limitations

The comparison is between specified residual ideals of an actual pair.
It is stronger than complementary lengths but does not reconstruct
the ambient equations or show all admissible flags lift.
