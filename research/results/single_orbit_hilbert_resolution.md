---
id: STCI-R-0189
type: result
title: Single-orbit toric Hilbert resolution and split equation bundles
scope: "#scope"
statement: "#statement"
proofs:
  - name: "six Graver systems and ten-ray minimal resolution"
    at: "research/arguments/torus/single_orbit_hilbert_surface.md#the-six-systems-and-the-hilbert-fan"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "graded boundary ideals and a length-two collision"
    at: "research/arguments/torus/single_orbit_hilbert_surface.md#the-middle-cubic-detects-what-the-chow-cycle-forgets"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "ruled divisor classes and exact splitting by characters"
    at: "research/arguments/torus/single_orbit_hilbert_surface.md#quadric-ruling-and-tautological-bundles"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "weight-space product comparison and exhaustive fixed-split count"
    at: "research/arguments/torus/single_orbit_hilbert_surface.md#two-plane-charts-and-multiplication-of-weight-spaces"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Single-orbit toric Hilbert resolution and split equation bundles

## Scope

Over an algebraically closed field of characteristic zero, for the positive
grading \(A=((1,1,1,1),(0,1,3,4))\) of \(k[z,x,y,w]\). The multigraded
Hilbert function is one on each occupied bidegree, zero otherwise. This is
the single reduced orbit's graded ideal compactification, not the general
ordinary Hilbert scheme or a multiple-structure realization space.

## Statement

The rank-two toric Hilbert scheme is the smooth ten-ray surface
\(S_{10}\), the minimal resolution of the normal single-orbit Chow
surface. In valuations of \(U=z^2y/x^3,V=z^3w/x^4\) the cyclic rays are
\[
(1,0),(1,1),(2,3),(1,2),(0,1),(-1,-1),(-3,-4),(-2,-3),(-1,-2),(0,-1).
\]
The quotient lines of the six Graver degrees
\((2,4),(3,3),(3,6),(3,9),(4,4),(4,12)\) determine the ideal,
subject to the multigraded compatibility equations. With
\(q=U/V,\eta=U^2/V\) and fixed \(\eta=\lambda\ne0\), the graded
limits at \(q=0,\infty\) respectively are
\[
(xy,x^3,y^3,zy^2-\lambda x^2w),\qquad
(zw,z^2y,xw^2,zy^2-\lambda x^2w).
\]
The Chow point and other five systems stay fixed at either end while the
middle cubic retains \(\lambda\). A length-two flat collision at a fixed quadric mark has a length-one scheme image under the spectral projection. The common quadric and middle cubic
meet in the orbit plus two residual lines.

On the quadric ruling \(f:S_{10}\to\mathbf P^1_q\) the tautological
quotient line of degree-weight \((d,\ell)\) satisfies
\[
 f_*L_{d,\ell}=\bigoplus_{n=\max(0,\lceil(\ell-d)/3\rceil)}^{\min(d,\lfloor\ell/3\rfloor)}
 \mathcal O(w_n),\quad
 w_n=\min(n,d-n,\ell-3n,d+3n-\ell).
\]
Its global sections equal the ambient weight space. The two special
fibers are reduced chains of lengths five and three. The Chow
hyperplane has \(H^2=6\) and intersects the general quadric fiber and
opposite fiber class in degrees two and three. A finite fixed
transverse scheme imposes precisely evaluation in these section spaces.
A trace on one interior quadric fiber of length greater than
\(n_{\max}-n_{\min}\) forces that quadric to divide the weight form.

Multiplication of two fixed weight spaces need not be surjective even
when their divisor-class sum agrees with another surjective split:
the two quartic-net spaces have rank eight in the nine-dimensional
\((8,16)\) space, whereas the Chow space of degree-weight \((6,12)\)
and the quadric space have rank nine. Exactly 39 occupied positive
bidegrees have no single split into two positive degrees with
surjective multiplication. The finite list through degree 31 is
exhaustive by the explicit fixed-divisor argument for \(d\ge32\);
this counts possible single splits, not minimal ring generators.

[Proofs and the finite enumeration](../arguments/torus/single_orbit_hilbert_surface.md).

## Limitations

The full Chow cycle does not specify all boundary ideals. The
tautological section computation is for the single-orbit toric Hilbert
scheme; fixed invariant transverse schemes permit evaluation, but a
moving thickening needs the actual longitudinal family. Neither the
six-system fan nor the multiplication count solves arbitrary-degree
singleton realization.

## Review

Source `STCI-orbit-quartics.md` corrected edition §§1–8,
`STCI-marked-arrangements.md` and `STCI-marked-quotients-and-fans.md`.
Independent creative comparison isolated the single-orbit Hilbert fan
from the two-label coarse fan and the distinction between a graded ideal
and its Chow cycle. Constructive reconstruction applied the rank-two
Hilbert scheme and supportive-degree theorems and derived the precise
bundle and multiplication formulas. Fresh independent correctness
reconstructed the fan, Graver lattice, boundary Gröbner ideals and
Hilbert series, complete ruling and splitting, the monomial product
images and the exact finite bound. Independent enumeration of the full
four-exponent lattice fibers through degree 31 gave the same 39.
Primary literature review verified the rank-two theorem, coherent
component fan and supportive degrees, and the finite atomic notion. The
Chow morphism assertion concerns only the coherent single-orbit closure,
not surjectivity for an arbitrary multigraded Hilbert scheme. An independent
editorial review kept the ruling and monomial count in one addressable
weight-space account, and distinguished one fixed split from ring
generation. The companion [four-label chain tower](../arguments/torus/free_mark_chain_tower.md)
is also independently reconstructed, with the common-pair-product
subtorus distinguished from the entire marking torus and the correct
cocharacter lattice. Neither the single-orbit Hilbert surface nor the
chain tower gives a new singleton exclusion.

The final integrated mathematical critic checked the arrangement owner,
normalized graph, marked quotient, Framework and strategic queue. The
single-orbit evaluation extension replaces the previously open refinement
step, not the separate flatness problem for the embedded graph or unions.
No priority change follows; the common two-end homogeneous source and full
multiplicity constraint remain essential.
