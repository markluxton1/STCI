# Power compression on elliptic octics and genus-one quintics

Reviewed conditional applications of conductor power compression. The local algebra is already proved in
[R-0109](../../results/unit_power_nilpotent_descent.md) and the
[conductor algebra](conductor_descent_algebra.md#3-reduced-generic-phases-and-the-unibranch-bound).
Use [R-0110](../../results/pure_normalization_quotient_descent.md) for
generic-to-global descent. No new local power lemma is required.

## Elliptic octic: exact minimum on a fixed full-support fiber

Fix a smooth basepoint-free birational fiber of the
[elliptic construction](elliptic_double_inverse_construction.md)
in characteristic zero with full reduced inverse support. Put \(e=Q_0\),
with divisor \(E\) upstairs and \(e\) a section of the pulled-back
hyperplane bundle. Every possible mate pulls back to a scalar multiple
of \(e^b\). At the generic point of the marked curve, the
[conductor coefficient one](elliptic_double_inverse_construction.md#the-generic-double-branch-has-conductor-coefficient-one)
puts \(e\) in the conductor already. At each off-marked conductor
component it is a unit in a downstairs frame.

The [full inverse support test](../../frameworks/carrier-normalization/open_carrier_cases.md#full-inverse-support-in-the-elliptic-construction)
precedes this calculation. It concerns every point of the residual
scheme, before any birationality or descent conclusion.

Take the lcm \(N\) of the minimum reduced orders at all off-marked
generic conductor points (empty lcm one), computed from geometric
branch-value ratios. If any ratio is not torsion, no mate exists.
Otherwise test full membership of \(e^N\) in those local rings. By
R-0109, if any positive power descends then this one does; conversely
the test plus the marked conductor condition and purity of the
normalization quotient on the hypersurface gives global descent.
The hypersurface sequence lifts to an ambient equation, since
\(H^1(\mathbf P^3,\mathcal O(N-8))=0\).
Full inverse support then ensures that its zero locus on the carrier
is precisely the marked curve. Thus all possible mate degrees are
exactly the positive multiples of \(N\), if the test passes.

The [existing exclusion](elliptic_double_inverse_construction.md#descent-and-the-remaining-degrees)
rules out \(N\le5\). In particular, over an algebraically closed
ground field, if each off-marked generic reduced conductor algebra is
a single field of degree at most two, the fiber admits no mate:
the exact local orders divide two. This does not apply to arbitrary
split double conductors.

## Arithmetic ceiling for the fixed elliptic family

Suppose the normalization, projection and section \(e\) are defined
over \(\mathbf Q(i)\), and compute \(N\) after base change to its
algebraic closure. If a geometric mate exists, then \(N\le32760\).

A general plane section of the integral octic has arithmetic genus 21.
The pullback belongs to the basepoint-free \((2,2)\) linear system
on the smooth source quadric. Bertini gives a smooth section, which
is connected by ampleness (or the intersection pairing on the quadric)
and has genus one by adjunction. The finite restriction is birational
since the plane meets the open where the normalization is an isomorphism;
thus the pullback is the normalization of the plane octic. The general
plane avoids the exceptional finite subset of the marked quartic where
the generic split ordinary-node description fails, and meets it
transversely in four points. These contribute four ordinary nodes,
leaving total delta at most 16 off \(C\).
By the usual plane-curve branch formula (see [Example 4.3](https://doi.org/10.1007/s40687-024-00457-8)), at a plane point with \(r\) branches delta is at least
\(\binom r2\), hence at most 32 ordered distinct-branch slots are
available off \(C\). For each conductor component restrict to an
open on which the inverse reduced branches form a finite étale
cover and the ambient plane cuts transversely. A torsion ratio is
constant on its geometric component of the ordered fiber product
of that cover. Each such component dominates its conductor curve; choose the good open so that these components are finite étale and surjective over it. Every general plane meeting that curve in this open therefore sees every such ratio on its plane branches. Nonconstant ratios are excluded by the assumed eventual descent. Thus the same 32 slots bound the number of
distinct ratios. The set of ratios is stable under inversion and
Galois over \(\mathbf Q(i)\). For orders divisible by four,
inversion exchanges the two Galois cosets of primitive roots;
otherwise the Galois action is already transitive. Distinct orders
\(m>1\) therefore have total cost \(\sum \varphi(m)\le32\).

For reproducibility, start with a map with entry \(L=1\) of cost zero.
For \(2\le m\le2048\) with \(\varphi(m)\le32\), iterate over a snapshot
of the map, adding \(\operatorname{lcm}(L,m)\) at cost
\(\operatorname{cost}(L)+\varphi(m)\) if this is at most 32. Retain
minimum cost for each \(L\). The bound on \(m\) follows from
\(\varphi(m)^2\ge m/2\) prime-power by prime-power. The map has 483
states and maximum \(32760\), attained arithmetically with orders
\(5,7,8,9,13\). This does not say that any fiber attains the ceiling.
On a fixed fiber use its \(N\), not an enumeration of mate degrees.

The arithmetic ceiling is geometric: it bounds the minimum exponent after eventual full descent is established. Full inverse support and full local membership remain separate tests.

## Genus-one quintic: conditional degree-eight compression

In the [genus-one quintic normalization](quintic_conormal_and_factor_geometry.md#6-sectional-genus-one-forces-a-single-a4-normalization),
the primitive section \(Q\) has degree four and divisor \(5c\).
The [existing exact criterion](conductor_descent_algebra.md#5-exact-application-to-the-quintic-a4-lane)
reduces descent to generic full conductor membership. If each
off-marked generic reduced conductor algebra is a single field of
degree at most two over its downstairs field, the general compression
theorem in
[§10](conductor_descent_algebra.md#10-global-compression-and-characteristic-boundaries)
implies that any mate forces \(Q^2\) to descend, giving a degree-eight
mate. This is conditional on the actual splitting type, not on an
average branch degree. Degree four is already excluded.
The quintic conductor splitting is still unclassified.

Source: [frontier branch](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/conductor-power-test.md).
