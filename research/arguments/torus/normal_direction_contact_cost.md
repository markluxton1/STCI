# Normal direction degree, vertical intersection cost and signed residual contact

**Scope.** Over an algebraically closed field of characteristic zero; a proper homogeneous pair of degrees \(a,b\) in \(\mathbf P^3\) whose **entire** reduced support consists of the translated smooth quartics
\[
 C_i=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4],
 \qquad [w_i:u_i:v_i],\quad w_i u_i v_i\ne0.
\]
Write \([Y]=\sum_i n_i[C_i]\), \(m=\sum_i n_i=ab/4\). The degree-zero direction bound below is only for order-one equations at the chosen mark; the signed contact balance applies in arbitrary positive normal orders. The two kinds of normal direction degree are distinct, as are actual vertical cycle weights and first-row vanishing orders.

## Existing theory and the local question

The no-common-singularity degree bound for a smooth non-CI set-theoretic intersection is [Jaffe, Theorem X](https://arxiv.org/pdf/alg-geom/9410008); the bound excludes degrees at least \(2\deg(C)^4\) under that extra hypothesis. [Djaljapayan, Theorem 1.1](https://arxiv.org/abs/2612.26121) excludes either degree below five for singleton smooth rational quartic support in characteristic zero. Neither covers arbitrary multiple translates with common singularities. [R-0077](../../results/connected_normal_directions.md) gives strict-intersection connectedness under \(a\ge3r,\ b\ge3s\) and computes the normal extension of a constant section. [R-0100](../../results/saturated_flag_multiplication_determinant.md#statement) computes the determinant of multiplication on a saturated curvilinear flag. We use the latter two exact inputs here without requiring singleton support, connectedness or Gorenstein duality for an individual primary quotient. The remaining issue is what a constant graph costs in the actual strict intersection, and how the cost constrains the residual cycle.

## Balanced versus quotient graph degree

Scale the chosen mark to \([1:1:1]\); write the normalized affine quotient coordinates of any mark \(p\) as \((u,v)\) in this chart only. Put \(C=C_{1,1}\) and \(X=\operatorname{Bl}_C\mathbf P^3\). Its exceptional divisor \(E=\mathbf P^1_C\times\mathbf P^1_{\rm dir}\) is a product because \(N_{C/\mathbf P^3}=\mathcal O(7)^2\). In the chart \(z=1,x=t\), set
\[
 A_0=y-t^3,\qquad B_0=w-t^4-\tfrac32t(y-t^3)\pmod {I_C^2}.
\]
The homogeneous conormal rows \((2t^3,-3t^2s,s^3,0)\) and \((0,t^3/2,-3ts^2/2,s^3)\) have affine rows \((2t^3,-3t^2,1,0),(0,t^3/2,-3t/2,1)\). They annihilate the point and tangent and are independent, including at \(s=0\). Thus they trivialize the two balanced conormal summands after twisting by \(\mathcal O_C(7)\).

On the punctured parameter line, the quotient substitution gives the normal direction
\[
 [A_0:B_0]=[du:t(dv-\tfrac32du)].
\]
Consequently, if a balanced graph has primitive binary coordinates \([P:Q]\) of degree \(\rho\), the quotient graph in the sheared coordinates \([du:dv-\tfrac32du]\) is \([tP:sQ]\), with the endpoint factors cancelled. The exact degree is
\[
 \delta=\rho+1-\mathbf1_{Q(1,0)=0}-\mathbf1_{P(0,1)=0}.
\]
Primitivity excludes any other common factor and at either endpoint permits at most one newly created common factor. The two pure constant directions stay constant; a mixed constant balanced direction becomes a quotient direction of degree one. This is precisely a graph-degree comparison, not an identification of the two blowups at the ends.

Now take both normal orders \(r=s=1\) along \(C\), and let its generic transverse length be \(n>1\). The first rows of the two equations are generically proportional (otherwise the length is one). Their common primitive kernel is a graph \(\Gamma\) on \(E\), of degree \(\rho\). The first row of degree \(a\) is a section of \(\mathcal O_C(4a-7)^{\oplus2}\); with common zero-divisor degree \(g_F\) its primitive degree is \(\rho=4a-7-g_F\), and likewise for the other row. The strict pair has exceptional cycle
\[
 (n-1)[\Gamma]+\sum_x v_x[E_x],\qquad
 u_E=(n-1)\rho+v,\qquad v=\sum_x v_x .
\]
Indeed the plane blowup intersection formula at the generic point of \(C\) subtracts \(1\) from the length \(n\), and the common first row forces all exceptional horizontal weight onto the unique graph. Each \(v_x\) is the actual strict-intersection multiplicity at the generic point of the exceptional fiber over \(x\). Here \(v\) by itself denotes total vertical weight, not an orbit coordinate.

## A constant section has a minimum vertical cost

Assume \(\rho=0\), so \(\Gamma\) is constant. Call it pure at the two coordinate directions of this balanced endpoint frame, mixed at all others. Then
\[
 \boxed{v\ \ge\ d_T\left\lfloor\frac{n-1}{2}\right\rfloor,\qquad
 d_T=2\text{ (pure)},\quad d_T=3\text{ (mixed)}.}\tag{1}
\]
This applies even in the presence of residual translates.

**Primary flag.** Take the \(C\)-primary component by contraction of the generic primary algebra. The proper CI is unmixed, and this primary quotient is pure of dimension one. Locally at a point of the smooth reduced \(C\) its completion is finite free of rank \(n\) over the DVR of a lifted parameter (the lifted parameter is a nonzerodivisor by purity). Its generic algebra is curvilinear since an equation has normal order one. As in [the saturated flag construction](../normal-geometry/curvilinear_genus_and_defects.md#4-saturate-first-the-same-boundary-information-appears-as-divisors), the saturated order ideals are intrinsic and their quotients are lines on \(C\). Write the first quotient as \(L\) and the subsequent quotients as \(L^i(D_i)\) **via the actual multiplication maps**. In the constant direction case \(L=\mathcal O_C(-7)\), the quotient of the balanced conormal bundle: the ideal of the reduced support surjects onto the primary ideal, and its square has saturated order at least two. Associativity gives effective divisors
\[
 D_0=D_1=0,\qquad D_{i+j}\ge D_i+D_j,\quad i+j<n:
\]
the product of the \(i\)- and \(j\)-th line quotients into the \((i+j)\)-th is regular and generically invertible, and composing with the defining multiplication maps gives the stated inequality. Thus \(D_{n-1}\ge\lfloor(n-1)/2\rfloor D_2\) for \(n\ge3\).

**Quadratic obstruction.** On each chart choose coordinates \(l,w'\) whose linear classes generate \(L\) and its complementary relation, respectively. In the generic triple, i.e. modulo the third saturated order, write \(w'=c l^2\). The image of \(w'\) in the regular second quotient \(L^2(D_2)\) implies that the local rational coefficient \(c\) has poles bounded by \(D_2\). This uses the saturated order, not the ordinary \(I_C^2\) layer. On the overlap the normal-coordinate transition of [R-0077](../../results/connected_normal_directions.md#the-normal-bundle-of-a-constant-section) is, writing \(\alpha\) for the degree-\(-7\) transition and \(h\) for the quadratic term,
\[
 l_b=\alpha l_a\bmod I_C^2,\qquad
 w'_b=\alpha(w'_a+h\,l_a^2)\bmod (w'I_C,I_C^3).
\]
In the triple all omitted terms vanish when computing the coefficient of \(l_a^2\), because \(w'\) has saturated order two. Substitution yields \(\alpha c_b-c_a=h\). These rational coefficients therefore trivialize the class of the conormal extension after allowing the divisor \(D_2\). Equivalently, the extension on \(X\) of the constant section,
\[
 0\longrightarrow\mathcal O_C\longrightarrow
 N_{\Gamma/X}\longrightarrow\mathcal O_C(7)\longrightarrow0 ,
\]
has class killed by \(D_2\): dividing \(w'\) by \(l\) gives the same cocycle \(h\) in the blowup conormal transition. This argument uses no global retraction of the thickening onto \(C\).

The cited quadratic-transition calculation proves that this class has least effective annihilator degree \(d_T=2,3\), respectively (equivalently, the splitting is \(\mathcal O(d_T)\oplus\mathcal O(7-d_T)\)). A divisor of degree \(j\) kills the class exactly when its section of \(\mathcal O(j)\) lifts through the twisted normal sequence. Hence \(\deg D_2\ge d_T\).

**Actual cut and vertical multiplicity.** At a closed point \(x\in C\), choose a general local smooth surface \(l=0\) through \(C\), with tangent normal line at \(x\) avoiding the graph and the finitely many attachments of remaining strict curves. Its normal class \(l\) is then a local generator of \(L\). Choose the direction also in the open of \(E_x\) where a transverse cut measures its generic multiplicity; such a choice exists by purity of the strict complete intersection. On the surface let \(w'\) be a local defining equation of \(C\). The restrictions of \(F,G\) factor as \(w'f,w'g\). Completing at \(x\), the reduced augmentation of the cut algebra onto the DVR of \(C\) has torsion kernel
\[
 (w')/(w'f,w'g)\simeq k[[t,w']]/(f,g).
\]
In the blowup chart corresponding to direction \(w'\ne0\), the strict transform of this surface is given by \(l/w'=0\) and is isomorphic to the original surface, since the center is Cartier on it. The two divided equations restrict to \(f,g\); the cut meets \(E_x\) transversely at one point and avoids all other strict-intersection supports there. Its local intersection length is therefore \(v_x\) (zero if the fiber is absent), by the multiplicity formula for a parameter on the one-dimensional Cohen--Macaulay strict intersection. In particular this is not just the number of common zeros of the first rows.

The quotient to the \(C\)-primary component induces a surjective map of these cut algebras compatible with the reduced augmentations, both generically isomorphisms to the reduced DVR after the cut. Their torsion kernels thus map surjectively. Apply [R-0100](../../results/saturated_flag_multiplication_determinant.md#statement) to the primary algebra with \(q=l\) and \(t_q=0\). Its cut torsion has length \(\operatorname{ord}_x D_{n-1}\). It follows that \(v_x\ge\operatorname{ord}_x D_{n-1}\). Summing and using the product and quadratic bounds proves (1); for \(n=2\) the assertion is simply \(v\ge0\).

For order-one equations an entire exceptional fiber is present exactly when both first rows vanish at its base point, i.e. both surfaces are singular there. Thus for a constant direction, no common singularity along \(C\) implies \(n\le2\). No assertion is made that every vertical weight is a first-gradient order or that the converse to the inequality holds.

## Signed contact balance in arbitrary normal orders

Return to arbitrary positive orders \(r,s\). Let \(H\) be the pullback of a hyperplane, \(A=4(as+br)-14rs\), and \(M=m-rs\). The strict surfaces have classes \(aH-rE,bH-sE\), have no common divisor, and their proper intersection is an effective curve cycle. Write the bidegree of a horizontal exceptional component as \((e_i,k_i)\), meaning its intersection numbers with the two rulings give direction degree \(e_i\) and base degree \(k_i\). If its weight is \(w_i^{\rm cyc}\), plane intersection at the generic point of \(C\) gives
\[
 \sum_i w_i^{\rm cyc} k_i=n-rs,\qquad
 u_E=\sum_i w_i^{\rm cyc} e_i+\text{total vertical weight}.
\]
The blowup intersection numbers \(H^2E=0,\ HE^2=-4,\ E^3=-14\) give
\[
 E\cdot(aH-rE)(bH-sE)=A.
\]
Since \(E|_E=\mathcal O(7,-1)\) in the base/direction convention, the exceptional-cycle contribution is \(7(n-rs)-u_E\).

At the other translates there are only the two endpoint meetings with \(C\). More generally, without scaling, the orbit \(C_{u_j,v_j}\ne C_{u,v}\) has contact at the first endpoint \(3+\mathbf1_{u_j=u}\): pull back the two normal equations \((y-ux^3,w-vx^4)\) in \(z=1\) to the other orbit and take the smaller nonzero order. At the other endpoint use \(w=1\), parameter \(y\), and equations \(x=(v^2/u^3)y^3,\ z=(v^3/u^4)y^4\). This gives \(3+\mathbf1_{v_j^2/u_j^3=v^2/u^3}\). Accordingly its strict transform meets \(E\) with total degree
\[
 6+\mathbf1_{u_j=u}+\mathbf1_{v_j^2/u_j^3=v^2/u^3}.
\]
The contact is eight only for the distinct opposite mark \([w:u:-v]\); six or seven occurs at the other marks. Pullback of the original curve ideal to each normalization has exactly this vanishing degree, so this computes the contribution to the strict-transform cycle including generic multiplicity.

Let \(n_6\) be the total contact-six weight, \(n_{\rm opp}\) the opposite weight (zero if absent). The residual contribution is \(7(m-n)+n_{\rm opp}-n_6\). Thus
\[
 \boxed{n_{\rm opp}-n_6=A-7M+u_E,\qquad
 m-n\ge |A-7M+u_E|.}\tag{2}
\]
The residual here removes the *whole* \(C\)-primary contribution, not one reduced copy by linkage. When both orders are one and the direction is constant, insert (1) in the **signed** lower estimate \(n_{\rm opp}\ge A-7M+v\), not inside an absolute value. A positive estimate forces the opposite mark. In singleton support with constant direction the necessary equality and bound are
\[
 v=7(m-1)-4(a+b)+14
 \ \ge\ d_T\left\lfloor\frac{m-1}{2}\right\rfloor .
\]
Neither this condition nor the arbitrary-order balance rules out singleton support in all degrees. Higher-order common loci may have several horizontal directions; (1) was not proved for those orders.

### Common leading divisors (late source comparison)

A December 23 chat fragment, recovered in the December 24 follow-up
review, uses \(p,q\) for the two normal orders (our \(r,s\)) and records
the leading divisors \(D_F,D_G\) on \(E\). In the base/direction
convention of this owner the reported classes are
\[
 D_F\sim(4a-7r,r),\quad D_G\sim(4b-7s,s),\qquad
 H_c=\gcd(D_F,D_G),\quad \Delta=rD_G-sD_F .
\]
Here \(H_c\) means the common effective divisor (called \(H\) in the
chat), not the ambient hyperplane pullback used above. In singleton
support the source's strict intersection cycle \(Z\) has reported
class
\[
 Z\sim(7m+7rs-4(as+br),\,m-rs).
\]
The class agrees with the established signed balance (2) for the
singleton, with \(u_E=7M-A\). For nonsingleton support, the full strict
intersection is not a curve cycle on \(E\); its contact with the other
translates must stay in (2).

The source additionally reports a joint reconstruction from
\((H_c,\Delta,Z)\), with \(Z\ge H_c\) and the same reduced support
as \(H_c\) in the singleton case. The restrictions and signed
divisor difference concern leading equations; the strict cycle
weights concern the entire divided pair, not simply the leading
common divisor. The cycle class alone does not verify the stated
local multiplicity inequality or the proposed reconstruction of
higher normal layers. The full local argument from the source
was not recovered. Keep these as source leads, distinguishing
the accepted numerical balance from an unverified reconstruction
of the cycle or of the actual ideal.

## Actual-pair controls

### A pure constant direction with one unit elsewhere

Use \(U=z^2y-x^3\). The cubic mate classification agrees with [the known cubic moment restriction](chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree): for a mate of degree \(4k\), supported wholly on translated quartics on \(U=0\), the normalized divisor polynomial on \(u=1\) has degree \(N=3k\), nonzero constant and leading coefficients, and no linear term \(P'(0)=0\). In roots this last condition is \(\sum_i n_i/v_i=0\).

For clarity, on \(U=0\) the Laurent restriction is \(c\,t^\ell v^j\prod_i(v-v_i)^{n_i}\). In the line \(z=x=0\), the only permitted intersection point is \([0:0:0:1]\); the restriction on that line is therefore a nonzero multiple of \(y^{4k}\). This monomial is the unique homogeneous monomial of weight \(12k\) with \(w\)-exponent zero, so its coefficient cannot cancel. Polynomiality and the nonzero \(v^0\) coefficient fix \(j=0,\ell=12k\). For weight \(12k\), the exponent \(j'\) of \(w\) satisfies \(j'=2i+3l\), where \(i,l\) are the exponents of \(x,z\); hence \(j'=1\) is absent. The total degree \(N\) follows either from the cycle degree or Bézout.

Conversely lift each \(v^{j'}\), \(j'=0,2,3,\ldots,3k\), by
\[
 x^iz^ly^{4k-3i-4l}w^{j'},\qquad
 0\le i\le2,\qquad i\equiv2j'\pmod3,\qquad l=(j'-2i)/3 .
\]
These exponents are nonnegative: at \(j'=3k\) take \(i=0\); below it the \(y\)-exponent is \((12k-4j'-i)/3\), and for \(j'=0,2,3,4\) the displayed choice already has \(l\ge0\). At all greater \(j'\) this is automatic. Denote by \(H_P\) the sum of these lifts with coefficients from \(P\); its restriction is \(t^{12k}P(v)\). The pair is proper since \(U\) is irreducible and the restriction is nonzero, and the lengths account for all of Bézout, so no other curve component remains.

Take \(P(v)=(1-v)^{N-1}(1+(N-1)v)\). The resulting cycle has \(N-1\) copies of \(C_{1,1}\) and exactly one copy of \(C_{1,-1/(N-1)}\). Adding a general degree-\((4k-3)\) multiple of \(U\) to the mate keeps the ideal and ensures its order one on the chosen mark. The first rows there have kernel \(du=0\), pure and constant in both models. Hence arbitrarily high multiplicity with one other unit is compatible with zero direction degree, though it must pay the vertical cost. This example has vanishing first moment and is not a nonzero-moment control.

### Both surfaces integral, with nonconstant first-row ratio

Take \(b=12j\), \(j\ge1\), \(k=b/4,\ l=b/3\), and distinct nonzero \(u_i\) for \(1\le i\le l\), \(u_1=1\). Put
\[
 D_1=\prod_i(z^2y-u_i x^3),\qquad
 D_2=(y^4-zw^3)^k+U y^{b-9}w^6.
\]
Use \(D_2+\lambda D_1,\ D_2+\mu D_1\) for distinct nonzero scalars. Both have degree \(b\). On the coordinate torus the two building blocks are \(t^b\prod_i(u-u_i)\) and \(t^{3b}g(u,v)\), where
\[
 g=(u^4-v^3)^k+(u-1)u^{b-9}v^6.
\]
For \(u=u_i\), \(g(u_i,v)\) has nonzero constant and degree \(3k>6\); thus all its roots lie in the interior. The lengths exhaust \(l\cdot3k=b^2/4\), and the ideal \((D_1,D_2)\) is proper: no factor of \(D_1\) divides \(D_2\). On the three marks with \(u=1,\ v^3=1\), the length is \(k\). Their \(g\)-row has nonzero \(du\)-derivative \(v^6\) since \(k\ge3\), and zero \(dv\)-derivative. The two first rows consequently lie along \(du\); their ratio has the form \((t^{2b}v^6+\lambda L)/(t^{2b}v^6+\mu L)\), \(L=\prod_{i>1}(1-u_i)\ne0\), so it is nonconstant.

Each surface is integral. After stripping \(t^b\) its equation on the torus is the primitive polynomial \(t^{2b}g+\lambda\prod_i(u-u_i)\) over \(k[u,v]\). Primitivity holds since \(g\) is divisible by none of the factors \(u-u_i\). Eisenstein at \(u-1\) proves irreducibility over \(k(u,v)\): the leading coefficient is a unit of the localized DVR and the constant term has order exactly one. Gauss' lemma and localization prove irreducibility on the torus. No coordinate variable divides the original form: the terms surviving at each coordinate hyperplane do not cancel identically (for example at \(z=0\) they include \(y^b\), at \(y=0\) the powers of \(zw^3\) and \(x\), and at \(w=0\) the term \(y^b\); at \(x=0\) the term \(y^b\) also survives). Thus no component lies outside the torus. These are arbitrarily high-degree integral controls for zero direction degree, with first rows independent over the constants rather than merely constant scalar multiples.

### Every direction degree in a range on the same actual cycle

Again \(b=12j,\ k=b/4,\ l=b/3\). Set
\[
 F=y^b-z^kw^{3k}+KU,\qquad G=F+U^l,\qquad\deg K=b-3.
\]
The pair generates \((F,U^l)\), is proper, and its torus lengths exhaust the degree. Its cycle is \(l\sum_{v^{3k}=1}C_{1,v}\), independent of \(K\). At \(C_{1,1}\) the common first row in the balanced frame is
\[
 (K|_C-\tfrac{k}{2}t^{3b-3},\ -3k\,t^{3b-4})
\]
in the affine chart. Indeed \(dy=A_0,\ dw=B_0+\tfrac32t A_0\) for the normal differences and the derivative of the displayed two pure powers gives the two terms. As global first-row sections they have degree \(4b-7\), but both share \(s^5\) since their affine degrees are at most \(D'=4b-12\). Removing this fixed factor, homogenize to degree \(D'\).

The first entry can be any binary form of degree \(D'\): sums of \(b-3\) weights from \(\{0,1,3,4\}\) fill \([0,D']\), since two weights fill \([0,8]\) and adding each further weight preserves the interval. Choose that entry to be \(t^i+t^j\) for \(0\le i\le3b-4\le j\le D'\). The second is a monomial, so the only common factors are \(t^i,s^{D'-j}\). The primitive kernel degree is \(j-i\), and all integers \(0,\ldots,D'\) occur by choosing an interval \([i,j]\) of that length containing \(3b-4\). The second entry is nonzero, so orders remain one for both equations at the chosen mark. Equation (2) fixes \(u_E\) on this fixed cycle and the vertical weights compensate for the changing horizontal degree.

These controls concern actual proper pairs. The pure constant examples and the fixed-cycle variation do not exclude singleton support or establish the minimum direction degree under an additional nonzero-first-moment hypothesis. For cycle recovery rather than direction constraints, see [moving orbit resultant](moving_orbit_resultant.md).

The [contact-forced adjoints](contact_forced_adjoints.md) give the common smooth-end contact, singular-orbit count, signed saturation and gradient-only sufficient test as refinements of this balance.
