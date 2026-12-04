---
id: STCI-R-0113
type: result
title: Hodge equality and exact mate degrees on normal hypersurface carriers
scope: "#scope"
statement: "#statement"
proofs:
  - name: Hodge index and flat-cohomological Lefschetz saturation
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/normal_carrier_divisor_geometry.md#divisor-equality-and-local-socle-criteria-on-a-normal-carrier"
---

# Hodge equality and exact mate degrees on normal hypersurface carriers

## Scope

Let `k` be algebraically closed, of arbitrary characteristic. Let

```
X subset P3_k
```

be a normal integral hypersurface of degree `a`, let `H=O_X(1)`, and let
`C subset X` be an integral curve of degree `e`. If `C` is `Q`-Cartier, its
rational self-intersection `C^2` is defined.

## Statement

**Extremal-ray theorem.** The following conditions are equivalent.

1. There is a hypersurface `G` not containing `X` such that
   `Supp(X intersect G)=C`.
2. Some positive Cartier multiple of `C` is linearly equivalent to a
   positive multiple of `H`.
3. `C` is `Q`-Cartier and

   ```
   C^2=e^2/a.
   ```

4. `C` is `Q`-Cartier and its numerical class is `(e/a)H` in
   `N^1(X)_Q`.

Thus, for normal hypersurface carriers in any characteristic, there is no
additional global torsion or ambient-lifting condition after the
`Q`-Cartier self-intersection reaches the Hodge-index boundary.

Once these conditions hold, put R=lcm_P r_P for the actual local Cartier indices of C, and g=gcd(a,e), mu=a/g, v=e/g. Then mu divides R, RC is linearly equivalent to (eR/a)H, and the possible mate degrees are exactly positive multiples of eR/a. The minimum generic intersection multiplicity is R. Equivalently the primitive Weil class mu C-vH has order R/mu.

## Proof

### Hodge equality

The implications (1) => (2) => (3) are immediate but are included to fix
the exact multiplicities. If the mate has degree `b` and divisor `mC` on
`X`, then

```
mC ~ bH,             me=ab,
C^2=(b/m)(H.C)=e^2/a.
```

Condition (4) also follows.

Assume (3). Put

```
g=gcd(a,e),     mu=a/g,     v=e/g,
Delta=mu C-vH in Cl(X)_Q.
```

Then

```
Delta.H=mu e-v a=0,
Delta^2=(a/g^2)(aC^2-e^2)=0.                       (1)
```

Choose a positive integer `q` such that `L=q Delta` is Cartier. The Hodge
index theorem for the normal projective surface `X` says that the
intersection form is negative definite on `H^perp subset N^1(X)_R`.
Equation (1) therefore makes `L` numerically trivial.

For this upgrade use the strongest available complete-intersection theorem (extending the characteristic-zero saturation result of Hartshorne--Polini, Lemma 7.6):
Česnavičius–Scholze, [*Purity for flat cohomology*](https://annals.math.princeton.edu/2024/199-1/p02),
Corollary 7.2.3, proves that `Pic(X)/Z[H]` is torsion-free for
every projective complete intersection of dimension at least two over a
field. Cotner–Zavyalov, [*Lefschetz theorems in flat cohomology and applications*](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64),
Theorem 1.1.8, also establish triviality of the numerically trivial Picard
scheme. Both statements apply to singular hypersurfaces in arbitrary
characteristic. Thus L is linearly trivial.

In particular some positive multiple of Delta is principal. The
canonical section of the resulting positive Cartier multiple of C,
transported through its equivalence to dH, lifts to an ambient degree-d
form using the hypersurface sequence and
`H^1(P3,O(d-a))=0`. Its restriction is nonzero and has exactly the
required divisor. This proves (1). Hodge index gives (3) iff (4).
No local Jacobian formula, rationality, or characteristic-zero Bertini
is needed here. Those hypotheses are retained wherever used later.

**Broader fixed-carrier scope.** Hartshorne--Polini, Lemma 7.6 ([2015](https://arxiv.org/abs/1301.3222)), already gives hyperplane saturation for possibly nonnormal surfaces in characteristic zero. The 2024 theorem extends it, rather than supplying a new characteristic-zero principle. The [normalized Hodge/ almost-Cartier theorem AC1--AC3](../arguments/carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices) gives this exact mate criterion with normality dropped, provided the support is generically regular on the carrier and its actual downstairs almost-Cartier class has finite order modulo Picard. It also describes the relation to the normalization and conductor descent indices.

### Exact mate degree

Assume the equivalent conditions of the Hodge-equality statement. For every point of `C` on
`Sing(X)`, let `r_P` be the actual local Cartier index, and put

```
R=lcm_P r_P,       g=gcd(a,e),
mu=a/g,            v=e/g.
```

The flat-cohomological Lefschetz theorem above gives the stronger
integral statement: RC is Cartier, and its class has torsion image in
Pic(X)/Z[H] by existence of a mate. That quotient is torsion-free, so

```
RC ~ (eR/a)H,       a | eR,       mu | R.           (8)
```

Conversely, any mate multiplicity is a positive multiple of R by
Cartierness. The ambient restriction map is surjective, so RC itself is
realized by a mate. In particular the actual invariants are

```
t = R/mu,    b_min = v t = eR/a,                   (9)
n_min = R,   b = k b_min (k positive integer).      (10)
```

Here t is the order of the integral Weil class Delta=mu C-vH:
for a positive integer j, j Delta is principal exactly when j mu C is
linearly equivalent to j v H. By (8) this holds exactly when R divides
j mu. Since mu divides R, the least such j is R/mu. Its divisibility condition

```
a divides e R                                     (11)
```

strictly strengthens the earlier self-intersection integrality
a divides e^2 R. This uses no genus restriction and holds in every
characteristic on a fixed normal hypersurface; no assertion about the
characteristic of the local power-socle formulas follows. The older
rational-ample torsion-detection theorem remains valuable for general
normal surfaces not known to have a saturated hyperplane class.

This is not an effective classification of all normal carriers: computing
`C^2`, the local indices and the full defects can still be difficult, and
unbounded indices occur even in elementary local hypersurface models.

## Limitations

The proof invokes the established Hodge index theorem and the stated complete-intersection Picard saturation and numerically trivial Picard results, not a new general Lefschetz theorem. It characterizes mate existence on a specified normal carrier in arbitrary characteristic; it does not decide which carriers satisfy equality. The [fixed-carrier conductor criterion R-0003](fixed_carrier_conductor_criterion.md) applies to nonnormal carriers under its separate hypotheses. The [rational-ample torsion detection theorem R-0112](rational_ample_curve_torsion_detection.md) is a distinct result on general normal surfaces. Pointwise socle identities, low-index exclusions and cyclic-cover Euler calculations in the source have their own assumptions.

The broader [normalized Hodge and actual almost-Cartier monoid theorem R-0114](normalized_hodge_almost_cartier_monoid.md#supersession) subsumes this normal singleton criterion. The present proof is retained as the direct normal case and explains the exact-index argument independently of conductor notation.
