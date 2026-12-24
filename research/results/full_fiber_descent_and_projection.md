---
id: STCI-R-0172
type: result
title: Full finite fibers of actual translated-cycle equations and noncyclic projection controls
scope: "#scope"
statement: "#statement"
proofs:
  - name: "rectangle finite flat map and selected weight comparison"
    at: "research/arguments/torus/full_finite_fiber_descent.md#scope-and-the-two-opposite-equation-systems"
    using: [STCI-R-0038, STCI-R-0083]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "Fitting and relative residue full-fiber criterion"
    at: "research/arguments/torus/full_finite_fiber_descent.md#intrinsic-criterion-for-an-entire-inverse-image"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual noncyclic projection controls"
    at: "research/arguments/torus/last_power_projection_control.md#necessary-spectral-image-test"
    using: [STCI-R-0147]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Full finite fibers of actual translated-cycle equations and noncyclic projection controls

## Scope

Characteristic zero over an algebraically closed field, proper homogeneous
CI whose entire cycle consists of translated rational quartics. Take the
generic longitudinal slice in the mark torus over \(K=k(t)\), with
\(q=U/V\). Retain the actual homogeneous equation spaces. The two
explicit unbounded-degree controls use characteristic zero and the
second uses a coefficient transcendental over \(\mathbf Q\).

## Statement

An invariant ideal (in particular a reduced translated CI) determines
the finite flat map of degree \(ab/4\) obtained by varying the constants
of its two opposite eigenform polynomials. Every nearby fiber has
trace zero of \(q\). For mixed generators the selected pure-power
weight rows define a larger balanced collection; its equality with
the largest constant subscheme is necessary to use the entire
selected fiber. This is a test, not an automatic equality.
[Actual finite map and rectangle](../arguments/torus/full_finite_fiber_descent.md#scope-and-the-two-opposite-equation-systems).

For a specified finite locally free map, rank \(d\), with covering algebra
\(B\) over \(R\) and finite slice \(N=B/I\), the maximal full inverse
image in the slice has base ideal \(J=\operatorname{Fitt}_{d-1}^R(N)\).
For a finite flat Gorenstein map and dualizing generator \(\lambda\),
\(N/\operatorname{im}\ker\lambda\cong R/J\) as modules, so its
length is \(d\dim_K(R/J)\). For a power basis in \(q\) this is
\(d\dim_K(N/E_{d-2})\), where \(E_j=\sum_{i=0}^j q^i\operatorname{im}R\).
The rectangle's residue last direction can instead have exponent
\(\min(a,b)-1\). [Proof and linkage](../arguments/torus/full_finite_fiber_descent.md#intrinsic-criterion-for-an-entire-inverse-image).

The known (4,5) source has two balanced pairs in its cycle but just one
full reduced inverse-image pair for the outer cubic quotient.
In other examples the minimal balanced group can have arbitrarily
large prime size. [Explicit controls](../arguments/torus/full_finite_fiber_descent.md#two-finite-map-controls).
There are actual reduced and genuinely mixed doubled CIs for which
the scheme image on the quadric line has **no nonempty balanced
divisor**, although the whole cycle balances and the natural graph
map does have a complete fiber. A trace-zero finite flat cover
cannot then retain an independent last power of \(q\). The distinction
is between the minimal polynomial on the image and the weighted
cycle characteristic polynomial.
[Proof and examples](../arguments/torus/last_power_projection_control.md).

## Limitations

These results concern complete pullbacks for a specified finite map, not
classifying all balanced subcycles or presenting their pure closures by two
equations. A nonzero-period source is not covered by the negative
noncyclic controls, which have zero total period. No general existence
of a nonempty balanced subcycle or of a suitable common finite map follows.

## Review

Version-0 sources `STCI-common-finite-maps.tex` and
`STCI-last-power.tex`. Fitting ideals, finite Gorenstein duality,
Cayley--Hamilton and linkage are existing mathematics. The actual
opposite-weight rectangle and residual complete-fiber extraction,
plus the unbounded noncyclic projection controls, are the scoped
applications. Fresh-context review reconstructed the rectangle and
its weight-zero summand, dual full-fiber detection and linkage, the
two cubic and quartic finite-map controls, corrected prime-binomial
example, and the Galois/noncyclic mixed family. Independent exploration,
constructive, literature and editorial perspectives checked scope,
classical inputs, the reciprocal/ratio corrections and source coverage.
No literature-priority claim.
