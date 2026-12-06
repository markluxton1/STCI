# Exceptional order histories for singleton sextics

**Scope.** Characteristic zero, \(C=[s^4:s^3t:st^3:t^4]\). The equations form a proper \((6,6)\) intersection with sole reduced support \(C\); no normality or integrality of either carrier is assumed. The case of exact generic orders \((1,2)\), up to order of the equations, is analyzed here. The order-\((1,1)\) case is not excluded. The degree-three screen and its consequences below do not exhibit or rule out an actual mate.

## 1. Existing inputs and the second count

Put \(Q=(zw-xy=0)\). Neither sextic contains \(Q\), for then the other would cut on \(Q\) a balanced divisor supported solely on a curve of class \((1,3)\). Restriction to \(Q\) bounds both original normal orders by two. The order-\((2,2)\) exclusion, hence generic curvilinearity, is already in the [sextic reduction](sextic_pair_reduction.md#why-every-pair-is-generically-curvilinear); it should not be recataloged.

Suppose the orders are \((1,2)\), with \(F\) of order one. Use the direct blow-up \(X_1\to\mathbb P^3\) along \(C\), not an ambient coordinate-stratum modification. The strict equations have classes \(6H-E,6H-2E\), their intersection has degree \(9-2=7\) over \(C\), and intersection with \(E\) is \(4(6\cdot2+6)-14\cdot2=44\). The line of an exceptional section of direction-degree \(e\) has degree \(7-e\), and each vertical fiber contributes \(-1\). Since the first symbol of \(F\) is linear, there is a single horizontal section \(B\), of cycle multiplicity seven, so
\[
44=7(7-e)-V_1.
\]
This forces \(e=0\) and \(V_1=5\). Thus the cycle is \(7[B]+\sum_P v_P[f_P]\), with \(\sum v_P=5\). The normal sequence for the constant section is
\[
0\longrightarrow\mathcal O\longrightarrow N_{B/X_1}\longrightarrow\mathcal O(7)\longrightarrow0.
\]
The strict divisor degrees on \(B\) are \(17,10\). The strict \(F\) has generic order one there because its first restriction to \(E\) cuts the section simply. The strict \(G\) has order \(s=1\) or \(2\): its restriction to \(E\) is quadratic in the direction and nonzero at the generic fiber as a polynomial. These counts use the intersection identity in [R-0094](../../results/sole_support_blowup_inequality.md) and the marked exceptional geometry of [R-0077](../../results/connected_normal_directions.md).

In balanced coordinates at \(p_0\) take \(t=x,\ v=y-t^3,\ u=w-t^4-\tfrac32tv\) on \(z=1\). Write \(m=u+\theta v\) for a finite constant direction, with the reversed chart covering the missing axis. Generically \(F\) cuts the graph \(m=\beta(t)v^2+O(v^3)\), after the normalization of the linear direction. This \(\beta\) is the quadratic correction of the saturated triple of the CI. The [actual triple-defect calculation](sextic_pair_reduction.md#the-constant-direction-triple-and-its-actual-defects) identifies its pole divisor in the appropriate local frames with \(A=D_2\). The next normal line, given in the chart \((m/v,v)\) by \(m/v=\beta v\) to first order, projects to \(\mathcal O(7)\); the zero divisor of the projection is \(A\). Its degree is therefore \(7-a\), for \(a=\deg A\).

Blow up \(B\). Each old fiber meets \(B\) transversely as a curve in the first exceptional ruled surface and contributes its weight once to the second exceptional degree. The new horizontal section has degree \(7-s\) over \(B\), counted with its cycle multiplicity; the second exceptional degree is \(17s+10-7s\). Thus, writing \(V_2\) for the new vertical coefficient,
\[
10s+10=(7-s)(7-a)+5-V_2.
\]
For \(s=1\) this gives \(V_2=27-6a\) and \(a\le4\). For \(s=2\) it gives \(V_2=10-5a\) and \(a\le2\). The existing profile \(a\ge2\), including its axis and degree-three restrictions, then leaves a doubled endpoint for \(s=2\), and a doubled endpoint or a mixed degree-three or four divisor for \(s=1\). In particular the degree-five triple escape of the general constant-direction analysis is not available here.

## 2. The doubled-endpoint branches fail without a normal-carrier hypothesis

Reverse the coordinates if necessary so the actual defect is \(2p_0\), with \(m=u\). The unique admissible triple is \(u=\frac{3}{8t^2}v^2\bmod v^3\). This is the osculating triple of the cubic \(L=y^3-xw^2\): the coefficient of \(u\) in its expansion is \(-2t^5\), the coefficient of \(v^2\) is \(\frac34t^3\), and in the opposite affine chart \(L=0\) is exactly \(x-y^3=0\). Its correction therefore has the required pole bound. Uniqueness also follows from the absence of global sections of \(\mathcal O(2-7)\), as in the linked triple calculation.

If \(s=2\), the original quadratic symbol of \(G\) is a multiple of \(u^2\): a mixed \(uv\) term would yield a nonzero linear direction term after dividing by \(v^2\) on the first blow-up. Since the graphs of \(F\) and \(L\) differ in \(u\) by \(O(v^3)\), and \(\partial_uG=O(v^2)\) along them, their restrictions of \(G\) agree modulo \(v^5\). The order-nine restriction on \(F\) therefore gives order at least five on \(L\). A proper cubic–sextic cut has degree 18, smaller than \(5\deg C=20\), so \(L\) divides \(G\). But then the proper pair \((F,L)\) would have sole reduced support \(C\), impossible because \(3\cdot6=18\) is not divisible by four. The contradiction does not require any extra blow-ups after the second.

If \(s=1\), the original quadratic of \(G\) is divisible by \(u\), and the same comparison only gives order at least four on \(L\), because \(\partial_uG=O(v)\). If \(L\) divides \(G\) we are done as above. Otherwise use the finite normalization \([z:a^3:ab^2:b^3]\) from the weighted plane with weights \(3,1,1\) for \(z,a,b\). The lifted quartic is \(P=zb-a^4=0\); hence the pullback of \(G|_L\) is \(P^4R\), with \(R\) weighted degree two. The subring generated by \(z,a^3,ab^2,b^3\) has no monomials of \(b\)-exponent one. Writing \(R=\rho_0 a^2+\rho_1ab+\rho_2b^2\), the coefficient of \(b\) in \(P^4R\) is \(\rho_1a^{17}-4\rho_0za^{14}\), so \(R\) is a nonzero multiple of \(b^2\). This identifies the residual double line on the cubic, including its multiplicity.

A geometric contradiction uses the invariant weight-eight part \(G_8\) of \(G\), which still has order at least two along \(C\). Indeed \(b^2P^4\) has torus weight eight, with weights \(1/3,4/3,0\) for \(a,b,z\); restriction commutes with the torus grading. On the smooth quadric \(Q\) a sextic containing \(2C\) has residual class \((4,0)\), and its affine equation is
\[
(y-x^3)^2 R_Q(y),\qquad \deg R_Q\le 4
\]
on \(z=1,\ w=xy\). Its possible weights are \(6,9,12,15,18\); thus \(G_8=QH_4\) for a quartic \(H_4\). On the normalized cubic, \(Q=b^2P\), so \(H_4\) would descend from a nonzero multiple of \(P^3\). The latter has forbidden \(b\)-linear term \(3za^8b\). Thus the endpoint branch with \(s=1\) fails as well. This argument retains the nonnormal cubic and uses its actual conductor restriction rather than assuming away the singular line.

## 3. A repeated ruling and a forced singular point in the surviving mixed case

Now \(\theta\neq0\); rescale the intrinsic torus parameter so \(\theta=1\). For a degree-three actual defect the accepted mixed triple is
\[
D_2=p_0+p_\infty+[t=-2],\qquad
m=\beta(t)v^2\bmod v^3,\qquad
\beta(t)=\frac{3}{8t(t+2)}.
\]
This is the mixed constant-direction triple in the [fourth-extension calculation](../normal-geometry/intrinsic_fourth_extension.md#3-the-defective-type-has-a-nonzero-fourth-extension-class). The normalization here changes the parameter, not the fixed quadric. In the degree-four defect case below no particular formula for \(\beta\) is assumed.

Write the quadratic normal part of \(G\) as \(A_2(t)m^2+B_2(t)mv\), since \(m=0\) is the common direction, and let \(\Gamma(t)\) be the cubic coefficient of \(v^3\) at \(m=0\). Restriction to the graph of \(F\) must have order at least four, giving the rational identity
\[
\Gamma=-\beta B_2.
\]
On \(Q\), the actual identity \(m=(1-t/2)v\) gives
\[
G|_Q=v^2R_Q(y),\quad
R_Q(t^3)=(1-t/2)^2A_2(t)+(1-t/2)B_2(t).
\]
In particular \(R_Q(8)=0\). Differentiating the latter identity at \(t=2\) gives \(R_Q'(8)=-B_2(2)/24\). But \(m=0\) on the whole transverse slice of \(Q\) at \(t=2\), so its cubic coefficient at \(t=2\) is \(\Gamma(2)=R_Q'(8)\). If \(\beta\) is regular at \(2\), this yields
\[
\bigl(\beta(2)-1/24\bigr)B_2(2)=0.
\]
If \(\beta\) has a pole at \(2\), regularity of \(\Gamma\) also forces \(B_2(2)=0\). In degree three, \(\beta(2)=3/64\ne 1/24\); therefore **the residual ruling polynomial has a double root at \(y=8\)**. In degree four, a simple root at \(y=8\) can occur only on the locus \(\beta\) regular at \(2\) and \(\beta(2)=1/24\). This argument is geometric and local on the marked quadric, using the equality of the two evaluations of the actual cubic normal coefficient. It does not use any rank computation or assume a normal carrier.

There is a further consequence in **both** mixed defect degrees: \(F\) must be singular at \(t=2\), even on the simple-ruling locus of degree four. If \(F\) is smooth there, its solved normal graph on \(F\) has \(m=\widetilde\beta(t)v^2+O(v^3)\) with \(\widetilde\beta\) regular near the point. The marked quadric section on \(F\) is
\[
q|_F=v((t-2)/2+\widetilde\beta(t)v+O(v^2)).
\]
Its residual branch \(R\) is smooth and \(v\) is a parameter on it. Since the proper cut on this smooth carrier has sole support, \(G|_F\) is a unit times \(v^9\). On \(R\) it also equals \(v^2R_Q(y)\). Thus \(9=2+jr\), where \(1\le j\le4\) is the residual coefficient of the ruling \(\ell=(y=8)\). The order \(r=\operatorname{ord}_R(y-8)\) equals the local intersection of the \((5,3)\) residual divisor of \(F|_Q\) with \(\ell\) on \(Q\): the branch \(R\) is the same in the two local surfaces. The ruling is not shared by \(F,G\), so \(r\le3\). This cannot give \(jr=7\). In degree three this is a singular point away from the three poles. The argument neither assumes normality nor requires the residual ruling to be doubled.

### Reduced exceptional section test

Write the first restrictions on \(E\) as \(a(t)m\) and \(m(A_2(t)m+B_2(t)n)\) in adapted homogeneous direction coordinates; \(B_2\) is nonzero for the surviving next order one. Then
\[
\operatorname{Supp}\operatorname{div}(a)\subset
\operatorname{Supp}\operatorname{div}(B_2),\qquad
\deg\gcd(a,A_2,B_2)\le5.
\]
If \(a(t_0)=0\) and \(B_2(t_0)\ne0\), the second restriction has a root on that fiber away from the continuing section \(m=0\), but the fiber is not a component of the strict intersection. This would be an isolated point in the support of the intersection, since sole support puts the entire strict cycle in \(E\). Proper complete-intersection purity forbids it. At any common zero of order \(d\) the two strict equations lie in \((e,t_{\rm loc}^{d})\) at the generic point of the fiber, so the vertical multiplicity is at least \(d\). Sum the contributions using \(V_1=5\). These are tests on the same sextic source, not separate choices of first-normal roots.

### Degree three: the marked ruling cannot be quadruple

Write the common generic graph as \(m=\beta v^2+\gamma v^3+O(v^4)\). From the coefficient of \(v^4\) in \(G\) on the graph,
\[
\gamma=-\big(A_2\beta^2+[mv^2]G\cdot\beta+[v^4]G\big)/B_2 .
\]
At a simple pole of \(\beta\) away from the quadric-direction agreement and the residual rulings, \(B_2\) vanishes by \(\Gamma=-\beta B_2\). The nonvanishing residual polynomial and \((1-t/2)^2 A_2+(1-t/2)B_2=R_Q(t^3)\) force \(A_2\) to be a unit. The numerator therefore has pole order two without cancellation, and \(\gamma\) has pole order at least three. In a regular frame with uniformizer \(\delta\), the element \(\delta m-\delta\beta v^2\) then contributes the leading coefficient \(\delta\gamma\) in the third saturated layer. Thus \(D_3\) has coefficient at least two there. The established inequality \(D_2+2D_3\le 2T\) gives \(T\ge3\) at this point. This local proof also applies in the regular reversed frame at infinity, where the direction-agreement factor is a unit when the point is not on the agreement divisor.

If the marked ruling has multiplicity four, there is no other residual ruling. The three simple poles \(0,-2,\infty\) of \(D_2\) are all off that ruling and off the agreement point \(2\), and cost at least nine units of \(T\). On the ruling \(y=8\), the residual \(R_F\) has total intersection three, all supported at its three intersections with \(C\), because the actual pair has no other support. Write \(b_P\) for the first-symbol vanishing of \(F\) there. The sum of first quadric cut lengths over these three points is
\[
\sum_P (\Delta_1)_P=\sum_P b_P+1+4\cdot3.
\]
Here \(I(R_F,C)=b_P+\Theta_P\), since \(F|_Q\) has precisely one generic \(C\) factor and its restricted first normal symbol is the product of its scalar with the agreement factor. Only \(t=2\) contributes to \(\Theta\). Thus \(\sum_P T_P=(\sum b_P+5)/2\ge3\), by the forced singularity at \(2\) (or by integrality). These points are disjoint from the previous three. The required \(\deg T\ge12\) contradicts \(\deg T=11\) for \(L=\mathcal O(-7)\), as in the [sextic profile](sextic_pair_reduction.md#the-complete-necessary-divisor-profile). The marked ruling therefore has multiplicity two or three. This step requires neither normality nor the finite rank computation.

## 4. Bounded actual-equation screen and what remains

For the degree-three mixed divisor, a candidate \(G\) must obey
\[
G|_C=G_u|_C=G_v|_C=[v^2]G(t,m=0,v)=0,\qquad
8t(t+2)[v^3]G(t,0,v)+3[mv]G(t,m,v)=0.
\]
Derivatives can equivalently be taken after the change to \(m=u+v\). These are linear equations on the 84 homogeneous sextic coefficients. Direct coefficient elimination gives rank 79 over \(\mathbb Q\), and rank 82 on appending the five coefficient functionals of \(R_Q\). In particular the dimension-five space maps onto the dimension-three residual ruling space \((y-8)^2 k[y]_{\le 2}\); the last conclusion also uses the independently geometric double-root proof above. This is a screen for the second sextic alone, not for all transverse orders or an actual pencil. The exact replay is [verify_sextic_exceptional_triple.py](../../computations/verify_sextic_exceptional_triple.py). Its elimination specification is: for every monomial \(z^a x^b y^c w^d\) of degree six use the column \(2^d\) times its affine substitution
\[
 t^b(t^3+v)^c\bigl(t^4+m+(3t/2-1)v\bigr)^d.
\]
Retain powers of \(m,v\) of total degree at most three; extract the listed coefficient polynomials in \(t\). For the appended rows, substitute \(m=(1-t/2)v\), retain only \(v^2\), and take the coefficients at \(t^0,t^3,\ldots,t^{12}\). Integral row elimination can be done by replacing a row \(r\) by \(p_i r-r_i p\) when eliminating a nonzero coordinate \(i\), dividing each result by the gcd of its entries. The computation was also checked at 29 values of \(t\) modulo 1009 as a lower-rank certificate. There is no reliance on the matrix for the geometric exclusions.

Only the eight-step mixed histories with \(\deg D_2=3,4\) remain in this stratum. The nine-step history of two order-one generators is a different remaining branch if their first symbols are not constant multiples: since their generic common tangent line is shared, constant proportionality would allow replacement by an order-two mate, returning to this note. The existing [residual gcd bound](../../results/singleton_sextic_residual_gcd_ten.md) applies to all actual singleton pairs. It is automatic in this mixed constant-direction lane: the cofactor of \(G|_Q\) after removing one \(C\) still vanishes identically on \(C\), while the nonzero cofactor of \(F|_Q\) restricts there in degree 18. The degree-ten borderline is a different target for genuinely two-order-one pencils. No mixed-order proof above drops the vertical terms or transfers those terms unmodified to the coordinate-stratum flag model.

**Most direct next check:** apply the reduced-exceptional root restriction to the same candidate \(G\), then compare the marked ruling of multiplicity two or three, the extra singular point and the actual quadric-cut profile. For degree four, first distinguish the doubled-ruling locus from the locus \(\beta(2)=1/24\) instead of enumerating arbitrary defect partitions. The order data, line-bundle bounds, ruling restriction, and full conductor are different tests; passing any one of them alone gives no carrier or mate existence.
