---
id: STCI-R-0110
type: result
title: Purity of the normalization quotient gives generic-to-global descent
scope: "#scope"
statement: "#statement"
proofs:
  - name: support of the section obstruction
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/conductor_descent_algebra.md#7-what-is-reusable-and-what-remains-to-compute"
---

# Purity of the normalization quotient gives generic-to-global descent

## Scope

Let ν:S→X be a finite birational normalization of an integral surface,
and let

    M=ν_*O_S/O_X.

Assume M is pure of dimension one: it has no nonzero coherent subsheaf
supported on finitely many points.

## Statement

If L is invertible on X, then a global
section s of ν^*L descends to a section of L if and only if its germ
belongs to L at every generic point of Supp(M).

## Proof

Proof. Its image σ in M⊗L is a global section. If its generic germs
vanish, the coherent subsheaf generated locally by σ has finite support.
Purity makes this subsheaf zero, so σ=0 and s descends. Necessity follows
from the defining exact sequence. For a one-dimensional Cohen–Macaulay
module, purity follows either from a nonzerodivisor killing no finite
length submodule, or from the absence of embedded associated primes;
the latter is [Stacks, Lemma 10.103.7](https://stacks.math.columbia.edu/tag/00N2).

It is essential that these generic tests use the full Artinian conductor
algebras, rather than only their residue fields. Purity removes an extra
obstruction supported at finitely many points only after the entire
generic obstruction has vanished. The [tensor equalizer counterexample](../arguments/carriers/conductor_descent_algebra.md#1-actual-membership-is-stronger-than-a-tensor-equalizer) illustrates failure of actual membership even when weaker tests pass.

## Limitations

When M=0, descent is immediate. Otherwise purity is a hypothesis of the local-to-global step, not a substitute for full generic membership. In the [fixed-carrier setting R-0003](fixed_carrier_conductor_criterion.md), the Cohen--Macaulay surface and finite normal surface normalization give purity by the depth lemma, as proved in the [carrier account](../arguments/carriers/fixed_carrier_descent_and_cartier_models.md). Other hypotheses there ensure the appropriate upstairs section, conductor membership and ambient lift. No assertion of descent based only on reduced conductor algebras is made.
