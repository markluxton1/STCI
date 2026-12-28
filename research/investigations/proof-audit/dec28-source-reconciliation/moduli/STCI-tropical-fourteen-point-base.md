# Making the fourteen-point base tropical

Let \(T=\mathbf G_m^2\) over an algebraically closed field of characteristic zero, with trivial valuation. Put
\[
\chi_j=\eta q^j,\quad -2\le j\le2,\qquad
\mathcal C=\{q\}\cup\{\chi_j\},\qquad
F=T\setminus\bigcup_{\chi\in\mathcal C}\{\chi=1\}.
\]
For three ordered labels modulo simultaneous translation the open is
\[
 X=\{(a,b,c)\in F^3:b=ac\},\qquad \pi(a,b,c)=a.
\]
The sign fan of the six directions gives \(S=S_{12}\). Write \(B=\operatorname{Bl}_{e,\epsilon} S\) for \(e=(1,1),\epsilon=(-1,1)\). Let \(i\) and \(\omega\) be primitive fourth and third roots. Define
\[
\begin{aligned}
V&=\{e,\epsilon,(-1,-1),(\pm i,-1)\}\cup
\{(\omega^j,\omega^k):j,k\in\{1,2\}\},\\
P&=\{(1,-1),(1,\omega^{\pm1}),(\omega^{\pm1},1),(\pm i,1)\},\\
B_{14}&=\operatorname{Bl}_{V\cup P}S.
\end{aligned}
\]
This is fourteen blowups from \(B\), sixteen from \(S\). The point count in *STCI-two-mark-strata-and-flatness.md*, §4, concerns the log canonical total model. The minimum below counts **additional irreducible curves** in the base open, over the algebraic closure. Unless stated otherwise, we remove their inverse images under \(\pi\) and construct a new schön source.

| Requirement | Minimum | Base |
|---|---:|---|
| Keep the original open and realize \(B_{14}\) | Impossible | Seven exceptional lines cannot be embedded |
| Allow any curve, one projection | 1 | Exactly \(B_{14}\) |
| Original six directions, base alone | 3 levels | Exactly \(B_{14}\) |
| Original six directions, one projection with pullback deletions | 3 levels | Two more blowups suffice and are necessary |
| Same inversion-stable levels on all three ratios, one chosen projection | 5 levels per ratio | A larger base, §5 |

All claims on flat maps use ordinary flatness of the schemes. Relative log smoothness and reducedness over toric infinity are separate matters. The general results used below give the compactification criteria. The seven-point interpolation and the level counts are calculations for this arrangement.

## 1. Why every new boundary must meet the seven points

The seven points of \(V\setminus\{e,\epsilon\}\) are ordinary crossings. Subdivide the corresponding two-dimensional cones along the sums of their rays. This performs all seven blowups. When a pair of characters has several ordinary double intersections, this operation treats them together.

Each \(p\in P\) lies on just one old boundary branch \(H\). If the closure of no new deleted curve contains \(p\), every unit near \(p\) is \(u h^m\), where \(u\) is invertible and \(h\) cuts out \(H\). On the blowup the order along the exceptional line is \(m\). Thus every unit of order zero restricts generically to the constant \(u(p)\) on that line.

In any toric realization, a dense open of this line must lie in one orbit. Characters of that orbit are restrictions of torus characters of order zero there. They would all be constant, contradicting the embedding. This also explains why removing isolated points alone cannot work.

## 2. One additional curve, exactly the prescribed base

Use a general polynomial \(g\) of bidegree at most \((3,2)\) and set
\[
\begin{aligned}
 f(q,\eta)={}&(q^2+1)(q^2+q+1)+(\eta+1)(\eta^2+\eta+1)-6\\
 &+(q-1)(\eta-1)g(q,\eta).
\end{aligned}
\]
The two prescribed polynomials both take value 6 at 1. Consequently
\[
 f(1,\eta)=(\eta+1)(\eta^2+\eta+1),\qquad
 f(q,1)=(q^2+1)(q^2+q+1).
\]
The restrictions have exactly the seven required simple roots. This exactness matters. A toric subdivision at the coordinate pair \((q-1,f)\) acts at every intersection of that pair, and similarly for \((\eta-1,f)\).

Let \(D=V(f)\) in \(T\). Use
\[
 F'=F\setminus D,\qquad X'=X\times_F F'.
\]
One new unit \(f(a)\) suffices upstairs and downstairs, so the intrinsic torus ranks become 23 and 9. The kernel still has rank 14.

### The generality conditions

A layer means a connected component of an intersection of any subset of the original eighteen equality divisors on the four-torus. There are finitely many, all torus cosets. Their projections to \(T_a\) are points, curves or the whole torus. Choose \(D\) to avoid every projected point outside \(P\), and to be transverse to each projected curve, including at the prescribed points. In particular it misses \(V\).

These conditions hold for a general \(g\). Off the lines \(q=1,\eta=1\), the free summands separate points and tangent vectors because the \((3,2)\) system does. On the lines the restrictions are fixed, with simple roots. At each prescribed point the transverse derivative can be varied freely since the other factor is nonzero there. Thus each forbidden tangent imposes a proper condition. This is the smoothness argument of [Bertini, Stacks 33.47](https://stacks.math.columbia.edu/tag/0FD6), applied also to the finite list of curves.

On \(\mathbf P^1\times\mathbf P^1\) choose the curve to miss the corners and cut the four boundary lines in simple points. Avoid on each edge the finitely many nonzero levels of the surviving coordinate forced by old layers. The free edge polynomials permit all these open conditions, since the prescribed values at coordinate 1 are nonzero on the edges. The smooth curve of bidegree \((4,3)\) is irreducible. Disjoint effective summands would have zero intersection, forcing them all to be fibers of the same ruling. Its Newton rectangle has normal fan refined by that of \(S\), so no new toric ray at infinity is required.

### The base

Adjoin \(f\) as a graph coordinate, using its toric line bundle over \(S\) to handle poles. The new curve meets the old arrangement in ordinary crossings and avoids its vertices. Take the one-mark model with its original two multiple points blown up. Star subdivisions at the seven old double vertices and at the two coordinate pairs \((q-1,f),(\eta-1,f)\) give precisely \(B_{14}\). Locally the blowups are ordinary coordinate blowups on the graph. The graph meets each orbit transversely by the simple-root and distinct-tangent conditions. As usual one restricts the ambient toric space to the orbits met by the graph.

## 3. Why the source can be made schön and flat

There are two issues. The new equation need not be binomial, and a new exceptional divisor upstairs could in principle map to another point.

### Smooth initial degenerations

Use the intrinsic graph coordinates for the original differences and for \(f(a)\). For a valuation \(v\) of the four original coordinates subtract the minimum monomial weight from the weight of each graph coordinate. A positive excess means its lowest-weight polynomial vanishes on the leading torus point. Call these equations active. The old active equations are linear in formal logarithmic coordinates. For the new equation there are two cases.

* If \(v_a=0\), the active new equation is \(f(a)=0\). On every old layer through the point it is either transverse or vanishes identically. The latter happens exactly when the layer projects to a point in \(P\).
* If \(v_a\ne0\), a nonmonomial initial form of \(f\) can occur only on an axial ray, where it is a monomial times a polynomial in the surviving coordinate. The simple-root and avoidance conditions make it independent of the old active forms, even after restricting to any old layer. Higher terms in the degeneration parameter can be absorbed by using the normalized new equation itself as one local parameter.

Here is why the first case works for arbitrary weights. Every subset of active equations has smooth intersection with the expected tangent space of that intersection, by the preceding transversality test. Choose a maximum-weight basis of their differentials and use the corresponding equations as part of a regular parameter system. For a nonbasis equation of weight \(w\), the basis forms of weight at least \(w\) already span its differential. Their common smooth germ is contained in its zero set, since adding the equation leaves the clean intersection of the same dimension. Thus the equation belongs to the ideal of those basis parameters. After rescaling each parameter by its weight and dividing by the weight of the equation, only linear terms of equal weight remain in the special fiber, with coefficients along the smooth stratum. Locally the rescaled equations solve for the basis parameters and the remaining graph coordinates. This gives the saturated degeneration, with a smooth special fiber after imposing nonvanishing. The disconnected components cause no problem. The ranks of all subsets are constant for fixed active indices, by the projection test above.

This proves schönness by the [Helm–Katz initial degeneration criterion, Proposition 9.8](https://arxiv.org/pdf/1508.01179). [Luxton–Qu, Theorem 1.5](https://arxiv.org/html/0902.2009v2) then allows any fan supported on the tropicalization.

### A fan with no unwanted vertical divisors

Use the original sign cones for \(a,b,c\) and the positive excess cones of constant maximum-weight bases on the active equations. Keep the realizable active sets with loopless initial matroid. The Newton minimum of \(f\) is linear on each sign cone. The positive cones glue as in the old calculation. When some excesses drop to zero the surviving positive set is a flat, and maximum-weight bases first select a basis of it. When a sign cone specializes, the old active tangent matroid stays unchanged. In particular a new equation active on an edge is independent there and remains independent on passage to the full polynomial, since the old layer projects in positive dimension. Thus the cones have the product form in sign and excess coordinates. Equivalently one can read their support from the local rescaling calculation above.

A pure sign ray maps to zero or to a ray of the original surface fan. Indeed the possible base valuations are obtained by intersecting a cone with the difference of two cones of the centrally symmetric surface fan. In dimension two its boundary rays are already in that fan. Generic leading coefficients vary freely, so there is no point image. A positive ray is uniform on a connected active matroid. This follows from the [matroid polytope dimension formula, Proposition 2.4](https://arxiv.org/pdf/math/0411260) since two distinct positive weights split the initial matroid into separate components. Here connected means that the forms do not split as a nontrivial direct sum.

For an old ray the only possible point images on \(S\) are in \(V\cup P\), as computed in §4 of *STCI-two-mark-strata-and-flatness.md*. Here is the short check. If there are no active first-block equations, the other two blocks are independent, so a connected ray leaves one block free. Two first-block equations force a vertex. With just one active character \(\chi\) on \(a\), connectedness and a point image require both \(b,c\) to be vertices. Indeed each of their spans must contain the direction of \(\chi\), and a rank-one span still permits variation along the kernel. At a shared value of 1 the second direction of a double vertex would be disconnected. If both vertices are multiple their ratio is \(e\) or \(\epsilon\). For a shared value different from 1 the list \(V\) has repetitions only for \(q\) and \(\eta\), giving exactly \(P\) outside \(V\).

For a ray containing \(f\) and any other equations, connectedness requires its differential to lie in the span of the old active forms. The old layer must therefore already force \(a\) to a point. The choice of \(D\) forces that point into \(P\). A ray with \(f\) alone maps onto \(D\).

Over each point in \(V\cup P\), the normal space of an intersection forcing \(a\) to that point projects onto the full tangent plane of the base. The projectivized normal directions therefore dominate the exceptional line. The sign and positive fans map to the base fan before its ordinary double-point subdivisions. To extend the map through the chosen double-point blowups, intersect the source cones with the inverse images of those subdivisions. This preserves schönness. Each new ray cut out by the equality of two base weights lies in a two-dimensional old cone across which their difference changes sign. On the exceptional torus of this cut the ratio of the two leading coordinates varies by a nontrivial character. Hence every new divisor dominates the new base line as well.

There are now no boundary divisors mapping to points. The open projection is smooth, and a three-dimensional fiber component would be a divisor on the fourfold. The morphism is proper and equidimensional of relative dimension two. The schön source is Cohen–Macaulay by its smooth toric local models, and the base is smooth. [Miracle flatness](https://stacks.math.columbia.edu/tag/00R4) proves flatness.

This proves the one-curve assertion. It allows a new source compactification. It does not assert that the unaltered strict graph from the previous flattening calculation is itself schön.

## 4. If only individual levels of the six characters are allowed

Here the source deletes additional levels in \(a\) alone. All these arrangements are log-linear in formal coordinates, so the argument of §3 works with no nonlinear equation. We also use the necessity of the connected rays. For these binomial arrangements the sign and maximum-basis fan is the log canonical fan. In the initial graph the original-coordinate stabilizer must fix every character of zero valuation, and the linear part has exactly the independent scalings of the initial matroid components. This gives exactly the cone dimension, leaving no positive-dimensional stabilizer on each orbit stratum. The argument in *STCI-very-affine-one-and-two-marks.md*, §4, is unchanged by translating a level or adding distinct parallel levels. See [Luxton–Qu, Theorem 2.14](https://arxiv.org/html/0902.2009v2) and [Hacking–Keel–Tevelev, Theorem 1.10](https://arxiv.org/pdf/math/0702505). Every intrinsic tropical fan refines this fan. A connected rank-four point therefore contributes a divisor that cannot be discarded on any intrinsic schön model. If its base image is a point of the unmodified surface, a flat map is impossible there.

### Three levels on the base alone

On \(q=1\) each new indexed level meets only one of the three prescribed points. Thus at least three levels are necessary. Take
\[
 \chi_2=-1,\qquad \chi_{-1}=\omega,\omega^2.
\]
These cut \(q=1\) and \(\eta=1\) exactly as required. They give no new multiple vertex outside \(V\cup P\). Indeed a new level meeting two old levels passes through \(V\). A meeting of two new levels has \(q^3=-\omega^{\pm1}\), so \(q\) has order 18 and none of the old levels is present. Blowing up multiple vertices and the indicated double intersections realizes exactly \(B_{14}\). The opposite choice of signs below serves a different purpose.

### Why no collection of levels gives flatness over exactly this base

Write \([r,s]=(\xi^r,\xi^s)\) for a primitive twelfth root \(\xi\) with \(\xi^3=i\). To hit \((i,1)\), up to reflecting \(q\mapsto q^{-1}\) and inverting both coordinates, one must add a level in the following table. Each row gives two forced point images outside \(V\cup P\). In every case \(c=b/a\).

| New level | Forced \(a\) | Corresponding \(b\), respectively |
|---|---|---|
| \(\chi_2=-1\) | \([2,2],[10,10]\) | \([6,6],[4,4]\) |
| \(q=i\) | \([3,3],[3,9]\) | \([6,0],[6,0]\) |
| \(\chi_1=i\) | \([0,3],[1,2]\) | \([3,6],[4,8]\) |

For a direct check, take the rows \((u,-u),(v,0),(0,w)\) in the independent logarithmic coordinates of \(b,c\). The vectors \(u,v,w\) run through the active characters of \(a,b,c\), using \((1,0)\) for \(q\) and \((j,1)\) for \(\chi_j\). In every entry the rows have rank four and are connected. One can check connectedness by choosing a basis and joining each remaining row to every basis element occurring in its expansion. The resulting graph is connected. Additional rows cannot disconnect an already connected spanning set. Both forced images therefore persist. This obstruction is for the intrinsic tori.

### Three levels and two further blowups suffice

Instead take
\[
 \chi_2=-1,\qquad \chi_1=\omega,\omega^2.
\]
The intersections of two new levels give exactly \((\zeta,\zeta)\) for the two primitive sixth roots \(\zeta\), on the old level \(\chi_{-1}=1\). Blow up those two points in addition to \(V\cup P\).

To verify that this suffices, any remaining double base vertex outside these centers lies on \(\chi_{-2}=1\), with \(\eta=q^2\) and \(q\) of order 8 or 9. This follows by solving \(\eta q^j=1\) against the new levels. The remaining doubles have different pairs of active levels from the double centers we blow up. In fact the pairs left over are \((\chi_{-2}=1,\chi_2=-1)\) and \((\chi_{-2}=1,\chi_1=\omega^{\pm1})\). There is no forced connected rank-four ray over such a vertex. Indeed at least one of \(b,c\) must be a vertex in \(V\). If the other has one active direction, that direction must differ from both base directions or the other base form is a coloop. The value of that character at \(a\), up to inversion, must then occur on \(V\). At order 8 the possible values in those other directions have order 8, or are \(\pm i\) for \(\eta\), which never occurs for \(\eta\) on \(V\). At order 9 all those values have order 9. Two vertex blocks are also impossible by their orders.

A singleton base level can give a point image only with both \(b,c\in V\). For the old singleton levels the original list suffices. For a new singleton this is impossible because every ratio of two points of \(V\) lies on an old level, as one checks from the nine points. This proves the two-extra-point upper bound. The same fan cuts and flatness argument as in §3 finish the construction.

## 5. What changes under label symmetry?

Suppose the same finite, inversion-stable sets of levels are used in each of \(a,b,c\). For a **chosen** forgetful projection the minimum in the six directions is now five additional levels per ratio. This statement allows the subdivision of the source to depend on the chosen projection.

One solution is to replace \(\chi_2=1\) by \(\chi_2\in\mu_6\) in the deleted arrangement. Blow up all its base vertices. Every vertex has \(\chi_2\in\mu_6\), since this already holds for the original nine. Every vertex ratio does too. A connected point image on a singleton level could therefore only have that level in direction 2. At a double vertex containing direction 2 the other form is a coloop in such a configuration. Hence both other vertices would have to be multiple vertices. These are
\[
 e,\epsilon,(-1,-1),(\omega,\omega^2),(\omega^2,\omega).
\]
Every pair on this list agrees in some other character as well, ruling out a singleton. The projection is flat after the corresponding cuts. This solution has 58 base vertices, counting all double and multiple vertices.

For minimality, covering \((1,\omega)\) forces a pair of cubic levels on some \(\chi_k\). Covering \((1,-1)\) and \((i,1)\) with at most four levels total then forces \(\chi_2=-1\) up to reflection, with at most one more level, necessarily at \(-1\). The following tests give a singleton image \(a=b/c\) of a connected rank-four point. Use the twelfth-root notation above.

| Cubic pair index \(k\) | \(b\) | \(c\) | \(a\) |
|---|---|---|---|
| \(\pm2\) | \([2,2]\) | \([2,0]\) | \([0,2]\) |
| \(0\) | \([8,8]\) | \([4,8]\) | \([4,0]\) |
| \(-1\) | \([3,0]\) | \([2,10]\) | \([1,2]\) |
| \(1\) | \([8,8]\) | \([6,0]\) | \([2,8]\) |

In the first three rows no character at \(a\) takes value \(-1\). The last row can only be repaired by adding \(\chi_{-1}=-1\). That produces a new witness \(b=[3,0],c=[3,9],a=[0,3]\). In each test the two other blocks have rank two, and the singleton character belongs to neither double block or else the block containing it is multiple. Expanding the singleton vector in both blocks proves connectedness. A singleton image cannot be blown up tropically for this base open by §1.

### A common source for all three projections

There is a further obstruction if all three projections must be compatible fan maps from one intrinsic schön source to the same intrinsic schön base, flat simultaneously. No finite inversion-stable set of levels in just these six directions works under that requirement.

Indeed every vertex \(a\) of the enlarged arrangement must be blown up on the base. Taking \(b=a,c=e\) produces a connected spanning configuration since the forms at \(e\) connect the same-direction triangles. In the base fan each double vertex therefore needs its diagonal ray, and a multiple vertex already has the uniform ray. If \(b,c\) are vertices and \(a=b/c\) lies on just one deleted level, consider the weight one on all active forms at that triple and zero elsewhere. Every cone containing this weight in its relative interior lies in the canonical cone by the refinement theorem. Hence weights agree within each connected component of the active matroid. The two vertex projections also require constant weights within each of the \(b,c\) blocks, by the two diagonal rays. The relation expressing the singleton in bases of the two blocks joins it to at least one form of each, forcing all three block weights to agree. The uniform vector is therefore a ray, giving a divisor over a singleton, which is impossible. Consequently a ratio of vertices lying on any deleted level must itself be a vertex.

For each old identity level, its finite subset of vertices is now closed under division, hence a group. Let the vertices on \(q=1\) have \(\eta\)-coordinates \(\mu_g\). This is the union of the indexed level sets. All deleted \(q\)-values belong to \(\mu_g\) too, by comparing vertices \((q,1),(q,q^{-1})\). Choose a primitive element \(t\) of \(\mu_g\) occurring at index \(i\). For any \(j\ne i\), every solution of \(q^{i-j}=t\) gives a vertex \((q,q^{-j})\). Dividing it by the vertex \((1,t)\) gives a vertex on \(\chi_i=1\). The group of \(q\)-values on that identity level thus has order divisible by
\[
 g\operatorname{lcm}_{j\ne i}|i-j|.
\]
Yet a generator of this group must occur at an intersection with a deleted level, so its order is at most \(g\max_{j\ne i}|i-j|\). This rules out \(i=\pm1,\pm2\). For \(i=0\) the group has order \(2g\), forcing a primitive order-\(g\) level at index \(2\) or \(-2\), again impossible. This obstruction already occurs for three labels when the three projections must share compatible fans. It does not apply to a single chosen forgetful map.
