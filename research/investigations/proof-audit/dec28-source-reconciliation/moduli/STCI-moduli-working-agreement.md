# Moduli of translated quartics
## Working agreement · 27 December 2026

### The question that guides the construction

Work over an algebraically closed field of characteristic zero in a fixed \(\mathbf P^3\). Given a cycle
\[
Z=\sum_{i=1}^{r}n_i[C_{p_i}],\qquad
p_i=(u_i,v_i)\in T=\mathbf G_m^2,\qquad
C_{u,v}=[s^4:s^3t:u st^3:v t^4],\qquad
\sum_i n_i=m,
\]
with distinct \(p_i\), **which embedded schemes have fundamental cycle \(Z\), and which of them are homogeneous complete intersections?**

We want to understand the choices over each cycle and how those choices vary as the cycle changes. The case \(Z=m[C]\) is the original set-theoretic complete intersection problem as \(m\) varies. Cycles with several support points are part of the problem in their own right.

### What we want to recover

- **The cycle.** Labels make deletion possible. The underlying cycle retains multiplicities and forgets the ordering. We may first construct spaces of \(m\) marked points with a diagonal \(T\)-action and then take quotients. We would like a combinatorial description of which orbits occur together in stable limits. Keep track of how to recover the answer over a specified embedded cycle.
- **The schemes over it.** Include thickenings that vary along the curves. Distinguish pure curves from extra zero-dimensional structure and separate Hilbert polynomials when studying flat families. Proper complete intersections are pure. For a reduced cycle the reduced union is the unique pure choice.
- **The equations.** Determine how the choices affect the homogeneous ideal. For each \(ab=4m\), ask whether two forms of degrees \(a,b\) cut out the whole scheme. Distinguish recognizing a given CI from deciding whether any such scheme exists over \(Z\).

The [fixed-cycle description](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/full_chow_scheme_fibers.md) classifies individual pure curves by their embedded generic ideals. The outstanding task is to organize these choices in families and understand which satisfy the global equation conditions in arbitrary degrees.

### What we would like the moduli spaces to do

Seek one symmetric system with compatible forgetful maps. Beyond the initial spaces, aim for a closed immersion
\[
\overline M_J\longrightarrow\prod_{j\in J}\overline M_{J\setminus\{j\}} .
\]
This asks for reconstruction through all single deletions together, including boundary points and infinitesimal directions. Specify what each space parametrizes and what deletion retains when marks coincide. Deleting one copy of a repeated component need not specify a unique subscheme. A smaller subcycle need not itself support a CI.

Also test hübschness, flat forgetful maps, embeddings of their fibers into broken toric varieties, and recovery of the tropicalization as a linear slice of the product of smaller tropicalizations. Check flatness of embedded families in \(\mathbf P^3\) separately. The [closed immersion theorem for stable pointed curves](https://arxiv.org/abs/1103.4661) (Theorem 1.3) and the [toric family theorem](https://arxiv.org/abs/math/0702505) (Theorem 1.18, type D) are models for these goals.

### How we judge a construction

**The properties above are goals to investigate.** Decide which to pursue by asking what each helps us recover about schemes or their equations. Two examples illustrate the tradeoffs.

1. In the coordinates \(x=u-1, y=v-1\) of *STCI-three-colliding-marks.md*, §§1–4, the triples \((y-cx^2,x^3)\) for \(c=1,2\) have identical pairwise limits. Their pure embedded curves have the same Hilbert polynomial, yet only the first lies on a quartic surface. If reconstruction fails, identify exactly what remains to be supplied over the smaller configurations.
2. Over \(3[C_{1,1}]+2[C_{1,-1}]\), the [proper \((4,5)\) CI ideals](https://github.com/markluxton1/STCI/blob/main/research/results/quartic_quintic_ideal_fiber.md) form a \(\mathbf G_m\)-family. The longitudinal torus fixes every translate and moves these ideals transitively. A construction restricted to invariant schemes misses this entire family.

No particular surface, list of exclusions, stability rule, quotient, or compactification is fixed in advance. If a model omits cycles or identifies schemes, state its scope and check what happens to the omitted information. A useful partial result can be a description of exactly what the forgetful maps leave undetermined.
