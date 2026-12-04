---
id: STCI-R-0103
type: result
title: Fixed whole-cycle mate uniqueness on an integral carrier
scope: "#scope"
statement: "#statement"
proofs:
  - name: degree exhaustion and codimension-one unit extension
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/results/whole_cycle_cofactor_and_spectral_comparison.md#review"
---

# Fixed whole-cycle mate uniqueness on an integral carrier

## Scope

Over an algebraically closed field of characteristic zero, let
\(S=k[x_0,x_1,x_2,x_3]\), let \(F\in S_a\) define an integral hypersurface,
and let \(b\ge a>0\), \(c=b-a\). Fix an effective profile
\(\sigma=\sum_i n_i[C_i]\) of total degree \(ab\), with distinct translated
quartics \(C_i\subset V(F)\), positive multiplicities, and generic points
\(\eta_i\). Require \(V(F)\) regular at every \(\eta_i\).
In the expression below, \(\mathcal O_F\) denotes the structure sheaf of
the hypersurface.

## Statement

For a fixed
profile \(\sigma=\sum n_i[C_i]\), of total degree \(ab\), the kernel
\[
 S_b/FS_c\longrightarrow
 \bigoplus_i\mathcal O_F(b)_{\eta_i}/
                 \mathfrak m_{F,\eta_i}^{n_i}\mathcal O_F(b)_{\eta_i}
 \tag{WC15}
\]
has dimension zero or one.

Equivalently, every nonzero degree-b class in the kernel defines the
same entire Cartier cycle and any two such classes differ by a nonzero
scalar.

## Proof

A nonzero class has at least those generic
orders; degree exhaustion leaves exactly that entire Cartier cycle.
For two such classes, their quotient is a unit at every codimension-one
point: use equal orders in the DVRs at the \(C_i\), and units elsewhere.
The integral hypersurface is \(S_2\), so this quotient and its inverse
extend across the remaining codimension-two set. Projectivity makes
them constants, proving uniqueness up to scalar modulo \(FS_c\).
Normality away from the prescribed components is not required.

The degree argument uses positivity of the degree of every additional
curve component. The hypersurface is Cohen--Macaulay and thus S2;
the quotient is a unit in every height-one local ring, so both it and
its inverse extend by the codimension-two extension property.

## Limitations

The proof is the fixed-profile step of [R-0088](whole_cycle_cofactor_and_spectral_comparison.md).
It gives uniqueness conditional on existence, not existence itself.
The original scope of translated quartics and characteristic zero is
retained; the proof uses only the regularity at the prescribed generic
points, the total degree, and the integral projective S2 carrier.
It does not require normality away from these points. Nor does uniqueness
remove the local or global cofactor extension obstructions in
[the whole-cycle application](../arguments/torus/whole_cycle_cofactor_transfer.md#6-a-fixed-whole-cycle-mate-is-one-line).
