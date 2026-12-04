# Invariant translated-cycle degree types

Candidate proof for mathematical review, extracted from the [frontier branch](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/low-degree-cycles.md#invariant-degree-types). Work over an algebraically closed field of characteristic zero, with coordinates \([z:x:y:w]\) and translates \(C_{U,V}=[s^4:s^3t:Ust^3:Vt^4]\), \(UV\ne0\). Invariance refers to the entire homogeneous ideal under the intrinsic torus of weights \((0,1,3,4)\), not its support alone.

## Invariant degree types

An intrinsic-torus-invariant proper homogeneous CI ideal with entire translated
cycle exists in bidegree \((a,b)\) exactly when \(a,b\in\langle3,4\rangle\)
and at least one is divisible by four.

Indeed, choose two eigenform generators of weights for \((0,1,3,4)\).
Their restrictions to the disjoint line \(z=w=0\) are coprime monomials,
hence pure powers \(x^a,y^b\) after orienting the degrees. A generator
cannot have a plane factor: the other generator would intersect it in
a plane curve, whereas no translate is planar. A term of the first
generator not involving \(x\) therefore gives \(a\in\langle3,4\rangle\);
reverse for \(b\). The disjoint line \(x=y=0\) forces one of the weights
\(a,3b\) to be divisible by four. Conversely write \(a=4d,\ b=3i+4j\)
and use
\[
 F=x^a-z^{3d}w^d,\qquad G=y^b-x^iz^jw^{b-i-j}.
\]
On \(zw\ne0\) these force \(xy\ne0\) and give
\(V^d=1,\ U^b=V^{b-i-j}\). There are \(db=ab/4\) distinct
translates; on \(zw=0\) the only points are the two endpoints.
This proves properness and the full reduced cycle.
[R-0038: equivariant generator lifting](../../results/torus_eigenvector_generator_lifting.md).


For the construction, on the dense torus the two equations in the quotient coordinates have nonzero derivatives in V and U respectively, so every component is generically reduced in characteristic zero. A proper homogeneous complete intersection is unmixed, hence this scheme is reduced. On the complement, the first equation forces x=0 if zw=0 and the second forces y=0: if i=0 the right-hand side still vanishes because b-j=3j>0 and j>0. This accounts for both endpoints and no boundary curve. The degrees are positive. The restriction of the eigenforms to the line x=y=0 need not be coprime there (the endpoints lie on it); the necessity argument uses only that they cannot both vanish identically along that line.

This classifies degree types, not individual invariant ideals, multiplicity profiles, or degree types of moving equation pairs. In particular the construction does not supply a singleton in characteristic zero unless the degree count is one.
