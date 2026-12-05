# Invariant translated-cycle degree types

Accepted degree-type classification (R-0117), extracted from the [frontier branch](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/low-degree-cycles.md#invariant-degree-types). Work over an algebraically closed field of characteristic zero, with coordinates \([z:x:y:w]\) and translates \(C_{U,V}=[s^4:s^3t:Ust^3:Vt^4]\), \(UV\ne0\). Invariance refers to the entire homogeneous ideal under the intrinsic torus of weights \((0,1,3,4)\), not its support alone.

## Invariant degree types

An intrinsic-torus-invariant proper homogeneous CI ideal with entire translated
cycle exists in bidegree \((a,b)\) exactly when \(a,b\in\langle3,4\rangle\)
and at least one is divisible by four.

Indeed, choose two eigenform generators of weights for \((0,1,3,4)\).
Their restrictions to the line \(z=w=0\), which is disjoint from the entire translated support, are nonzero monomials with no common projective zero. They must therefore be pure powers \(x^a,y^b\) after orienting the degrees. A generator
cannot have a plane factor: the other generator would intersect it in
a plane curve, whereas no translate is planar. A term of the first
generator not involving \(x\) therefore gives \(a\in\langle3,4\rangle\).
For the second generator, reverse the coordinates, so that its weight becomes \(4b-3b=b\), and apply the same argument. The line \(x=y=0\) contains the two common endpoints, but cannot be a component of the support. At least one restriction to that line is nonzero; since the remaining variable weights are zero and four, at least one of \(a,3b\) is divisible by four. Conversely write \(a=4d,\ b=3i+4j\)
and use
\[
 F=x^a-z^{3d}w^d,\qquad G=y^b-x^iz^jw^{b-i-j}.
\]
Here \(d>0\), \(i,j\ge0\), and \(b>0\). The two binomials are eigenforms of weights \(a\) and \(3b\), respectively. On \(zw\ne0\) they force \(xy\ne0\).
On the chart \(z=1\), the dense-torus coordinates \(x=t,\ y=Ut^3,\ w=Vt^4\) identify the quotient with \((U,V)\in\mathbf G_m^2\).
The equations there are, up to units, \(1-V^d\) and \(U^b-V^{b-i-j}\).
The first has \(d\) simple roots, and at each root the second has \(b\) simple roots in characteristic zero, giving \(db=ab/4\) distinct translated quartics. On \(zw=0\), the first equation forces \(x=0\); the second forces \(y=0\) since \(b-i-j=2i+3j>0\) and at least one of \(i,j\) is positive. Hence there is no boundary curve. The resulting intersection has pure expected dimension and is generically reduced on each component. The complete intersection is unmixed, so it is reduced.

The generator-lifting input is [R-0038](../../results/torus_eigenvector_generator_lifting.md).

This classifies degree types, not individual invariant ideals, multiplicity profiles, or degree types of moving equation pairs. The smallest admissible degree type is \((3,4)\), giving three distinct translates in the reduced construction; this existence theorem does not classify nonreduced invariant cycles.
