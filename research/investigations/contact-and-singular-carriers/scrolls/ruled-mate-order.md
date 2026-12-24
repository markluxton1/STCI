# Generic order of a mate on a surface swept by lines

Provisional argument supplementing [the ruling reduction](ruled.md).
It uses the single-point conclusion of that note, the Plücker contact
calculation there, and R-0077 on STCI main
`1132587e7c8522d30556664d9b88dfd2c5e3aec1`. Independent verification required.

## Proposed conclusion

Let \(F\) define an integral surface swept by lines, and let \(G\) of
degree \(b\) meet that surface set-theoretically in the fixed monomial
quartic \(C\), over an algebraically closed characteristic-zero field.
By the ruling reduction, take \(B\) to be the normalization of the
curve of distinct ruling lines. Each ruling meets \(C\) in a single
point and the general one is nontangent. The resulting map \(x:B\to C\)
has degree \(r\), and \(\deg F=4r\). The quartic carrier exclusion gives
\(r\ge2\) and \(b\ge5\). Write \(q=\operatorname{ord}_C G\).

**Claim.** One has \(q\ge r\). In particular no generically smooth
mate is possible. No degree-five exclusion is invoked. If the mate
factors, the same inequality applies to each irreducible factor.

## Branch contacts and their clusters

Work over a common finite extension of \(k(C)\) splitting the ruling
branches. At a general \(c(t)\) the incidence scroll immerses along
each of the \(r\) marked points above it. Indeed the derivative along
the mark gives the tangent of \(C\) and the fiber gives a nontangent
line. Hence the completed local surface germs from this scroll are
smooth branches \(S_i\) with distinct ruling lines \(\ell_i(t)\).
Here and below a branch can equivalently be treated formally over the
function field using an étale neighborhood of the generic point.

No extra branch is hidden here. The projective incidence morphism is
birational by the ruling argument and quasi-finite over a neighborhood
of the generic point of \(C\), hence gives the normalization there.
Its preimages are precisely the \(r\) sections in the splitting cover.
In particular \(F\) has order \(r\) along \(C\). Each ruling has
\(G|_{\ell_i}\) supported on its sole marked point with multiplicity
\(b\), and \(G\) on each \(S_i\) has divisor \(bC\). These statements
also follow directly from the original section divisor on the scroll.

Choose a common transverse coordinate \(v\) giving a uniformizer of
each \(S_i\) along \(C\), with \(u\) complementary. Take this choice
general also for \(G\). Over an algebraic closure of \(k(C)\) write the
branches \(u=\phi_i(v)\), and denote the Puiseux roots of the Weierstrass
polynomial of \(G\) by \(\psi_1,\ldots,\psi_q\), counted with multiplicity.
They all have order at least one. Thus
\[
 \sum_{\nu=1}^q\operatorname{ord}_v(\phi_i-\psi_\nu)=b.
 \tag{1}
\]
The usual order bound is \(b\ge3q\), by restriction to the containing
quadric, which cannot divide \(G\).

For \(i\ne j\), the number \(c_{ij}=\operatorname{ord}_v(\phi_i-\phi_j)\)
is the vanishing order of the Plücker incidence between
\(\ell_i(t)\) and \(\ell_j(t+\delta)\) at \(\delta=0\).
Indeed restrict an equation of \(S_j\) to \(S_i\). Its order along
\(C\) is \(c_{ij}\) with leading coefficient nonvanishing at a
general point. Restricting further to the transverse ruling
\(\ell_i(t)\) preserves that order. Equivalently pull the two
equations of \(\ell_i(t)\) to the chart of the other incidence
scroll. One of them has a nonzero derivative in the ruling
coordinate, because the two lines are distinct. Eliminating that
coordinate leaves the \(2\times2\) determinant of their restrictions,
a unit times the Plücker incidence. This also shows that two immersed
charts cannot give the same branch by accident at the general point.

The Plücker calculation in the ruling reduction gives
\[
 c_{ij}\le5,\qquad
 \#\{j\ne i:c_{ij}\ge3\}\le1.                             \tag{2}
\]
For the first inequality the moving section must not vanish identically.
If a general ruling met every ruling, the irreducible family would be
planar or concurrent, as in the proof of birationality. The planar case
cannot contain \(C\). In the concurrent case projection of \(C\) from
the vertex gives a single point on a general ray or an extra marked
vertex. The former would imply \(r=1\) because exactly one ruling
passes through each point distinct from the vertex. The latter
contradicts the single-point condition.

Suppose \(q<r\). Group the \(\phi_i\) by contact strictly greater
than two. They form clusters of at most two by (2). The absolute
Galois group of \(k(C)\) acts transitively on the \(r\) branches,
preserving orders, since \(B\) is integral and \(x\) separable.
By (1) each cluster has at least one root \(\psi_\nu\) at contact
strictly greater than two. Such a root belongs to just one cluster.
It follows that every cluster has two branches, and exactly one
Puiseux root (counting multiplicities) meets each cluster to order
strictly greater than two. For a cluster \(\{i,j\}\),
\[
 5\ge c_{ij}\ge b-2(q-1)\ge q+2.                          \tag{3}
\]
Indeed every other Puiseux root has contact at most two with either
branch. Thus \(q\le3\). If \(q=1\), then \(r=2,b=5\) and the two
branches have contact five. If \(q=2\), then \(r=4,b=6\) or \(7\).
If \(q=3\), then \(r=4\) or \(6\) and \(b=9\).

## The center of two highly osculating rulings

Here we work at generic parameters, over a finite extension as
necessary. A prime means derivative in the parameter \(t\). Use
\(U=(1,t,t^3,t^4)\), \(Q=U\wedge U'\), and the symmetric pairing
\(\langle\ ,\ \rangle\) on \(\bigwedge^2 k^4\) given by the determinant.
Two nontangent rulings of contact at least four have one common
tangent plane \(\Pi\), spanned by their lines and \(U'\). Express
their Plücker vectors as
\[
 l_\pm=P\pm hQ,\qquad P=U\wedge V,\qquad h\ne0.
\]
This is achieved by taking the mid-point of the two lines in the
affine pencil of lines through \(U\) in \(\Pi\), with the tangent
line as point at infinity. All normalizations here are local choices
over the function field. If the unordered pair is rational, one
can choose \(V\) rational and \(h^2\) rational.

The mixed incidences \(\langle l_\pm(t),l_\mp(t+\delta)\rangle\)
vanish to order at least four. On adding them, the quadratic
coefficient gives \(\langle P',P'\rangle=0\), since
\(\langle Q',Q'\rangle=0\). Thus \(V'\) belongs to
\(\Pi=\langle U,U',V\rangle\). Adding a suitable multiple of \(U\)
to \(V\), which preserves \(P\), kills the \(U'\)-coefficient of
\(V'\), giving
\[
 V'=\alpha U+\beta V.
\]
The plane \(\Pi\) varies, since it contains the nonplanar curve \(U\).
Its intersection with the plane defined by the differentiated
covector \(\Pi'\) is the line \(\langle U,V\rangle\). In particular
the center line is determined by \(\Pi\), independently of the pair.
A choice of rational \(\Pi\) gives a rational normalized lift \(V\)
by the same procedure. Put
\[
 A=\langle P',Q'\rangle=\det(U',V,U,U''),\qquad
 \Omega=\det(U,U',U'',U''')=72t^2.
\]
One has \(A\ne0\). Otherwise \(V\) is in the osculating plane of
\(U\) with nonzero \(U''\) coefficient, and \(V'\) has a nonzero
\(U'''\) coefficient.

The cubic coefficient of the difference of mixed incidences gives
\[
 3h'/h=4\beta-A'/A.                                      \tag{4}
\]
Indeed \(\langle Q,P''\rangle=\langle P,Q''\rangle=-A\) and
\(\langle Q',P''\rangle=2\beta A\), so the coefficient times a
nonzero scalar is \(h(A'-4\beta A)+3h'A\).

For contact at least five the fourth coefficient of the sum gives
\[
  h^2=\alpha A/\Omega.                                  \tag{5}
\]
In detail, the self-pairings of \(P\) and of \(Q\) at \(t,t+\delta\)
start at order at least four, and their fourth derivatives in the
second argument are respectively
\(\langle P'',P''\rangle=2\alpha A\) and
\(\langle Q'',Q''\rangle=2\Omega\).
These equalities follow by differentiating
\(\langle P,P\rangle=\langle P',P'\rangle=0\) and similarly for \(Q\).
Thus in a given tangent plane there can be at most one unordered
pair of contact at least five.

If \(q=2,b=7\) or \(q=3,b=9\), (3) forces contact five in each pair.
At least one branch of each pair has contact exactly five with
its assigned root, since the two branches have mutual contact five.
By (1) every other root has contact two with that branch. Thus all
branches have the same tangent plane. The uniqueness following (5)
contradicts \(r\ge4\).

## The double cover at \(q=1,b=5\)

The remaining two branches are exchanged over \(k(t)\); here the
tangent plane and center are rational. We show that \(h^2\in k(t)\)
has even valuation everywhere, contradicting the irreducible
degree-two ruling cover.

At any place, choose a local coordinate \(s\) and repeat the same
calculation in it, choosing \(U=(1,t,t^3,t^4)\) at finite places
and the reversed affine chart at infinity. These changes only scale
\(h\) by a nonzero rational function. Choose \(V\) primitive and
regular locally by rescaling. The rescaling preserves the form of
its differential equation. By (4), \(\beta\) has at most a simple
pole, since logarithmic derivatives do. If its residue is integral,
taking residues after doubling (4) gives
\(3\operatorname{ord}(h^2)=8\operatorname{res}(\beta)-2\operatorname{ord} A\),
hence even valuation.

Otherwise write \(c\notin\mathbf Z\) for the residue. Since \(V'\)
is regular and \(\beta\) has a pole, the special values of \(U,V\)
must be proportional. Normalize \(V_0=U_0=1\); this only changes
\(\beta\) by a regular logarithmic derivative, and now
\(\alpha=-\beta\). By a constant affine linear change of the remaining
coordinates, \(U\) has three nonconstant entries with leading terms
\(s^j\), for \(j=1,2,3\) at ordinary points or \(j=1,3,4\) at the
two endpoints. In the same frame,
\[
 (V-U)'=\beta(V-U)-U',\qquad
 (V-U)_j=-\frac{j}{j-c}s^j+O(s^{j+1}).
\]
The leading terms give
\(\operatorname{ord} A=\sum j-3\) and
\(\operatorname{ord}\Omega=\sum j-6\).
For the first determinant, the columns of leading coefficients
are \(j,-j/(j-c),j(j-1)\). They are independent because a relation
after division by \(j\) and multiplication by \(j-c\) would give
a quadratic vanishing at three distinct integers. The second is the
ordinary Wronskian for those exponents. Equation (5) gives
\(\operatorname{ord}(h^2)=-1+3=2\).
Thus \(h^2\) is a square in \(k(t)\), as \(\operatorname{Pic}(\mathbf
P^1)\) has no torsion and the ground field is algebraically closed.
The two rulings are rational separately, a contradiction.

## The equality boundary \(q=2,b=6,r=4\)

The two equations here have degrees and exact orders
\((6,2),(16,4)\). The [unique-direction theorem R-0077](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/connected_normal_directions.md)
puts every common normal direction on one constant section of the
balanced exceptional surface. Each ruling branch shares a direction
with a Puiseux root, as proved above. Thus all the tangent planes
coincide and the common plane, as a covector, is
\[
 \Pi=(-2A_0 t^3,\ B_0 t^3/2+3A_0t^2,\ -3B_0t/2-A_0,\ B_0)
\]
for constants \([A_0:B_0]\). This follows by differentiating
\(B_0(X_3-t^4-\tfrac32t(X_2-t^3))-A_0(X_2-t^3)\) in the balanced
[conormal chart](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/intrinsic_fourth_extension.md#2-charts-and-coverage-of-embedded-triples)
on \(X_0=1\) and homogenizing the tangent plane at \(t=X_1\).

Take a single rational normalized center lift \(V\) for all pairs.
For \(A_0B_0=0\) the planes pass through a fixed point, either
\((1,0,0,0)\) or \((0,0,0,1)\), which can serve as constant \(V\).
For \(A_0B_0\ne0\), the diagonal parameter scaling reduces to
\(A_0=B_0=1\). In this case a direct substitution gives
\[
 V=(t+2,4t,8t^2,4t^2(t+2)),\qquad
 V'=-\frac8{t(2-t)}U+\left(\frac2t+\frac1{2-t}\right)V .
\]
The coefficient \(\beta\) is the logarithmic derivative of
\(t^2/(2-t)\), and in the constant case it is zero.
In both cases (4) now implies \(h^3\in k(t)\).
But the ruling line \(P+hQ\) generates a degree-four extension
of \(k(t)\) because \(B\) is the normalization of the curve of
distinct lines. This is impossible and completes the claim.

The proof gives a restriction on the genuine entirely thick case.
It does not exclude a line-ruled carrier with a mate of order at
least the covering degree. The Plücker comparison in the original
note separately excludes two line-ruled carriers.
