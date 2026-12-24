---
id: STCI-R-0185
type: result
title: Reconstructing a normal graph from two marked contact divisors
scope: "#scope"
statement: "#statement"
proofs:
  - name: "full nodal Cartier intersection and scalar reconstruction"
    at: "research/arguments/torus/paired_contact_reconstruction.md#exact-reconstruction-on-the-marked-curve"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "projection counts and label-retaining trace"
    at: "research/arguments/torus/paired_contact_reconstruction.md#what-projection-to-the-secant-base-forgets"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "weighted CI resultant reconstruction and cancellation"
    at: "research/arguments/torus/paired_contact_reconstruction.md#reading-the-two-resultants-of-a-singleton-ci"
    using: [STCI-R-0184]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual two-support quartic-quintic control"
    at: "research/arguments/torus/paired_contact_reconstruction.md#the-actual-quarticquintic-control"
    using: [STCI-R-0089, STCI-R-0147]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Reconstructing a normal graph from two marked contact divisors

## Scope

Characteristic zero over an algebraically closed field. One degree-d
normal graph in the balanced product frame of the fixed quartic, where
the quadric and paired-secant test sections have slopes \(u,-u\).
Their ruling parameters are \(u\) and \(k=u^2\). Unless a contact
component is explicitly retained, the graph is distinct from both test
sections. The geometric reconstruction precedes any CI-realization test.

## Statement

Write \(\gamma=[A:B]\), d nonnegative, and the two forms
\(f=sB-tA\), \(g=sB+tA\). The full Cartier intersection with the nodal
union of the two sections determines the graph up to its equation
scalar: restriction has acyclic kernel \(\mathcal O_E(d-2,-1)\).
Separated finite divisors of equal degree \(d+1\) instead determine
all possible graph pairs by the test
\[
 \lambda g(1,0)=f(1,0),\qquad \lambda g(0,1)=-f(0,1),\qquad
 [A:B]=[(\lambda g-f)/(2t):(\lambda g+f)/(2s)],
\]
keeping precisely the nonzero scalars with coprime resulting binary
forms. If at least one endpoint is free, realizable data give a unique
graph; if both are contacts and data are realizable, the allowable scalars form \(\mathbf G_m\)
minus at most two values. At a shared endpoint the minimum contact
order is one. One leading coefficient ratio in a common nodal
trivialization resolves the free scalar; a weighted Cartier section
\(n\Gamma\) retains its nth power.

For compatible off-endpoint simple disjoint projected contact data
with \(d\ge1\), retaining the unprojected quadric divisor and projected
cubic divisor gives \(2^d\) maps. If both are projected with mutually
distinct simple images, the count is \(2^{2d+1}\). Both are in a fixed
frame. For d=0 the unprojected quadric contact determines the constant
map; projected contact sets cannot be disjoint. Arbitrary repeated
contacts are handled by distributing weights over the two square roots,
copying endpoint weights, and performing the exact scalar and coprimality
test. On the entire finite primary summand over \(k=a^2\ne0,\infty\),
trace of the lifted coordinate is \(a(\ell_a-\ell_{-a})\), and length
is \(\ell_a+\ell_{-a}\). These recover the two distributed weights,
not the two local algebras.

For a weighted one-graph exceptional cycle of an actual singleton,
R-0184 permits enumeration of the possible vertical divisor and graph
from the two nonzero resultant divisors. All nonnegative degrees allowed
by the length bound must be included. Equal projected contact divisors
and a free endpoint force an even map; the quotient alone can lose
all their locations. The known actual \((4,5)\) pair has two supports
and local heavier-branch graph \(\gamma(u)=-1/u^4\); quadric and cubic
contacts are fifth roots of −1 and 1, respectively. Its calculated
resultants are \((1+u^5)^2\) and \(k^9(k^5-1)^2\) in affine charts,
with nine more zeros at infinity for the cubic. This is a multiple-support
control with actual local horizontal weight two, not a singleton
application of the correction in R-0184.

[Proofs and exact contact examples](../arguments/torus/paired_contact_reconstruction.md).

## Limitations

This determines a graph from suitably marked data and enumerates the
fiber of two resultant-divisor identities. It neither reconstructs an
embedded primary scheme nor shows that any candidate comes from two
homogeneous equations. Several horizontal graphs require separate
methods; projection loses labels and common factors.

## Review

Source `STCI-normal-map-reconstruction.tex`. Creative and constructive
comparison retained full Cartier restriction versus separated node
scalars, exact sign and repeated-root enumeration, the trace on the whole
primary summand, and the actual control's multiple-support scope.
Literature and fresh correctness reconstructed projective cohomology,
node gluing, scalar and coprimality tests, compatible counts, and the
explicit degree 10/28 residual restrictions; independent symbolic
calculations reproduced both affine resultants. Degree zero is included
in graph enumeration but not the disjoint-projection count.

Editorial and final integrated criticism checked the separated versus full
nodal data, correct compatibility conditions, weighted trace, and the
non-singleton control. No general existence or new priority follows.
