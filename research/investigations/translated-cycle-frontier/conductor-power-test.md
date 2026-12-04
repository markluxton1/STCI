# A single-power test on a fixed normalization

Work in characteristic zero. These are candidate results for independent
review. In the elliptic octic, full inverse support is a hypothesis,
not a conclusion of the power test.

## The local test

Let \(A\subset B\) be a codimension-one local ring and its finite
semilocal normalization, \(I\) their common conductor, and \(u\in
B^\times\). Compare the residues of \(u\) on all geometric branches
over the residue field of \(A\). If a ratio is not a root of unity, no
positive power of \(u\) lies in \(A\). Otherwise, let \(N\) be the lcm
of all ratio orders, including the convention \(N=1\) for no pairs.
Then \(N\) divides every descending exponent. If any power descends,
\(u^N\in A\).

In fact the residues of \(u^N\) are equal and the common residue is
downstairs by separability and Galois invariance. Lift it to a unit
\(a\) of \(A\). Modulo \(I\), \(v=u^N/a\) is a principal unit of the
Artin ring \(B/I\). If \(u^b\in A\) then \(v^b\in A/I\), and
\[
 v=\exp\!\left(b^{-1}\log(v^b)\right)
\]
is calculated in \(A/I\) by the finite series on nilpotents. So
\(u^N\in A\). This is equivalent to Hensel uniqueness after completion
and faithful-flat descent. In particular agreement on residues alone
does not guarantee descent: a discrepancy in principal units cannot
be repaired by taking more powers.

For one branch with extension of residue fields \(L/K\), over an
algebraically closed base the minimal residue exponent, if finite,
is \([K(\bar u):K]\), which divides \([L:K]\). Indeed the conjugates
of \(\bar u\) differ by roots of unity in \(K\), and \(K(\bar u)/K\)
is then cyclic. For a split double conductor over \(\mathbf Q\) on a
geometrically integral rationally defined component and with a
rationally defined section, the ratio is in its function field. Its
only possible root-of-unity values there are \(1,-1\).
Neither argument is independent of the choice of actual carrier.

## Elliptic octic

Fix a smooth basepoint-free birational fiber of the
[elliptic construction](../../arguments/carriers/elliptic_double_inverse_construction.md)
with full inverse support, and put \(e=Q_0\), with divisor \(E\)
upstairs. At the generic point of \(C\), the [conductor coefficient
one](../../arguments/carriers/elliptic_double_inverse_construction.md#the-generic-double-branch-has-conductor-coefficient-one)
already puts \(e\) in the conductor. At every other conductor divisor
it is a unit in a downstairs frame. Apply the local test, using the
lcm across all generic off-marked conductor components. Non-torsion
excludes every mate. Otherwise test \(e^N\) once in the actual local
conductor rings. If it passes, \(S_2\) extends descent and
\(H^1(\mathbf P^3,\mathcal O(N-8))=0\) lifts the section to an ambient
mate; if it fails no positive power descends. Thus \(N\) is the
minimal degree whenever a mate exists. The
[low-degree exclusion](../../arguments/carriers/elliptic_double_inverse_construction.md#descent-and-the-remaining-degrees)
rules out \(N\le5\); in particular if every off-marked conductor
generically has a single branch with residue degree at most two, the
fiber has no mate.

For parameters over \(\mathbf Q(i)\), there is also an arithmetic
ceiling \(N\le32760\) when a mate exists. A general plane octic has
arithmetic genus 21; its normalization is the smooth \((2,2)\)
hyperplane section on the source quadric of genus one. Four ordinary
nodes occur on \(C\), leaving delta at most 16 off \(C\).
At a plane point with \(r\) branches delta is at least
\(\binom r2\), hence at most 32 ordered distinct-branch slots are
available off \(C\). For each conductor component restrict to an
open on which the inverse reduced branches form a finite étale
cover and the ambient plane cuts transversely. A torsion ratio is
constant on its geometric component of the ordered fiber product
of that cover; a general plane meeting the good open sees it on
its plane branches. Thus the same 32 slots bound the number of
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

## Quintic application and limits

In the [genus-one quintic normalization](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#6-sectional-genus-one-forces-a-single-a4-normalization),
the primitive upstairs section \(Q\) has degree four and divisor
\(5c\). Under full inverse support, the carrier is generically
regular along \(C\), so conductor checks are on off-marked divisors.
If all are generically single branches with residue degree at most
two, any descending power of \(Q\) forces \(Q^2\) to descend. Thus
any mate in this setting implies a degree-eight mate, not an
unbounded search; the degree-four case was already excluded.
This does not classify the conductors in the quintic family, exclude
normal non-ADE quintics, or settle full inverse support for the octic.
