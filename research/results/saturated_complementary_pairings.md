---
id: STCI-R-0092
type: result
title: Perfect complementary pairings for saturated normal layers
scope: "#scope"
statement: "#statement"
proofs:
  - name: purity and Gorenstein duality on the saturated filtration
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/spectral/saturated_duality_and_moving_powers.md#7-arbitrary-conormal-the-resultant-upgrade"
---

# Perfect complementary pairings for saturated normal layers

## Scope

Let C be a smooth connected projective curve in a smooth threefold X over an
algebraically closed field, and let Y be an actual lci thickening with
unique reduced support C. Set A=O_Y, J=I_C A. The full generic ordinary
associated graded algebra is a binary complete intersection of coprime
forms of degrees 2 <= r < s. Put d=r+s-2.
There is no saturation hypothesis on the first actual relation and no
balanced-conormal hypothesis. The duality argument is characteristic-free.

## Statement

Let P_i be the saturation of J^i in A, B_i=P_i/P_(i+1), and S=Ann_A(J).
Then J^(d+1)=0, P_0=A, P_1=J, P_(d+1)=0, and S=B_d is a line bundle.
Each B_i is a vector bundle on C; P_i P_j is contained in P_(i+j).
Moreover,

    Ann_A(P_i)=P_(d+1-i),
    B_(d-i)=Hom_C(B_i,S).

The isomorphism in the second formula is induced by multiplication:
the complementary saturated layers pair perfectly into the socle line.

## Proof

The [socle-line and Gorenstein duality input](../arguments/normal-geometry/socle_and_loewy_bounds.md#source-2026-10-13-generalization-socle-independent-auditmd)
is the same one used in the original saturated-filtration argument.

Because `Y` is a pure one-dimensional lci scheme with unique reduced
support `C`, a generically zero subsheaf of `A` is zero. The generic
socle degree is `d`, so `J^(d+1)=0` globally.

Let `P_i` be the saturation of `J^i` in `A`, meaning the inverse image of
the maximal finite-support subsheaf of `A/J^i`. Locally it is the
inverse image of `(J_eta)^i` in `A_eta`. We have

    P_0=A,        P_1=J,        P_(d+1)=0,
    P_i P_j subset P_(i+j),     J P_i subset P_(i+1).

The product inclusions hold generically, then globally by saturation.
Every `A/P_i` is CM of dimension one or zero, and

    B_i=P_i/P_(i+1)

is a vector bundle on `C`: it embeds in the pure sheaf `A/P_(i+1)` and
is annihilated by `J`.

Let `S=Ann_A(J)`. The accepted socle theorem makes `S` a line bundle
on `C`. For the generic Artin Gorenstein algebra, the generic Gorenstein graded
algebra has symmetric Hilbert function and gives

    Ann_(A_eta)((J_eta)^i)=(J_eta)^(d+1-i).              (4)

One can check the equality without assuming a homogeneous splitting of
`A_eta`: the right side annihilates `(J_eta)^i`, and its length is the
length of `A_eta/(J_eta)^i` by Hilbert-function symmetry. Frobenius
duality gives exactly that length for the annihilator, so inclusion is
equality.

Each `Ann_A(P_i)` is saturated. Indeed, if a section is generically in
this annihilator, its products with `P_i` vanish generically in the pure
sheaf `A`, and therefore vanish. Consequently equality of generic
fibers in (4) yields

    Ann_A(P_i)=P_(d+1-i).                               (5)

Apply `Hom_A(-,A)` to

    0 -> B_i -> A/P_(i+1) -> A/P_i -> 0.

The first sheaf Ext of the CM quotient `A/P_i` into the Gorenstein
curve `A` vanishes. Thus the dual sequence is exact, and (5) gives

    B_(d-i)=Hom_A(B_i,A)=Hom_C(B_i,S).                  (6)

The map is induced by multiplication. In particular all complementary
pairings `B_i tensor B_(d-i) -> S` are perfect on all of `C`.

This is a statement about the saturated filtration. It permits torsion
in the original ordinary layers, and requires no global retraction
`Y->C` or splitting of the formal neighborhood.

## Applications and limitations

This is the shared duality mechanism in [R-0010](saturated_first_relation_normal_flatness.md)
and [R-0016](nonsaturated_first_relation_resultant.md).
It concerns the saturated filtration only. It does not imply that ordinary
powers are saturated, that the ordinary graded algebra is flat, or that the
first relation is saturated. Those are separate questions. The original
[arbitrary-conormal argument](../arguments/spectral/saturated_duality_and_moving_powers.md#7-arbitrary-conormal-the-resultant-upgrade)
retains the characteristic-independent use of this pairing.
