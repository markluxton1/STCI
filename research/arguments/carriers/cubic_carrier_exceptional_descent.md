# Cubic carriers: exceptional directions and normalization descent

**Scope.** Let \(k_0\) be an algebraically closed field of characteristic zero and \(C=[s^4:s^3t:st^3:t^4]\subset\mathbb P^3\). This argument recovers the sole-support cubic exclusion for this fixed embedding, in every mate degree, including nonnormal cubic surfaces. It is an alternative route to a special case of the stronger [Craighero–Gattazzo theorem](https://www.numdam.org/item/RSMUP_1989__81__171_0/), not a new degree exclusion. The first two blow-up intersection formulas are instances of [R-0094](../../results/sole_support_blowup_inequality.md) and [R-0077](../../results/connected_normal_directions.md); the general exact fixed-carrier conductor criterion is already [R-0003](../../results/fixed_carrier_conductor_criterion.md). The useful additions here are the cubic-symbol restriction on what those exceptional directions can realize, a uniqueness calculation and a degree-five next-line example, and precise conditions under which the two nonnormal obstructions travel. These are reconstructed from the discussion; no separate review status is asserted here.

## Claim and common reduction

Suppose \(F\) is cubic and \(G\) has degree \(b\), meet properly, and have sole reduced support \(C\). Then \(b=4k\) and the cycle is \(3k[C]\) for some \(k\ge1\). All irreducible factors of \(F\) must contain \(C\): intersecting any factor with \(G\) gives a nonempty proper curve with support in \(C\). No plane contains \(C\); a quadric factor would be the unique smooth quadric \(Q=(zw-xy)\). It cannot be a carrier with sole support \(C\), since \(C\) has type \((1,3)\) on \(Q\) and a hypersurface cuts a diagonal class. Thus \(F\) is integral, and neither \(F\) nor \(G\) contains \(Q\).

Restriction to \(Q\) bounds the generic normal order of \(F\) by one, and that of \(G\), written \(q\), by \(\lfloor4k/3\rfloor\). An order \(j\) in \(I_C\) gives at least \(jC\) on \(Q\); the bound follows from its larger ruling coefficient. All multiplicities below refer to actual proper intersections.

## Reusable local lemma: actual quadratic pole and the ADE cost

Suppose a smooth curve \(B\) lies on a hypersurface \(S=(F)\) in a smooth threefold, and its generic order on \(B\) is one. In a local frame around a point of \(B\) take parameter \(t\) on \(B\) and normal coordinates \((m,v)\) for which the first normal symbol is \(D(t)m\); write \(c_2(t)\) for the coefficient of \(v^2\). On the first blow-up, in the chart \(m=v\eta\), the strict equation has first symbol \(D(t)\eta+c_2(t)v\) along the section \(\eta=v=0\). The next direction is the saturation of its generic kernel, hence its projection to the quotient normal line of the first exceptional divisor has zero divisor equal to the pole divisor of \(-c_2/D\). This assertion is frame-independent: regular changes of splitting alter the affine slope by a regular term and a unit. At a point where \(D\) vanishes to order \(r\), this zero has order \(\max(0,r-\operatorname{ord}c_2)\).

At a point where \(S\) has an ADE singularity, its exceptional rank is at least the corresponding entry:

| \(r=\operatorname{ord}D\) | \(c_2\) nonzero at the point | \(c_2\) zero at the point |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 3 | 4 |

For \(r=1\), the quadratic form contains a nonzero \(tm\) term, and has rank three or two according as \(c_2(0)\ne0\) or \(=0\). For \(r=2\), a rank-one quadratic form already gives type \(D\) or \(E\), of rank at least four; rank zero is not ADE. In the rank-two case split off the \((m,v)\) quadratic form by the formal Morse lemma with parameter \(t\). The critical point in these variables is \(O(t^2)\), and the critical value is
\[
-\tfrac12 D(t)^2\,(H(t)^{-1})_{mm}+O(t^6),
\]
where \(H(t)\) is their Hessian at \((m,v)=0\); this uses \(F|_B=0\). The inverse entry vanishes at \(t=0\) if \(c_2(0)=0\), since the complementary diagonal entry of \(H(0)\) is \(2c_2(0)\). Thus the remaining one-variable function has order at least four or five, yielding \(A_3\) or \(A_4\) or worse. The lemma's pole statement uses no normality. Only the rank consequence assumes ADE.

## Normal cubic: two exceptional budgets and one endpoint restriction

A normal cubic other than the cone over a smooth plane cubic has ADE singularities of total exceptional rank at most six (the resolution has the cubic \(E_6\) configuration bound; see [the cubic singularity classification and rank bound](https://link.springer.com/article/10.1007/s13163-019-00298-y)). A cone over a smooth plane cubic cannot contain \(C\): projection from the vertex is nonconstant on this nonplanar curve and extends to a map from its smooth normalization \(\mathbb P^1\) to the elliptic base.

Use the balanced conormal of [R-0020](../../results/quartic_conormal_characteristic_jump.md). For the subsequent cubic computations, put \(z=1,x=t\) and
\[
v=y-t^3,\qquad u=w-t^4-\tfrac32tv .
\]
On the reverse chart \(w=1\), with parameter \(T=y/w\), put \(a'=x/w-T^3,\ b'=z/w-T^4\), and use \(u'=a'/2,\ v'=-3Ta'+2b'\). To first normal order these are \(t^{-7}u,t^{-7}v\), confirming the balanced framing. Let \(P(t),R(t)\) be the coefficients of \(u,v\) in the cubic first symbol. They have degree at most five in this chart. The cubic basis
\[
Qz,\ Qx,\ Qy,\ Qw,\quad
H=z^2y-x^3,\quad K=zy^2-x^2w,\quad L=y^3-xw^2
\]
is complete: restriction of cubics spans every degree-twelve monomial on \(C\), giving a seven-dimensional kernel, and the displayed basis is independent by weights. The respective symbols are
\[
(1,t/2),\ (t,t^2/2),\ (t^3,t^4/2),\ (t^4,t^5/2),\
(0,1),\ (-t^2,t^3/2),\ (-2t^5,0).
\]
In particular, \(R_i=P_{i-1}/2\) for \(i=1,2,4,5\), and \(R_3=-P_2/2\).

**First budget.** Blow up \(C\). The exceptional surface \(E\) is a product, with \(E|_E\) of degree seven on a constant section and minus one on a fiber. The strict intersection lies in \(E\). Its horizontal direction is a unique section \(B\), since the first symbol of \(F\) is linear in the normal direction generically. Write \(e\ge0\) for its direction degree and \(V\) for the total coefficient of vertical fibers. Its cycle has horizontal coefficient \(3k-q\). Intersecting with \(E\) in the two ways gives
\[
(3k-q)e+V=5(k-q).
\]
Indeed the required intersection is \(4(3q+4k)-14q\), while the cycle supplies \((3k-q)(7-e)-V\). Thus \(q\le k\) and \(e\le1\).

For \(e=0\), a coordinate-axis covector gives \(F=H\) or \(F=L\) from the symbol basis. Both are nonnormal. In a mixed constant direction \(R=\theta P\), \(\theta\ne0\), the coefficient relations give \(P\) proportional to \((1-\tau)(1+\tau+\tau^2)^2\), where \(\tau=t/(2\theta)\). In characteristic zero this scalar has a simple and two double zeros. They are singular points of \(F\) on \(C\). The rank lemma already requires rank \(1+3+3=7\), excluding a normal cubic without computing the actual quadratic correction at these points.

**Second budget.** For \(e=1\), the scalar factor \(D\) of \(P,R\) has degree four and \(V=2k-4q\). On \(B\), the first two strict surface classes have degrees \(6,16k-6q\), and \(0\to O(2)\to N_{B/X_1}\to O(6)\to0\), so \(\deg N=8\). The first strict equation still has order one on \(B\), since its restriction to \(E\) has a simple linear direction root at the generic point. Let \(s_1\) be the order of the second on \(B\), \(1\le s_1\le q\) by restricting to \(E\). Blow up \(B\). The required intersection with the new exceptional surface is \(16k-6q-2s_1\). The new horizontal coefficient is \(3k-q-s_1\), the continuing line has degree \(\lambda\), and each old vertical fiber contributes exactly its coefficient: it met \(B\) transversely in \(E\). New verticals only subtract. Hence
\[
16k-6q-2s_1\le (3k-q-s_1)\lambda+2k-4q .
\]
If \(\lambda\le4\) this is impossible. Therefore the actual pole divisor from the local lemma has degree \(6-\lambda\le1\). At most one simple zero of \(D\) can have an uncancelled quadratic coefficient, and at every double zero that coefficient must vanish. The rank bound now excludes \(1+1+1+1\) (at least \(1+2+2+2\)), \(2+1+1\) (at least \(4+1+2\)), and \(2+2\) (at least \(4+4\)). No classification of split next bundles is needed. The scalar has a zero of multiplicity at least three.

**Endpoint restriction.** Homogenize \(P,R\) in \([s:t]\) to degree five. Their difference in the quadric direction is
\[
sR-\tfrac t2 P=R_0s^6-P_2s^3t^3-\tfrac12P_5t^6 .
\]
Equivalently, on \(Q\) the remaining class after removing \(C\) is two ruling fibers, pulled back to \(C\) by the cubing map. The displayed polynomial is nonzero, or \(Q\) divides the cubic by the symbol basis. It contains \(D\), so a zero of \(D\) of multiplicity at least three must be a ramified point of cubing, \(p_0\) or \(p_\infty\). By reversal take \(p_0\). In the affine chart write \(P=D(a+bt), R=D(c+dt)\). If \(D=t^3(d_0+d_1t)\) with \(d_0\ne0\), the coefficient relations in indices three, four, five force respectively \(c=0,d=a/2,b=0\). Then \(R=tP/2\), a contradiction. If \(D\) has order four, take \(D=t^4\) up to scale. The relations give \(P=t^4(a+bt)\), \(R=(a/2)t^5\), hence \(F=a wQ-(b/2)L\), singular along \(y=w=0\); this is not normal. These contradictions finish the normal case.

## Nonnormal cubic: rulings and conductor descent, independently of the budgets

For an integral nonnormal cubic the singular locus has a curve by Serre's criterion. A general plane section is an integral plane cubic; each general-plane point on the singular curve is singular in the section, so its arithmetic genus shows the singular curve is a single line \(\ell\). In coordinates \(u,v\) cutting out \(\ell\), the cubic has form \(Z f_2(u,v)+Wg_2(u,v)+h_3(u,v)\). It has no singular points off \(\ell\): such a point would give a common root of all three binary polynomials, hence a linear factor of the cubic. A general plane through the double line cuts \(2\ell\) plus a residual line. If all these residual lines met \(\ell\) at the same point, their dense sweep would be a cone. Otherwise a general residual line avoids the finite set \(C\cap\ell\). On the smooth carrier near all its intersections, the mate cuts \(3kC\) as a Cartier divisor, so every order of its restriction to the residual line is a multiple of \(3k\). Their sum is \(4k\), a contradiction.

For the cone, projection from the vertex forces \(C\) through it and is of degree one onto the plane cubic: the degrees of the respective linear systems are four if the vertex is off \(C\), or three if it is on \(C\), and must be divisible by three. The base is a nodal or cuspidal integral plane cubic (the smooth case is excluded above). Write its normalization as \([a:b]\mapsto[f_0:f_1:f_2]\) with cubic binary forms. The normalized projective cone is \(\operatorname{Proj}k_0[Z,a,b]\) with weights \((3,1,1)\). It maps finitely and birationally to the original cone: the three \(f_i\) have no common zero on \(\mathbb P^1\), hence \(k_0[a,b]\) is finite over the ring they generate, and projectively the map is birational over the smooth base. In these coordinates \(C\) has strict inverse curve \(lZ-P_4=0\), where \(l\) is linear and \(P_4\) quartic and coprime to \(l\) (the projected coordinates on \(C\) are \(lf_i\) and the vertex coordinate at \(l=0\) is nonzero). The weighted homogeneous ring is factorial and the pullback of the mate has no residual divisor, so it is a scalar times \((lZ-P_4)^{3k}\).

Every coefficient of this power must lie in the graded ring generated by the \(f_i\). Pick a plane coordinate \(f\) nonzero at the singular base point. At a node the coefficient \(l^{3k}/f^k\) must have equal values at its two normalized points; \(l\) cannot vanish at both, so it vanishes at neither. Taking the quotient of the next coefficient, suitably trivialized by \(f^{k+1}\), by the first shows \(P_4/(lf)\) has equal values at the two points. The projected plane coordinates already agree, so this would identify two points on the smooth embedded \(C\). At a cusp with \(l\) nonzero, the same quotient must descend and therefore has zero derivative on the normalized base; the plane-coordinate ratios already have zero derivative there, contradicting immersion of \(C\). If \(l\) vanishes at the cusp, the coefficient \(lP_4^{3k-1}\), trivialized by the appropriate power of \(f\), has a simple zero upstairs and cannot descend. The argument uses invertibility of \(3k\) in characteristic zero. This finishes the cone without a normality assumption on its base.

For a characteristic-zero field not embedded in \(\mathbf C\), the equations, marked support and resolution data may be defined over a finitely generated subfield and checked after an embedding of that field into \(\mathbf C\). Properness, the support condition, the ranks and the coefficient tests are preserved by algebraically closed field extension.

## What can be reused outside cubic degree

- **Weighted ruling test, including a curve in the conductor.** On the finite normalization of an integral degree-\(a\) carrier, let \(C_i\) be the inverse branches with generic degrees \(d_i\) over a degree-\(c\) curve. A mate of degree \(b\) requires positive weights \(n_i\) with \(\sum n_i d_i=ab/c\), by finite pushforward of a Cartier cut. If the normalization itself has a ruling with a general fiber mapping isomorphically to a line, and each \(C_i\) dominates the ruling base, also \(\sum n_i r_i=b\), \(r_i=C_i\cdot f\ge1\). Hence \(a/c\le\max_i d_i/r_i\); in particular if each \(d_i=1\), no degree \(a>c\) is possible, even with \(C\) in the conductor. This does not assume that a ruling on a resolution is already a ruling on the finite normalization. If a ruling exists only after resolving a vertex or base point, exceptional pullback terms must be retained.
- **Monic-power descent.** For \(A\subset B\), a monic \(P(Z)\in B[Z]\) with \(P(Z)^m\in A[Z]\) belongs to \(A[Z]\) if \(m\) is invertible in \(A\): comparing consecutive leading coefficients recovers each coefficient from \(m\) times that coefficient plus a polynomial in the already recovered ones. If the descended leading-coefficient power is a unit downstairs, dividing by it proves descent of the monic normalization, not of the leading coefficient itself. This extends the cone's coefficient test to multisections, not through a nonunit leading coefficient and not as a substitute for [full conductor descent, R-0003](../../results/fixed_carrier_conductor_criterion.md).
- **Actual direction versus bundle capacity.** Apply the pole lemma to the first section, not just its normal bundle. The scalar-uniqueness calculation below explains why a comparison at fixed cubic direction cannot be made by choosing another scalar divisor. The cubic proof needs no coordinate-stratum blow-up model: its ruling/cubing and endpoint relations are computed on the quadric and in two charts of the curve blow-up. Additional flag blow-ups can help measure specific boundary valuations for other carriers, but have not been shown to replace inverse support or conductor descent.

## A nonquadric degree-one direction determines the cubic

This comparison is stronger than a bound on the normal bundle. Use the notation of the cubic symbol above, and write \((P,R)=D(B,-A)\) for a primitive degree-one covector. Its quadric-agreement divisor is the binary quadratic \(T=sA+tB/2\), up to a nonzero factor. Assume \(T\ne0\). The sparse-symbol identity says that \(DT\) is a quadratic in \(s^3,t^3\). If the two roots of \(T\) have distinct cubing images, the quadratic is unique up to scale. A double root at an unramified point likewise forces a double zero of that quadratic.

There are two exceptions to that quick argument, which the cubic symbol resolves:

- Two distinct roots in one unramified fiber can be normalized to \(2T=t^2+t+1\). Take \(A=1/2+a_1t\), \(B=1-2a_1+t\) and \(D=(t-1)(\lambda t^3+\mu)\). The coefficient relation \(R_3=-P_2/2\) gives \(\lambda=-\mu\).
- A double root at the ramification point \(0\) has \(T\) proportional to \(t^2\). Write \(A=-ct/2,\ B=c+dt,\ d\ne0\), and \(D=t(\lambda+\mu t^3)\). Now \(R_3=0,\ P_2=d\lambda\), so \(\lambda=0\). Reverse coordinates at infinity.

Thus on the nonquadric degree-one locus the first direction determines the cubic if it is realized at all: its scalar divisor is unique and the cubic first-symbol map is injective. This is **specific to the cubic equation space** and does not contradict variability of the next normal extension for general embeddings.

As a check, \(A=1/2+t/4,\ B=1/2+t\) forces \(D=(t-1)(t^3-1)\), not \((t-1)(t^3+1)\). Its cubic is
\[
F=-\tfrac12 H+K-\tfrac12 L+\tfrac12(z+x-y-w)Q.
\]
Writing \(m=Bu-Av,\ v=B\eta\), restriction to \(m=0\) gives the coefficient \(c_2=-3t(t+1)(t^3-1)/8\) of \(\eta^2\). Therefore the correction \(-c_2/D\) has one simple pole and the next line has degree five. The purported second cubic from \(D=(t-1)(t^3+1)\) fails the cubic symbol relation and is not a comparison at fixed direction. Neither this surviving control nor the degree-five line produces a mate.
