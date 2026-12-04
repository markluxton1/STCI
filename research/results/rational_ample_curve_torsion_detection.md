---
id: STCI-R-0112
type: result
title: Local detection of Weil-class torsion along an ample rational curve
scope: "#scope"
statement: "#statement"
proofs:
  - name: connected cyclic cover and ample support connectedness
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/normal_carrier_symbolic_torsion.md#normal-carriers-global-torsion-is-exactly-the-local-index-obstruction"
---

# Local detection of Weil-class torsion along an ample rational curve

## Scope

Let `X` be a normal integral projective surface over an
algebraically closed field of characteristic zero. Let `C subset X`
be a smooth rational prime curve for which some positive multiple
`m C` is an ample Cartier divisor.

## Statement

Then localization gives an
injection

```
Tor Cl(X) -> product_{P in C} Cl(O_X,P).
```

More precisely, the order of any torsion Weil class `T` is exactly
the least common multiple of its local class orders at points of
`C`. Only finitely many singular points can contribute.

The hypothesis on `C` is satisfied by a mate: if `div(G)=m C` on a
projective hypersurface, then `O_X(m C)=O_X(b)` is ample. No claim
that reduced `C` itself is Cartier is used.

## Proof

First suppose a torsion class `T` is Cartier at every point of `C`,
and let its exact order be `t>1`. Choose a representing Weil divisor
`D` and a rational function `f` with `div(f)=tD`. Form the cyclic
cover associated with a `t`-th root of `f`, taking the normalization
in that function-field extension.

The extension has degree exactly `t`. Indeed, since the ground
field contains all roots of unity, a reducible Kummer polynomial
`Z^t-f` would make `f` a `p`-th power for some prime `p|t`. The
equality of divisors would then make `(t/p)D` principal, contradicting
the exact order of `T`. Thus the resulting finite normal projective
surface `Y` is integral and connected. Finiteness of normalization
holds for varieties over a field.

Equivalently, this is the standard reflexive cyclic algebra built
from the powers of `O_X(D)`. In codimension one it is an unramified
Kummer cover: the valuations of `f` are divisible by `t` and `t` is
invertible. Thus it is quasi-etale. Wherever `D` is Cartier, the
reflexive sheaf is an actual line bundle and its torsion
trivialization defines a finite etale `mu_t`-torsor. Since `D` is
Cartier at all points of `C`, the cover is finite etale on a
neighborhood of `C`.

Its restriction over `C=P^1` is a finite etale cover of degree `t`.
Such a cover is the disjoint union of `t` copies of `P^1`: for each
connected component, Riemann--Hurwitz for an unramified separable
cover gives `2g-2=-2d`, forcing `d=1`. Therefore the support of
`pi^*(m C)` is disconnected.

On the other hand, `pi^*(m C)` is an ample effective Cartier divisor
on the normal integral projective surface `Y`. Its support must be
connected. Here is a direct proof retaining the possibly singular
surface. A normal surface is Cohen--Macaulay and has a dualizing
sheaf. For an ample effective Cartier divisor `A`, Serre duality
and Serre vanishing give, for all sufficiently large `n`,

```
H^1(Y,O_Y(-nA)) = H^1(Y,omega_Y(nA))^* = 0.
```

Since `H^0(Y,O_Y)=k` and `H^0(Y,O_Y(-nA))=0`, the exact sequence
of `nA` gives `H^0(nA,O_{nA})=k`. Disconnected support would give a
nontrivial idempotent and at least two independent global sections,
a contradiction.

Hence a torsion class Cartier along `C` must be zero. Now let `T`
have order `t`, and let `h` be the least common multiple of its local
orders along `C`. Each local order divides `t`, so `h|t`. The class
`hT` is Cartier at every point of `C`; Cartierness is open, so it is
Cartier on a neighborhood of `C`. It is torsion and therefore zero
by the preceding argument. Thus `t|h`, and `t=h`.

This proof does not use simple connectedness of the entire surface,
the Picard group of a hypersurface, or smoothness of `Y`. In positive
characteristic the same proof applies to torsion of order prime to
the characteristic. No assertion about wild `p`-torsion follows.

The original [normal-carrier account](../arguments/carriers/normal_carrier_symbolic_torsion.md#normal-carriers-global-torsion-is-exactly-the-local-index-obstruction) records the complementary projective hypersurface proof using SGA 2 and the normal-surface Pic/Cl localization sequence. See also the existing primary cyclic-cover reference [Ambro, *Cyclic covers and toroidal embeddings*, §4, Lemmas 4.1–4.2](https://arxiv.org/abs/1310.3951).

## Limitations

The cyclic proof applies in positive characteristic to torsion of order prime to the characteristic only; it does not assert anything about wild p-torsion. For projective normal hypersurfaces, the stronger [Hodge and Picard saturation criterion R-0113](normal_carrier_hodge_and_exact_index.md) determines exact mate multiplicities without rationality of C. The present theorem is retained for general normal surfaces where that hypersurface input is unavailable. The existence of finite local indices is not itself a proof of global torsion or an existence theorem for mates.
