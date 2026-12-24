---
id: STCI-R-0187
type: result
title: Monogenic transverse graph recovery and the fixed quartic fifth-step test
scope: "#scope"
statement: "#statement"
proofs:
  - name: "CRT graph presentation and pure homogeneous contraction"
    at: "research/arguments/torus/monogenic_transverse_ideal.md#the-shape-lemma-and-homogeneous-contraction"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "conditional coefficient extension on a spectral graph"
    at: "research/arguments/torus/monogenic_transverse_ideal.md#spectral-cyclicity-and-the-quartic-quintic-extension-test"
    using: [STCI-R-0001]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "fourth-layer proper pair and fixed fifth-step obstruction"
    at: "research/arguments/torus/monogenic_transverse_ideal.md#a-fourth-layer-graph-with-no-fifth-layer-quintic"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Monogenic transverse graph recovery and the fixed quartic fifth-step test

## Scope

Characteristic zero over an algebraically closed field. Pure curves
supported entirely on interior translated quartics, unless an explicitly
residual-support control. The generic algebra is over \(K=k(r)\), where
\(r=x/z\). Assume distinct spectral values and that \(q-q_i\) generates
the maximal ideal of each local summand for the monogenic presentation.
The full generic ideal remains necessary without those hypotheses.

## Statement

With \(q=xy/(zw)\), \(\eta=zy^2/(x^2w)\), a pure arrangement of total
transverse length m under these hypotheses has generic ideal
\((P(q),\eta-L_r(q))\), with \(P(T)=\prod_i(T-q_i)^{n_i}\) and unique
\(L_r\in K[T]_{<m}\). Its whole homogeneous ideal is the degreewise
kernel of substitution
\[
 [z:x:y:w]=[1:r:r^3L_r(T)/T:r^4L_r(T)/T^2]
\]
modulo P. For reduced distinct spectral marks L is constant in r and
the homogeneous ideal is the saturation of the two displayed
polynomial equations in the proof. This is the CRT/coordinate version
of the known pure contraction and spectral cyclicity theorems; the
scheme is not determined by its cycle alone.

In a hypothetical singleton quartic–quintic pair the spectral graph
coefficients \(c_j(r)\) of \(\eta=1+\sum_{j\ge1}c_j(q-1)^j\) must solve
the same next-layer linear Taylor condition for both equations. The
quartic determines the coefficient; the quintic has to agree. Together
with properness and Bézout the five-step test is equivalent to the
already excluded singleton realization, not a new exclusion proof.

For the explicit quartic \(F=x^4-2z^2xy+z^3w\) and the quintic G of
the proof, the whole cycle is \(4[C]+4[\Lambda]\), \(\Lambda=V(z,x)\).
The graph has \(\eta=q^2/(2q-1)\), and the quintic vanishes through
length four but not length five. The dimensions of the spaces of
quartics through truncations of lengths one through five are
\((18,7,1,1,1)\); the quintics have dimensions \((35,20,9,5,4)\).
At length five every quintic is in \(FS_1\), proved directly by two
specializations on the fixed affine graph. The last-layer obstruction
is stronger than the failure of this particular quintic. Remaining
projective degree need not be another translated quartic, as the
residual line illustrates.

[Full proof and exact bounded rank calculation](../arguments/torus/monogenic_transverse_ideal.md).

## Limitations

This neither extends spectral cyclicity to arbitrary higher-degree
actual pairs nor identifies every thickening with a constant graph.
The fixed-carrier example violates entire translated support and does
not solve the open characteristic-zero STCI problem.

## Review

Source `STCI-generic-ideal.tex`. Creative and constructive comparison
retain conditional graph/extension coordinates rather than duplicating
stronger existing pure contraction and spectral cyclicity results.
Literature verified the shape lemma, CRT, purity, and the established
quartic-carrier exclusion. The explicit fourth/fifth layer control was
checked independently using its actual polynomial identities and
rational coefficient ranks.

Fresh correctness reconstructed the conditional CRT presentation,
coefficient recurrence and explicit identities; independent rational
block ranks and the geometric fifth-step proof agreed. Editorial and
final integrated criticism preserved the stronger prior cyclicity
owner and the residual-support scope.
