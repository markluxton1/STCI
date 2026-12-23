---
id: STCI-R-0165
type: result
title: Occupied quadric residual length identity and strict fixed-width decreases
scope: "#scope"
statement: "#statement"
proofs:
  - name: ordinary-pure cut duality and determinant on the doubled quadric
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Occupied quadric residual length budget

## Scope

A proper homogeneous pair of degrees \(a,b\) over an algebraically closed
field of characteristic zero whose whole cycle is supported on translated
rational quartics, with \(m=ab/4\). Fix an occupied spectral quadric
\(Q=V(\kappa)\) with total weight \(m_c\), and sort the Jordan lengths of
multiplication by \(\kappa\) on the generic local algebras over it as
\(\lambda_1\ge\cdots\ge\lambda_h>0\), with \(\lambda_{h+1}=0\).
For \(0\le j<\lambda_1\) set \(k=\#\{i:\lambda_i>j\}\).
Use the colon restriction \(\mathcal O_Q(-D_j)\mathcal I_{W_j}\) and
pure successive cut layer \(\mathcal L_j\) in the linked proof;
\(w_j=\ell W_j\), \(p_j=\ell(\mathcal L_j/\mathcal O_{D_j}(-2j))\).

## Statement

\[
 w_j+p_j=8(m-m_c)+8\sum_{i=1}^k\lambda_i+6k^2-4(a+b)k .
\]
When consecutive positive widths agree, \(D_{j+1}=D_j\) and
\(w_{j+1}<w_j\), \(p_{j+1}>p_j\). Thus at every strict break,
\[
 8(m-m_c)+8\sum_{i=1}^k\lambda_i+6k^2-4(a+b)k
 \ge\lambda_k-\lambda_{k+1}-1 .
\]
The polar map has derivative \(\gamma'(c)=-(m-m_c)/m_c\) at an occupied
mark. In particular constancy imposes the displayed inequalities
with \(m-m_c=0\).

## Proof

The [occupied-cut calculation](../arguments/torus/occupied_quadric_residual_layers.md#3-the-derivative-at-an-occupied-member-from-the-two-equations)
subtracts Euler characteristics of the ordinary and pure cuts using
the dualizing sheaf of the original CI. The
[strict-loss argument](../arguments/torus/occupied_quadric_residual_layers.md#4-strict-decrease-while-the-divisor-stays-fixed)
uses equality of successive colon ideals to produce a perfect module
on the doubled quadric whose determinant would be an unbalanced
line bundle on the reduced quadric, contradicting its lifting obstruction.

## Review

Independent reconstruction checked ordinary and pure layer definitions,
CI duality and signs, fixed-width equality and the determinant
obstruction. The linked exact controls check the two-mark quartic–quintic
and two incompatible hypothetical partitions.

## Limitations

A constant polar map fixes the occupied quadric, not the number of
curves on it; a singleton need not have one Jordan block. These are
necessary restrictions on actual pairs and do not settle existence.
