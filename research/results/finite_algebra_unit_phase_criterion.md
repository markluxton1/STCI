---
id: STCI-R-0101
type: result
title: Exact unit-power descent in finite characteristic-zero algebras
scope: "#scope"
statement: "#statement"
proofs:
  - name: canonical etale lifts and the logarithmic defect
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/projection_torsion_and_rational_phase_bounds.md#4-the-logarithmic-defects-are-bounded-algebraic-equations"
---

# Exact unit-power descent in finite characteristic-zero algebras

## Scope

Let F=k(x), with k an algebraically closed field of characteristic zero, and let A subset B be an injective unital inclusion of finite-dimensional commutative F-algebras, allowing products. Write N_A,N_B for their nilradicals and identify their finite etale reductions K=A/N_A, E=B/N_B with the canonical compatible etale subalgebras of A and B. Take a unit u in B and write u=v exp(w), with v in E^* and w in N_B. Put D_A=E tensor_K E and rho=(v tensor 1)/(1 tensor v).

## Statement

For every positive integer n,

    u^n in A iff w in N_A and rho^n=1.

Thus a positive power descends exactly when the full logarithmic defect vanishes modulo N_A and rho is torsion. When descent occurs, the least positive exponent is the order of rho. The criterion applies to products as well as local algebras.

## Proof

Here is the relevant finite-algebra construction. Let `F=k(x)` and let
`A subset B` be one of the resulting finite-dimensional commutative
`F`-algebra inclusions, allowing products. Write `N_A,N_B` for their
nilradicals. Characteristic zero makes the residue algebras finite
etale. Their unique etale lifts give compatible subalgebras

```
A=K direct_sum N_A,       B=E direct_sum N_B.
```

For a unit `u` representing `Q` in a target frame, write uniquely

```
u=v exp(w),       v in E^*, w in N_B.
```

Then for every positive integer `n`,

```
u^n in A iff w in N_A and v^n in K.                     (5)
```

Indeed the etale and nilpotent parts of `u^n` are `v^n` and `nw`;
characteristic zero gives `nw in N_A iff w in N_A`. Put

```
D_A=E tensor_K E,        rho=(v tensor 1)/(1 tensor v).
```

The injective finite etale map `K -> E` is faithfully flat, including
when both are products. Its equalizer identity gives

```
v^n in K iff rho^n=1.                                  (6)
```

Thus eventual descent is exactly a nilpotent equation `w in N_A`
together with a residual torsion test. Once eventual descent holds,
the least exponent at this model is the exact order of `rho`.

The canonical lifts follow from the unique lifting property for finite etale F-algebras across the nilpotent ideals ([Stacks, formally etale maps](https://stacks.math.columbia.edu/tag/00UP)). The map K -> E is injective between finite etale algebras, hence faithfully flat, so the equalizer assertion is the usual faithfully flat descent identity ([Stacks, faithfully flat descent](https://stacks.math.columbia.edu/tag/03O6)).

## Limitations

The proof uses only finite-dimensionality and characteristic zero in the finite-algebra step; the scope above retains the source projection setting. The algebraic parameter-stratification and generic-to-global steps of [R-0004](projection_phase_reduction.md) are separate. The [full conductor algebra](../arguments/carriers/conductor_descent_algebra.md#2-powering-cannot-repair-unit-nilpotent-jets) treats general finite Noetherian Q-algebras and the [Artinian unit quotient](../arguments/carriers/conductor_descent_algebra.md#8-full-unit-quotient-and-its-canonical-torsion-lift) distinguishes residual torsion from actual torsion. The test here uses the reduced etale tensor product only after imposing the full logarithmic equation, not a tensor equalizer on the original nonreduced extension.
