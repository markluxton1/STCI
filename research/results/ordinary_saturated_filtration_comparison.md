---
id: STCI-R-0095
type: result
title: Ordinary torsion and saturated layer generation defects
scope: "#scope"
statement: "#statement"
proofs:
  - name: exact filtration comparison and telescoping of lengths
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/spectral/spectral_torsion_and_syzygy_splitting.md#3-the-sharper-first-defect-upper-budget"
---

# Ordinary torsion and saturated layer generation defects

## Scope

In the setting of [R-0093](local_exact_order_normal_flatness.md), retain
the actual lci thickening with unique smooth integral reduced support,
and the full generic coprime binary CI of degrees 2 <= r <= s.
Do not assume exact transverse special order. Write A=O_Y, J=I_C A,
d=r+s-2. Purity and generic nilpotence give J^(d+1)=0, by the same
purity argument as in R-0093, before its special-fiber order argument.

## Statement

Let `P_i` be the saturation
of `J^i` and write

    L_i=J^i/J^(i+1),       T_i=torsion(L_i),
    D_i=P_i/J^i,           C_i=P_i/(J^i+P_(i+1)),
    B_i=P_i/P_(i+1).

The kernel of the canonical map `L_i->B_i` is exactly `T_i`; its image is
`F_i=L_i/T_i`. There are canonical exact sequences

    0 -> F_i -> B_i -> C_i -> 0,
    0 -> T_i -> D_(i+1) -> D_i -> C_i -> 0.                (12)

In particular the pointwise lengths satisfy

    length(T_i)=length(D_(i+1))-length(D_i)+length(C_i),
    sum_i length(T_i)=sum_i length(C_i).

Here D_0=D_(d+1)=0.

## Proof

The second sequence follows by mapping `P_(i+1)/J^(i+1)` to `P_i/J^i`;
its kernel is `(P_(i+1) intersect J^i)/J^(i+1)`, exactly the torsion of
`L_i`. Pointwise lengths therefore satisfy

    length(T_i)=length(D_(i+1))-length(D_i)+length(C_i).

Since `D_0=D_(d+1)=0`, this telescopes to

    sum_i length(T_i)=sum_i length(C_i).                  (13)

## Limitations

The two filtrations need not coincide. The torsion of an ordinary layer
is not the generation cokernel of the corresponding saturated layer.
The [exact-order theorem R-0093](local_exact_order_normal_flatness.md)
makes every defect vanish only under its own stronger hypothesis.
The [nonsaturated resultant budget R-0016](nonsaturated_first_relation_resultant.md)
uses the length comparison without that hypothesis; this is a separate
defect from the filtered-equation comparison of
[R-0030](local_filtration_comparison_defect.md).
