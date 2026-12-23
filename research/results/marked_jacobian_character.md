---
id: STCI-R-0161
type: result
title: Exact marked Jacobian character criterion for a proper pair
scope: "#scope"
statement: "#statement"
proofs:
  - name: finite CI duality and trace components
    at: "#proof"
    using: [STCI-R-0081]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Exact marked Jacobian character criterion

## Scope

Algebraically closed field of characteristic zero; proper homogeneous pair
\(F_a,G_b\) missing \(z=w=0\). Put \(E=k[z,w,x,y]/(F,G)\), \(e=a+b-2\),
\(J=F_xG_y-F_yG_x\). For distinct interior pairs \((q_i,h_i)\) with nonzero
coordinates and assigned positive integers \(n_i\), set \(m=\sum_i n_i=ab/4\).
A bar denotes central reduction modulo \((z,w)\).

## Statement

The pair has precisely the prescribed translated-quartic cycle if and only
if there are homogeneous \(J_i\in E_e\) with
\[
 \sum_i J_i=J,\quad m\bar J_i=n_i\bar J,\quad
 (xy-q_i zw)J_i=0,\quad (x^4-h_i z^3w)J_i=0 .
\]
For an actual realization the \(J_i\) are unique and span the joint
Jacobian eigenspace reached from \(J\) by division of \(xy\) and \(x^4\)
by the appropriate base monomials. The residue-zero hyperplane is precisely
the intersection of that span with \(zw E_{e-2}\). Its compressed operators
recover the marked-logarithmic zeros, including limiting tail spectra.

## Proof

The [equation-first criterion and compression](../arguments/torus/marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span)
represent the weighted field traces as homogeneous elements under the
perfect relative residue pairing. Conversely each generic local factor
has nonzero Jacobian trace in characteristic zero; a nonzero summand is
supported on its specified degree-four field by the two annihilators.
The central reduction recovers each length. Pairing against quartet
monomials proves the divisibility statement. The compression identity is
Borcea's weighted Cauchy-transform formula on the actual Jacobian span.

## Review

Independent reconstruction checked the finite free projection, relative
duality and central weights, the annihilator conditions in both directions,
and the compression and cluster-block calculation. The exact linked
character verifier checks the example and plane residual computations;
it is not a proof of arbitrary cycle-first existence.

## Limitations

This tests a given proper pair. The cycle-first apolar rank locus
(R-0155) is a different exact description of the unknown realization
space. Nonemptiness is open in unrestricted singleton degrees. The
compression is cycle data, not nilpotent multiplication.
