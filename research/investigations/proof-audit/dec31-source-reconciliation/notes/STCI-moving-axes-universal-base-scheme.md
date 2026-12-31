# Moving axes: the universal base scheme and its compatibility

30 December 2026 · Research note · algebraically closed field, characteristic zero unless indicated

## Conclusion

Varying the two axes on the distinguished quadric has a natural compactification by the ordered Hilbert square. The universal joining-line incidence has a flat evaluation map to projective three-space. Its quadric-normal parameter is locally a product of three regular parameters (some may be units). This controls, at the scheme level, the collision of the two marked endpoint attachments with a ruling-line attachment. The same actual homogeneous equations pull back by this substitution.

For a hypothetical singleton complete intersection the resultant budgets for **all** axis choices are the restrictions of one explicit divisor on the ordered Hilbert square. They are automatically compatible at the cycle level, including where the axes coalesce. Reinforcing the budget with full local ideal data does give a single coherent attachment geometry, but the existence of a compatible family of local complete-intersection schemes does not force global homogeneous generation. We exhibit such a family for every multiplicity; it is not a homogeneous CI. No characteristic-zero nonexistence or strict-excess theorem for actual homogeneous pairs is proved here.

## 1. Established inputs and scope

The classical Chow construction identifies the determinant of the relative binary resultant with the Chow divisor of a proper pair. More generally, Eisenbud and Schreyer, [Resultants and Chow forms via Exterior Syzygies](https://arxiv.org/abs/math/0111040), construct the Chow complexes of coherent sheaves on Grassmannians and identify the determinant with the Chow form of the associated cycle when the sheaf has the indicated dimension. The standard ordered Hilbert square of a smooth surface in characteristic zero is the blowup of its ordered square along the diagonal; its quotient by exchanging factors is the ordinary Hilbert square. See, e.g., Kharlamov and Răsdeaconu, [On the maximality problem for the Hilbert square of real surfaces](https://math.vanderbilt.edu/rasdear/Hilb2_surfaces-selecta.pdf), §3 (elementary Hilbert square description; we need only the ordered blowup and its span morphism). Flatness can also follow from miracle flatness ([Stacks 00R4](https://stacks.math.columbia.edu/tag/00R4)); below the affine model proves it directly.

The unrestricted characteristic-zero problem for the monomial rational quartic is classically open in the literature; see Eisenbud, [Commutative Algebra with a View Toward Algebraic Geometry](https://www.math.ens.psl.eu/~benoist/refs/Eisenbud.pdf), §15.4, p. 364, which also records existence of set-theoretic presentations in positive characteristic. Craighero–Gattazzo, [No rational nonsingular quartic curve C4 P3 can be set-theoretic complete intersection on a cubic surface](https://www.numdam.org/item/RSMUP_1989__81__171_0.pdf), exclude cubic carriers in characteristic zero. Recent indexed results claim additional degree exclusions (including a reported quintic exclusion); the indexed arXiv identifier for the latter gave a different paper on direct inspection, so these claims are not used as verified inputs. None of the verified general results forces incompatibility of the moving-axis budgets in characteristic zero. A characteristic-insensitive local attachment argument cannot alone rule out the singleton geometry, given the positive-characteristic examples.

This note advances the previous three project notes on the joint base-point graph, the endpoint contact budget and relative base-point survival. It uses the actual pair for all projections; there is no assumption of independent generic choices.

## 2. A single universal parameter space for the axes

Write \(Q=\mathbf P^1_a\times\mathbf P^1_u\) by the Segre embedding. The family of axes \(A_a=\{a\}\times\mathbf P^1_u\) meets \(C\) in degree three; the other ruling meets \(C\) in degree one. If \(h(a,u)=0\) defines \(C\), then \(h\) has bidegree \((1,3)\). In the distinguished coordinates \(a=t^3/s^3,\ u=t/s\), so \(h\) is the graph equation.

Set
\[
 M=\operatorname{Bl}_{\Delta_Q}(Q\times Q),\qquad E=\text{exceptional divisor}.
\]
The span morphism \(\phi:M\to\operatorname{Gr}(2,4)\) sends two distinct points \(P,P'\) to their joining line, and a coincident pair with a tangent direction to the corresponding tangent line. Indeed the Plücker wedge \(P\wedge P'\) vanishes to first order on the diagonal; after dividing by the exceptional factor it is nonzero everywhere. Equivalently use the span of a length-two subscheme of \(Q\). The map is surjective, generically of degree two (the two orderings of the intersection with \(Q\)).

Let \(\pi:Y\to M\) be the projective line bundle of this span, and let \(e:Y\to\mathbf P^3\) be evaluation at the point on the span. There are two endpoint sections, denoted \(S_1,S_2\), and two ruling divisors \(R_a,R_u\) on \(M\), the strict transforms of \(a(P)=a(P')\) and \(u(P)=u(P')\). They are disjoint on \(M\): on the exceptional divisor they correspond to the two distinct ruling directions. On \(Y\) write their inverse images as \(\mathcal R_a,\mathcal R_u\).

For fixed distinct \(a_0,a_1\), the slice \(A_{a_0}\times A_{a_1}\subset M\) has joining-line bundle \(\operatorname{Bl}_{A_{a_0}\sqcup A_{a_1}}\mathbf P^3\) as its inverse image under \(\pi\); similarly for the other ruling. Allowing the two axis parameters to vary gives the entire non-ruling, non-tangent open set of the line Grassmannian. The compactification also retains the tangent-direction limits as the axes coalesce.

## 3. The universal local attachment equation

On a Segre affine chart let
\[
 P=(1,u,v,uv),\qquad
 P'=(1,u+r,v+r\theta,(u+r)(v+r\theta)).
\]
Here \(r,\theta\) are coordinates on one blowup chart of \(M\). The other chart interchanges the coordinate differences, covering the other ruling direction. Use the span basis \(P,(P'-P)/r\), which extends across \(r=0\). In its affine line chart the evaluated point \(X\) is
\[
 X=P+x(P'-P)/r.
\]
Thus its affine coordinates are
\[
 U=u+x,\quad V=v+\theta x,\quad W=uv+x(v+u\theta+r\theta).
\]
With \(q=W-UV\) the local quadric-normal coordinate,
\[
 \boxed{e^*q=\theta x(r-x).}
\]
Set \(y=r-x\). The coordinates \(U,V,x,y,\theta\) on \(Y\) are independent: \(r=x+y,\ u=U-x,\ v=V-\theta x\) give their inverse transformation. In coordinates \(U,V,q\) on the target, evaluation is exactly
\[
 \boxed{(U,V,x,y,\theta)\longmapsto(U,V,xy\theta).}\tag{1}
\]
On this chart the factors \(x,y,\theta\) are the first endpoint, second endpoint, and one ruling divisor, respectively. The two endpoint sections meet when \(r=0,x=0\); the triple intersection is the tangent direction of the ruling. The other blowup chart covers the opposite ruling. A convenient Segre affine chart can be chosen containing the relevant evaluated point and the endpoints (a decomposable linear form can be chosen nonvanishing at these finitely many points). On the affine line chart used above the evaluated vector has first coordinate one. In particular (1) covers the neighborhoods of all points above \(Q\), with factors not vanishing treated as units.

The map (1) is flat: it is the base change, in \(U,V\), of the flat map \(k[q]\to k[x,y,\theta]\) with \(q\mapsto xy\theta\) (a torsion-free module over a PID). The same formula covers the complement, or smoothness there follows from identifying the fiber with \(Q\). Globally evaluation is proper, faithfully flat of relative dimension two, and
\[
 e^*Q=S_1+S_2+\mathcal R_a+\mathcal R_u
\]
is a reduced simple normal crossings divisor. No unmarked component over the diagonal of \(Q\times Q\) is required.

For a local regular equation \(h\) of \(C\) on \(Q\) and parameter \(t\) along \(C\), choose the target coordinates \((q,h,t)\) near \(C\) (using local or formal coordinates). The other two coordinates are independent of \(x,y,\theta\) in (1). Consequently the *entire ideal* of any actual pair, not merely its cycle or lowest symbols, has local universal form
\[
 \boxed{(F(h,t,xy\theta),G(h,t,xy\theta)).}\tag{2}
\]
This is the common source of all collision clusters. At an ordinary endpoint or ordinary ruling attachment only one factor is nonunit; at a joint attachment two factors can vanish; at coincident endpoints in a ruling direction all three can vanish. The formula itself is uniform, including ramification at the longitudinal endpoints on \(C\), because we vary the endpoint on \(Q\), not only along a ruling line.

For any scheme \(Z\subset\mathbf P^3\), the family on \(Y\) is the scheme-theoretic flat pullback \(e^{-1}Z\). If \(Z\) is a local CI, this pullback is a local CI. This flatness is for evaluation to the ambient three-space, not a claim that a finite intersection over the four-dimensional axis base is flat over that base.

## 4. The full geometry of the special evaluation fibers

For \(X\notin Q\), the fiber \(e^{-1}(X)\) is \(Q\): choose the first point \(P\in Q\), and take the other intersection of \(XP\) with \(Q\), with the tangent direction retained when the intersection doubles. The construction is regular; e.g. the projection from \(X\) is the double cover of the plane of lines through \(X\), with exchange of the roots. Since \(X\notin Q\), a line through it cannot lie on \(Q\).

For \(X\in Q\) the fiber has four smooth surface components:
- the first endpoint is fixed at \(X\), giving \(\operatorname{Bl}_X Q\);
- the second endpoint is fixed at \(X\), giving another \(\operatorname{Bl}_X Q\);
- the two marked points lie on \(A_X\), the first ruling through \(X\), giving \(A_X\times A_X\);
- the two marked points lie on the other ruling through \(X\), giving the analogous product.

The first two components meet along their exceptional curves \(\mathbf P(T_XQ)\). Each ruling component meets each endpoint component along a copy of the ruling through \(X\) (strict transform on the endpoint blowup; marked-coordinate section in the ruling product). There are two triple points corresponding to the two ruling directions; the ruling components do not meet one another. The above local monomial model proves the scheme fiber is reduced with these normal crossings. Its incidence complex consists of two triangles sharing the endpoint-component edge. Thus the attachments of both degenerate axis choices are visible in a single connected broken quadric.

In particular the fibers are connected. More strongly \(e_*\mathcal O_Y=\mathcal O_{\mathbf P^3}\): by Stein factorization the finite part is birational, as the generic fiber is a proper geometrically integral quadric, and the target is normal. If desired, the usual exact alternating resolution of the structure sheaf of the normal-crossing special fiber by its components, curves and triple points gives zero higher cohomology of its structure sheaf: all pieces are rational, and the incidence complex is contractible. Smooth fibers also have this vanishing; proper flat cohomology and base change then give \(R^ie_*\mathcal O_Y=0\) for \(i>0\). This latter observation is not needed for the budget result.

## 5. The all-axes resultant identity

Assume \(F,G\) have degrees \(a_F,b_G\), proper intersection \(Z\) with cycle \(m[C]\), so \(a_F b_G=4m\). On the universal bundle use the **full pullback pair**, before dividing by any individual axis factors. Its relative fiber degrees are \(a_F,b_G\).

Let \(H_1,H_2\) be the pullbacks of the hyperplane bundle of \(Q\) from the first and second points, and \(C_1,C_2\) the pullbacks of the marked curve divisors (their strict transforms since the diagonal is not contained in either). The resultant is a section of \(\phi^*\mathcal O_{\operatorname{Gr}}(a_F b_G)\), where \(\phi^*\mathcal O_{\operatorname{Gr}}(1)=H_1+H_2-E\). Its complete divisor is
\[
 \boxed{D=m(C_1+C_2+3R_a+R_u).}\tag{3}
\]
Proof: away from the diagonal and ruling loci, a joining line meets \(C\) exactly when one endpoint lies on \(C\); each contributes \(m\). A line lying in the first ruling meets \(C\) with total degree three, and a line in the other ruling meets with degree one. In the flat universal inverse image, at the generic point of each component over \(C\) the cycle has multiplicity \(m\); pushing forward the components over the two ruling divisors multiplies these by the indicated degrees. There are no whole joining fibers under the singleton assumption, since no projective line is contained in \(C\). The resultant divisor equals this pushforward cycle (or use the Chow form and its pullback). The tangent-direction exceptional divisor is not a component: a generic tangent line to \(Q\) at a point outside \(C\) misses \(C\).

In unblown ordered-pair coordinates this can be written, up to nonzero scalar, as
\[
 \operatorname{Res}_{\lambda,\mu}
 \big(F(\lambda P+\mu P'),G(\lambda P+\mu P')\big)
 =
 h(P)^m h(P')^m [a,a']^{3m}[u,u']^m. \tag{4}
\]
Each side is a section of \(\mathcal O_Q(a_Fb_G,a_Fb_G)\boxtimes
\mathcal O_Q(a_Fb_G,a_Fb_G)\). The two bracket factors vanish on the exceptional divisor to combined order \(4m=a_Fb_G\); the change to the extended span basis divides out exactly this order. This is the reason there is no leftover exceptional budget in (3). The class check on \(M\) is equally simple:
\[
 C_1+C_2+3R_a+R_u\sim 4(H_1+H_2-E).
\]

At a fixed pair of first-ruling axes, the \(C_i\) terms restrict to the intersection divisors \(C\cap A_i\) (degree three), and \(R_u\) gives the diagonal contribution. The two distinguished triple-contact axes give the previous endpoint expression with multiplicity \(3m\) at each end. For axes of the opposite ruling the roles switch. If an individual original equation contains a particular axis, use the full pair first and retain its axis factors when comparing strict budgets; the singleton assumption forbids an axis common to both.

For every DVR trait \(\nu\) of \(M\) with generic point outside the divisor, the coefficient orders \(\alpha,\beta\) and full primitive intersection length \(b_\nu\) satisfy the previous exact base-point formula, now with full relative degrees:
\[
 \boxed{ b_G\alpha+a_F\beta+b_\nu
     =m\,\nu(C_1+C_2+3R_a+R_u). }\tag{5}
\]
Every single-axis and infinitely-near divisorial budget is a restriction of this same formula (with the relevant strict corrections). Thus no incompatibility can arise from taking multiple independent copies of these divisorial bounds. They are restrictions of the pullback of one Chow divisor. Conversely the all-axes identity for a proper pair would force \([Z]=m[C]\) by surjectivity of the span morphism and uniqueness of the Chow cycle; this is a test equivalent to the desired support statement, not an exclusion of it.

## 6. Full scheme compatibility versus global homogeneous generation

Formula (2) shows why the local attachment compatibilities themselves are not contradictory. For any \(m\ge1\) take the globally defined local complete-intersection multiple \(Z_m=mC\) *as a Cartier divisor on \(Q\)*. Its ideal in the ambient three-space is locally \((q,h^m)\). Its inverse image on \(Y\) has ideal
\[
 (xy\theta,h^m).
\]
All attachment strata, including the triple meeting of the endpoint and ruling components, fit together. Its cycle is \(m[C]\) downstairs, and its projected intersection cycle upstairs is exactly (3), with no residual or whole joining line. This works over any characteristic in which the stated local coordinates and geometry apply.

This is deliberately not a homogeneous CI counterexample. If \(Z_m\) were the scheme cut by a homogeneous regular pair, its saturated ideal would contain the quadric equation \(q\), so at least one of the generators would have degree at most two. No plane contains \(C\), and the unique quadric containing it is \(Q\). The other equation on \(Q\) would then cut out \(mC\) with unequal bidegrees \((m,3m)\), which cannot be a hypersurface section of the quadric (equal bidegrees). Hence no such homogeneous regular pair exists for this model. It establishes compatibility of all local CI attachment schemes, not existence of the required global generators in prescribed degrees.

The distinction can be made exact: once ideals on the entire universal incidence are given with genuine faithfully-flat descent data for \(e\), descent recovers a unique ideal in \(\mathbf P^3\). It does not recover two global generators of chosen degrees. Conversely global section recovery for the evaluation line bundles is exact:
\[
 H^0(Y,e^*\mathcal O(d))=H^0(\mathbf P^3,\mathcal O(d)),
\]
and for any descended ideal \(\mathcal I\),
\[
 H^0(Y,e^*\mathcal I(d))=H^0(\mathbf P^3,\mathcal I(d)).
\]
The first equality follows from \(e_*\mathcal O_Y=\mathcal O\) and the projection formula for a line bundle. The second follows directly from the first: by faithful flatness a global section of the evaluation line bundle lies in the pulled-back ideal exactly when its descended section lies in the original ideal. Thus a pair of globally compatible sections of the correct evaluation bundles would really be homogeneous forms, not new axis-dependent choices. The obstruction is to finding such global generators, not to the scalar budgets or to abstract local attachment compatibility.

This gives a sharper formulation of the remaining STCI-specific question: among the ideals with these compatible normal-crossing pullbacks, can any admit a Koszul presentation by \(\mathcal O(-a_F)\oplus\mathcal O(-b_G)\) with \(a_Fb_G=4m\)? The all-axes geometry gives a common scheme-level model in which to test global generation or compatibility of the multiplication tensors. It does not itself furnish a contradiction. We make no novelty claim for the standard Chow or Hilbert-square constructions; the specialization to the moving-axis full attachment model and its relation to the previous budgets are the useful synthesis.
