# Trying to construct equations on a line scroll

Provisional argument for independent verification. Work over an algebraically closed field of characteristic zero. Write \(c(t)=(1,t,t^3,t^4)\), using the usual homogeneous extension to \(C\). Let \(X\subset\mathbf P^3\) be an integral surface swept out by lines, containing \(C\). Suppose a degree \(b>0\) form \(G\) cuts out \(C\) set-theoretically on \(X\).

## Counting the moving points on the ruling

Choose an integral projective curve of lines covering \(X\) and normalize it, obtaining \(B\). The incidence \(S=\mathbf P_B(E)\) uses lines in the rank-two tautological subbundle \(E\subset k^4\otimes\mathcal O_B\). Write \(H=\mathcal O_S(1)\). On any ruling the restriction of \(G\) is nonzero, since no line lies on \(C\). Every zero lies on \(C\), and every point of \(C\) on that ruling is a zero. Thus every ruling meets \(C\). The inverse divisor of \(G\) has no vertical components. After normalizing a finite cover of \(B\), we may assume all its reduced horizontal components are sections. This operation preserves the assertions on restrictions to individual lines.

A line containing three distinct points of \(C\) belongs to its smooth quadric, by restriction of the quadric equation. The same conclusion holds for a tangent at one point and another point. If the general ruling belongs to the quadric, then \(X\) is that quadric and the divisor class \((1,3)\) precludes any mate. Hence the general ruling has one or two distinct points of \(C\).

## Two distinct points are impossible

Let \(x,y:B\longrightarrow\mathbf P^1\) give the sections, with degrees \(r,s\) including degree zero for a constant. At least one is nonconstant. Write \(D_x,D_y\) for the sections in \(S\), so
\[
 bH\sim mD_x+nD_y,\qquad m,n>0,\quad m+n=b.
\]
The Plücker coordinates of the secant are the wedge of the two quartic vectors divided by the diagonal equation. After division they have bidegree \((3,3)\) and no base point, since a collision gives the tangent line of a smooth embedded curve. This identifies the family also at collisions by separatedness. Thus
\[
 H^2=\deg\det(E^*)=3(r+s),\quad
 H\cdot D_x=4r,\quad H\cdot D_y=4s,
 \quad 3b(r+s)=4(mr+ns).
\]
Here the intersection formula is the projective bundle formula and requires no birationality assumption.

Fix a primitive cube root \(\zeta\). Away from \(0,\infty\), the equation \(x=\zeta y\) would put the third distinct point \(c(\zeta^2 y)\) on the same ruling, as all three have the same cube. The inverse divisor is supported on the two sections even on special fibers, so this is impossible. Hence every intersection with that graph occurs at a common endpoint.

At a common zero let \(h=\min(vx,vy)>0\) for the local valuation \(v\), allowing \(v(0)=\infty\). In the affine line coordinate \(T=X_1/X_0\), the line is
\[
 [1:T:(x^2+xy+y^2)T-xy(x+y):
 (x^3+x^2y+xy^2+y^3)T-xy(x^2+xy+y^2)] .
\]
The formula holds at coincidences. Substitution in \(G\) gives \(u(T-x)^m(T-y)^n\), with \(u\) a unit since the point at \(T=\infty\) on the endpoint tangent does not belong to \(C\). Modulo the \(2h\)-th power of the maximal ideal, the polynomial is simply \(G(1,T,0,0)\), a constant multiple of \(T^b\). Its coefficient of \(T^{b-1}\) proves
\[
  v(mx+ny)\ge 2h .
\]
Thus \(vx=vy=h\), and the residue of \(x/y\) is \(-n/m\), which cannot be \(\zeta\). In particular a constant endpoint and a moving point cannot give such a collision. At a common pole reverse the four ambient coordinates and apply the same calculation to \(1/x,1/y\) and \(\zeta^{-1}\).

The pullback of the graph \(x=\zeta y\) has degree \(r+s\). Each contribution is exactly the common zero or pole order \(h\), so for nonconstant \(x,y\) its degree is at most \(2\min(r,s)\). If one map is constant, no graph intersection can occur, contrary to the positive degree. Therefore \(r=s>0\). The intersection formula would then give \(6br=4br\), a contradiction. This argument treats a split and a geometrically exchanged pair of sections alike.

## The remaining single section

Let the sole section be \(D_x\), with \(r=\deg x>0\). The equality \(bH\sim bD_x\) forces \(H^2=4r\). If every line is tangent, then the same divided Plücker coordinates on the diagonal give \(H^2=6r\), impossible. A general line therefore meets the quartic in a single reduced point. If \(B\) is the normalization of the original family, its one reduced point descends to \(k(B)\) by separability in characteristic zero. No base extension is needed for that section. Let \(A=x^*\mathcal O(-4)\subset E\) be its line bundle and \(L=E/A\). The tautological map \(\mathcal O_S(-1)\to L\) cuts \(D_x\), whence \(L^b\simeq\mathcal O_B\). After the finite étale cover trivializing this torsion line bundle, choose a section \(V\) of \(E/A\) and scale to give
\[
 G(V+u c(x))=1
\]
for every local lift of \(V\) and every local affine parameter \(u\). Indeed the leading scalar of the normalized power is a nowhere zero function on the complete base. This is an exact construction target. Conversely a whole family of such lines whose projective images sweep a surface gives an STCI immediately, since properness of the incidence rules out any points missing from the swept image.

For the actual curve of distinct rulings the universal map is birational when \(X\) is nonplanar. If a general point had two lines of the family, the closed locus of intersecting pairs in \(B\times B\) would have dimension two, since two distinct lines intersect in at most one point. Then every pair intersects. Two fixed intersecting lines force every other line to lie in their plane or pass through their intersection. Irreducibility of the family selects one alternative, and a concurrent family has unique ruling off the vertex. Hence the degree of the surface equals \(4r\).

## Comparison and scope

The secant morphism and special trisecant fibers are described at main 1132587e7c8522d30556664d9b88dfd2c5e3aec1 in research/arguments/curve/quartic_dual_flags_and_bitangents.md, §5. The countercheck on the paired-secant cubic is in research/arguments/carriers/ruled_surface_degree_criterion.md, §Paired-secant cubic. Djaljapayan [D4 §4](https://arxiv.org/pdf/2612.26121) gives a normalization and descent method for integral surfaces generically smooth along the curve. This line-family test does not assume generic smoothness. [D5](https://hexagonmath.org/pdf/2612.05475v1) reports a quintic exclusion, which is unnecessary here. Jaffe [Theorem X](https://arxiv.org/abs/alg-geom/9410008) assumes disjoint singular loci along the intersection for its degree bound. That assumption is unavailable in general. No comparison here is an exhaustive priority search. The argument concerns actual line-ruled surfaces, a stricter requirement than birational ruledness.

## A second construction test on the quadric

Use \([1:X:Y:XY]\) on the smooth quadric \(Q\), so \(C=(x,x^3)\). A general ruling of the candidate scroll is not tangent to \(Q\) at \(C(x)\). Otherwise the inverse divisor of the quadric on \(S\) is \(2D_x\) plus fibers, and intersecting with \(H\) shows there are no fibers, since \(H^2=H D_x\). Then the quadric itself would be a mate, which is impossible.

The second point \(R=(z,w)\) on the quadric extends to a section \(D_R\) by completeness. As a divisor on the incidence surface,
\[
 Q|_S=D_x+D_R+\sum_i d_i f_i,
\]
where the fibers map to lines on the quadric. If the fiber is \(Y=\text{constant}\), it necessarily has \(Y=0\) or \(\infty\) because all other such lines contain three distinct points of \(C\). Intersect the divisor identity with \(H\), or push to \(Q\) and test the two rulings using the projection formula. For the actual curve of distinct ruling lines this gives
\[
 \deg z=3r-\sum_{Y\text{ constant}}d_i,\qquad
 \deg w=r-\sum_{X\text{ constant}}d_i.
\]
Indeed \(Q\cap X\) has projections of degrees \(4r,4r\), and \(C(x)\) contributes \(r,3r\).

Let \(D\) denote the collision divisor on \(B\), defined locally by the smaller of the two vanishing orders of \(z-x,w-x^3\) in local coordinates on the factors. It is precisely the restriction of \(D_x\) to \(D_R\), because the incidence embeds fiberwise in projective space and the two sections agree precisely when both coordinates agree. In particular
\[
 \operatorname{div}(G(R))=bD .
\]
All these are statements about an actual homogeneous mate. The last identity alone loses information about the other coefficients on each ruling.

### A fixed trisecant is impossible

Suppose \(w=\kappa\) is constant. Then every ruling meets the fixed line \(L_\kappa=\{Y=\kappa\}\). Conversely, meeting a given \(L_\kappa\) forces \(w=\kappa\) as the first point is generally away from that line.

First take \(\kappa\ne 0,\infty\). On \(L_\kappa\), \(G\) has zeros at all three cube roots \(t_i\) of \(\kappa\). If \(x=t_i\) at a base point, then \(z=t_i\) there too, as otherwise the ruling is \(L_\kappa\), contrary to its single supported zero. Conversely \(z=t_i\) forces \(x=t_i\). Thus \(z\) is nonconstant. Every point of \(L_\kappa\) is swept out by \(R\), so the three roots exhaust the zeros of \(G\) there. Write their orders \(0<n_i<b\). At a point over \(t_i\),
\[
 n_i v(z-t_i)=b\min\{v(x-t_i),v(z-t_i)\},
\]
because the cube map is unramified. Therefore the smaller order is \(v(x-t_i)\). The total collision degree is \(3r\), and \(b\deg z=b\deg D\) on the fixed line gives \(\deg z=3r\). Summing at each \(t_i\) forces \(n_i=b/3\) and \(z^*(t_i)=3x^*(t_i)\). Take one projective coordinate change \(f\) sending the three roots to \(0,\infty,1\). The first two divisor identities give \(f(z)=c f(x)^3\). The third would require every cube root of \(c^{-1}\) to equal one, impossible in characteristic zero.

Now let \(\kappa=0\), with infinity covered by coordinate reversal. The fixed line is the tangent at zero, and \(G|_{L_0}\) is nonzero with its only zero at \(T=0\), because a general ruling meets that line away from the point of contact and the candidate hypothesis holds on the whole line if it is swept out. More explicitly, consider also a constant second point \(R\). If \(R\in C\) it contradicts uniqueness of the general marked point. If \(R\notin C\), any ruling at \(x=0\) is \(L_0\), so \(G|_{L_0}\) has its only zero at zero. In either the nonconstant case or the constant case this proves \(G(1,T,0,0)=cT^b\), \(c\ne0\).

At a common zero of \(x,z\), the collision identity reads \(v z=\min\{v(z-x),3v x\}\), so \(v(z-x)\le v x\). The inequality still holds when \(z\) is nonzero or infinite at \(x=0\). At any zero of \(x\), writing \(e=v x\), the ruling in the coordinate \(T=X_1/X_0\) is
\[
 [1:T:x^3+(T-x)h:x^4+(T-x)xh],
 \qquad h=-x^3/(z-x).
\]
For \(z\) identically infinite use \(h=0\). Consequently \(v h\ge2e\), including this limiting case, and substitution gives \(u(T-x)^b\equiv cT^b\) modulo order \(2e\) for a unit \(u\). The coefficient of \(T^{b-1}\) has exact order \(e\), a contradiction. An identically equal \(z=x\) would put every ruling in the quadric and was excluded at the outset.

The outcome is that the second projection \(w\) is nonconstant and \(1\le\deg w\le r\). The argument uses no disjointness hypothesis on the singular loci.

### A bundle consequence

Let \(M=x^*\mathcal O(1)\) and \(L=E/A\) as above, on the original base of distinct rulings. With \(x=[s:t]\), the two forms
\[
 sX_1-tX_0,\qquad sX_3-tX_2
\]
kill \(A\), and hence define sections \(p,q\) of \(M\otimes L^{-1}\). Evaluating at \(R\) gives \(w=q/p\), since the two evaluations have common factor \(sz-t\) in affine coordinates. That factor is nonzero generically because the ruling is not on the quadric. Nonconstancy forces two independent sections in this degree-\(r\) pencil. The third form \(s^2X_2-t^2X_1\) defines a section of \(M^2\otimes L^{-1}\). At every \([s:t]\) the three displayed forms are independent on \(k^4/A\), as seen directly in the charts \(s\ne0\) and \(t\ne0\).

## A Plücker contact obstruction when both carriers are swept by lines

The preceding two-point and single-point reductions already preclude a pair of line-ruled carriers. This conclusion does not use the fixed-trisecant argument. In fact the following argument detects a residual intersection even before a mate is chosen.

Fix a nonplanar integral surface \(X\) ruled by distinct lines indexed by a smooth complete curve \(B\). Suppose each ruling meets \(C\) just at \(c(x)\), the projection \(x:B\to\mathbf P^1\) has degree \(r\), the general ruling is nontangent to \(C\), and \(\deg X=4r\). Suppose a second algebraic family of lines \(\ell(t)\) through a varying \(c(t)\) has general member nontangent to \(C\) and meeting \(X\) only at \(c(t)\). The family can be defined over a finite cover of the parameter line. Then
\[
  4r\le 2r+3,\qquad r=1 .
\]

Indeed for general \(t\), the Plücker hyperplane of lines meeting \(\ell(t)\) restricts to a nonzero section on \(B\), of degree \(4r\). Nonvanishing follows because any incident ruling would have to contain \(c(t)\), and only finitely many do. Its zero set consists exactly of the \(r\) points over \(t\), all unramified for \(x\). Every order is at most five. To see this, restrict the six Plücker coordinates to \(B\), choose a basis of their span of dimension \(d\le6\), and work in a rational trivialization. The Wronskian with derivatives in the separating variable \(x\) is a nonzero rational function. For example, expand at a regular point in an unramified parameter and choose a basis of distinct increasing orders by elimination. The leading Wronskian determinant is a nonzero Vandermonde in those orders in characteristic zero. Away from finitely many points the first \(d\) jets therefore have full rank for the entire span. A general \(t\) avoids the images of every exceptional point. This argument applies to the chosen moving hyperplane as it applies to every nonzero member at such points. Compare [Bostan–Dumas, Theorem 2](https://arxiv.org/pdf/1301.6598).

At most one of the \(r\) orders is at least three. To prove this assertion rather than an assertion about a single special fiber, pass to a common finite splitting cover of the parameter line and work at the generic point. Label the \(r\) distinct ruling branches and write the test line and one ruling as
\[
 \ell(t)=\langle U(t),V(t)\rangle,\qquad
 L(t)=\langle U(t),W(t)\rangle,\qquad U(t)=(1,t,t^3,t^4).
\]
All derivatives below are with respect to \(t\) on unramified branches. The order on the ruling curve is the order in \(\delta\) of
\[
 \det(U(t),V(t),U(t+\delta),W(t+\delta)).
\]
The linear coefficient is \(\det(U,V,U',W)\). Thus every branch having order at least two generically has, after scaling and adding a multiple of \(U\), the form
\[
 W=V+hU'
\]
as an identity of functions. This uses nontangency of both lines. The quadratic coefficient is then
\[
 \det(U,V,U',V')+\frac{h}{2}\det(U,V,U',U'').
\]
If the second determinant is nonzero, cancellation selects at most one value of \(h\), and hence at most one distinct ruling. Otherwise the test line is in the osculating plane. We can take \(V=U''\) as its second vector up to adding a multiple of \(U'\), in the sense that the coefficient of \(U''\) is nonzero. The first determinant is nonzero because \(\det(U,U',U'',U''')=72t^2\). More explicitly, writing \(V=aU''+dU'+fU\) gives the first determinant \(a^2\det(U,U'',U',U''')\). This rules out cancellation altogether in that case. A nonidentically vanishing coefficient on a branch can have only finitely many accidental zeros, so the same bound holds for general \(t\).

Summing the orders gives \(4r\le5+2(r-1)\). Consequently if \(r\ge2\) the proposed test lines always encounter residual support. More generally, dropping the requirement of no other intersection, a general test line through \(c(t)\) as above which is not incident to every ruling has at least \(2r-3\) zeros of the Plücker section away from \(x^{-1}(t)\), counted with multiplicity.

Now suppose a proper pair with sole support has both integral carriers line-ruled. The first sections of this note apply to each, since the other is its actual homogeneous mate. Each gives test lines as above for the other, so both have degree four. This contradicts the established [quartic exclusion](https://arxiv.org/pdf/2612.26121), also proved at main in research/arguments/carriers/quartic_carrier_proof.md. The same conclusion holds if a line-ruled irreducible factor occurs on each side. Their proper mutual intersection has pure dimension one and lies on the irreducible quartic, hence has exactly that support.

The Plücker estimate itself only requires that the marked reduced point on each ruling vary over a nondegenerate smooth curve in characteristic zero, with generically nonzero Wronskian. For a curve of degree \(e\) with one marked section forced by the mate and general rulings transverse, the same proof gives \(er\le2r+3\). The elimination of the two-point ruling and the identification of the remaining possibilities above use the specified quartic geometry.

## An order-one mate is also impossible

This strengthens the restriction on a *single* line-ruled factor without assuming the other surface is ruled. Let \(X\) be as in the initial construction problem and use the one-section reduction. The quartic exclusion gives \(r\ge2\) and \(b\ge5\). Suppose the mate \(G\) is smooth at the generic point of \(C\). Each ruling over a general \(t\) meets \(G\) precisely to order \(b\) at \(c(t)\). In particular these lines all lie in the smooth tangent plane there.

The incidence determinant of two distinct branches of rulings \(L_1(t),L_2(t+\delta)\) vanishes to order at least \(b\) in \(\delta\). To see this, work at a general fixed \(t\) where the branches are unramified and distinct. Choose affine coordinates projecting to the smooth tangent plane of \(G\) at \(c(t)\) with kernel transverse to that plane. The two projected lines meet at a unique formal point depending on \(\delta\), because their directions at \(\delta=0\) are distinct. The affine parameters of the projected intersection, measured from \(c(t)\) and \(c(t+\delta)\), are both in \((\delta)\). Thus the two lifts of the intersection along the original lines satisfy \(G=0\) modulo \(\delta^b\), by the exact binary restrictions on those lines. A smooth formal graph over the tangent plane has a unique height modulo \(\delta^b\) over the prescribed projected coordinates. Hence the two lifted points agree modulo \(\delta^b\), which forces the asserted determinant vanishing. One can take these points as one generator of each line, together with its direction vector.

For a fixed general ruling the Plücker section on \(B\) is nonzero. Otherwise every pair of rulings meets, and the plane or concurrence argument in the one-section reduction contradicts nonplanarity or \(r\ge2\). Consequently the Wronskian bound above gives \(b\le5\). The uniqueness of a branch with contact at least three, applied to the other rulings over \(t\), gives \(r=2\). In fact one can apply the same calculation to the chosen branch as well. Only the distinct partners are needed.

It remains to exclude \(b=5,r=2\). Write \(\iota\) for the nontrivial covering involution of \(x:B\to\mathbf P^1\), and \(g\) for the genus of \(B\). The divisor \(I\) of incident pairs on \(B\times B\) is defined by the symmetric Plücker pairing. Its line bundle is the exterior product of two copies of a degree-eight line bundle. It contains \(2\Delta\) on the diagonal, by the alternating determinant of the two frames with identical spans there. It contains \(5\Gamma_\iota\) on the graph of the involution by the graph argument. The effective residual divisor \(R\) has bidegree \((1,1)\), and
\[
 R\cdot\Delta=16-2(2-2g)-5(2g+2)=2-6g .
\]
Indeed \(\Gamma_\iota\) meets \(\Delta\) at the simple ramification points, counted by Riemann–Hurwitz. If \(R\) contains \(\Delta\) then \(R=\Delta\) by bidegree, and otherwise \(R\cdot\Delta\ge0\). Either case forces \(g=0\).

Now choose a coordinate \(t\) on \(B\simeq\mathbf P^1\) with \(\iota(t)=-t\). Use the same frame for the two copies of the degree-eight bundle. The determinant in affine coordinates has form
\[
 (t-u)^2(t+u)^5(A+B_0 t+C_0 u+Dtu).
\]
Its coefficient matrix in the two monomial bases has rank at most six since it is the pairing of two vectors of six Plücker coordinates. If \(A\ne0\), the submatrix with exponents from zero to seven is anti-triangular with nonzero anti-diagonal, by the list of coefficients
\[
 (1-z)^2(1+z)^5=1+3z+z^2-5z^3-5z^4+z^5+3z^6+z^7 .
\]
This would give rank at least eight. Reversing both homogeneous coordinates excludes \(D\ne0\) in the same way. Symmetry forces \(B_0=C_0\). This would give order at least six along the involution graph, contradicting the same ordinary Wronskian bound. No quintic exclusion is used.

Finally, the order of the ruled surface itself is \(r\). Over the general point of \(C\), the incidence is finite and birational over the surface, and the inverse ideal of \(C\) at its one dominating section has valuation one by nontangency. The residue degree of that section is \(r\). The multiplicity formula follows by cutting the one-dimensional local hypersurface ring with a general normal parameter and passing to its finite normalization. Equivalently, the general point has \(r\) transverse-to-the-ruling local surface sheets, parametrized immersively by the curve direction and the line direction, each of order one. See the branch valuation formula in research/arguments/carriers/numerical_surface_pullback.md. Thus every possible pair with a ruled factor must be generically singular on both sides. An order-one factor on the other side would itself be a mate to the ruled factor and is equally excluded.
