---
id: STCI-R-0111
type: result
title: Picard injectivity on a doubled divisor of positive bidegree
scope: "#scope"
statement: "#statement"
proofs:
  - name: ambient logarithmic Chern class and ruling cohomology
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/spectral/spectral_torsion_and_syzygy_splitting.md#independent-audit-double-divisor-picard-detection-and-nonreduced-moving-roots"
---

# Picard injectivity on a doubled divisor of positive bidegree

## Scope

For the differential restriction step let X be smooth over a field, D an effective Cartier divisor, and L a line bundle. For Picard injectivity let S=P1 x P1 over a field of characteristic zero and D an effective Cartier divisor of bidegree (a,b) with a,b>0. No reducedness or smoothness of D is required.

## Statement

Triviality of L on 2D kills its ambient Hodge first Chern class on D. In the product-surface setting this implies that Pic(S) -> Pic(2D) is injective: O_S(u,v) trivial on 2D forces u=v=0. The statement is about restriction of ambient line bundles, not surjectivity onto the Picard group of the double.

## Proof

### Differential restriction

**Lemma 1.** Let `X` be a smooth scheme over a field, `D` an effective
Cartier divisor, and `L` a line bundle. If `L|2D` is trivial, then the
Hodge first Chern class

    c1(L) in H1(X,Omega_X)

restricts to zero in `H1(D,Omega_X|D)`.

**Proof.** Let `I=I_D`. On a sufficiently fine affine cover of `D`, choose
frames of `L` lifting a fixed trivialization on `2D`. Such frames exist
after shrinking ambient open sets: a lift of a unit modulo `I^2` is a
unit near `D`. The resulting transition functions satisfy
`g_ij=1 mod I^2`. The Leibniz rule gives `d(I^2) subset I Omega_X`.
Consequently `(dg_ij)/g_ij` restricts to zero in `Omega_X|D`.
These logarithmic differentials represent the restriction of `c1(L)`,
proving the claim. Equivalently, differentiation of a lift defines a
map `O_2D -> Omega_X|D`, independent of the lift because
`d(I^2) subset I Omega_X`, and it annihilates the transition cocycle of
a trivial line bundle. This argument does not require `D` to be smooth
or reduced. Square.

The use of **ambient** differentials restricted to `D`, rather than
`Omega_D`, is essential. Triviality only on `D` would not prove the lemma.

### Picard injectivity

**Theorem 2.** Let `D subset S=P1 x P1` be an effective Cartier divisor of
bidegree `(a,b)` with `a,b>0`, over characteristic zero. Then

    Pic(S) -> Pic(2D)

is injective. More explicitly, if `O_S(u,v)|2D` is trivial, then
`u=v=0`. The divisor `D` may be singular, reducible, or nonreduced.

**Proof.** The restriction sequence for ambient differentials is exact:

    0 -> Omega_S(-D) -> Omega_S -> Omega_S|D -> 0.

Since

    Omega_S(-D)=O(-a-2,-b) direct sum O(-a,-b-2),

Kunneth and the usual cohomology of `P1` give
`H1(S,Omega_S(-D))=0`. Indeed, each Kunneth summand contributing to `H1`
has an `H0(P1,O(c))` factor with `c<0`. Hence

    H1(S,Omega_S) -> H1(D,Omega_S|D)

is injective. By Lemma 1, triviality on `2D` forces
`c1(O_S(u,v))=0` in `H1(S,Omega_S)`.

For completeness, `H1(S,Omega_S)=k direct sum k`, one summand for each
ruling. On a standard two-chart cover of `P1`, the transition `z` of
`O(1)` gives the nonzero Cech class `dz/z` in `H1(P1,Omega_P1)`.
The two ruling classes therefore form a basis, and
`c1(O_S(u,v))=(u,v)` in this basis, up to simultaneous conventions for
sign. Characteristic zero implies `u=v=0` as integers. Square.

This is a restriction theorem for line bundles on `S`. It is not an
assertion that all line bundles on `2D` come from `S`.

The standard logarithmic Chern class is documented in [Stacks, Section 50.9](https://stacks.math.columbia.edu/tag/0FLE); the cohomology on the rulings uses [Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS). The product argument and its counterexamples are reconstructed in the [original proof review](../arguments/spectral/spectral_torsion_and_syzygy_splitting.md#independent-audit-double-divisor-picard-detection-and-nonreduced-moving-roots).

## Limitations

The characteristic-zero step detects integer ruling degrees, not merely their reductions in the field. In positive characteristic the [separately reconstructed prime-to-characteristic application](../arguments/spectral/spectral_torsion_and_syzygy_splitting.md#prime-to-characteristic-spectral-descent-excludes-repeated-moving-components) retains the weaker divisibility conclusion and the diagonal p-power counterexample. The [spectral-root application R-0011](moving_nonreduced_spectral_root_obstruction.md) additionally uses finite flatness and positive movement to guarantee positivity of every repeated component. The proof is not an ambient formal-neighborhood lifting theorem.
