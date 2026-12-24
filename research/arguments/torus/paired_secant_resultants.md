# Quadric and paired-secant resultants of the same exceptional cycle

**Scope.** Over an algebraically closed field \(\Bbbk\) of characteristic zero, fix the smooth rational quartic
\[
 C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{[z:x:y:w]},\quad
 Q=xy-zw,\quad H=z^2y-x^3,\quad K=zy^2-x^2w.
\]
Let \(Z=V(F_a,G_b)\) be a proper homogeneous complete intersection of positive degrees whose **entire** reduced support is \(C\). Let \(m=ab/4\) be its generic transverse length, \(r,j\) the exact generic normal orders, and \(n=m-rj\). Write \(P=p_0+p_\infty\) for the endpoint divisor on \(C\). The comparison below refers to actual intersection cycles, not only common zero schemes of initial rows or a complete intersection on a limiting surface.

## The two surface cuts and their resultants

The [first blowup and exact slack identities](../residuals/blowup_residual_geometry.md#2-exact-slack-identities-and-what-makes-the-bounds-strict) give the strict-intersection Cohen–Macaulay curve \(W\) on \(X=\operatorname{Bl}_C\mathbf P^3\). Its cycle in the exceptional surface \(E=\mathbf P^1\times\mathbf P^1\), with projection \(\pi:E\to C\), has the form
\[
 [W]=B+\sum_p v_p[f_p],\qquad \pi_* B=n[C],\qquad V=\sum_p v_p[p].
\]
Here \(B\) is the horizontal effective cycle, \(f_p\) an exceptional fiber, and \(v_p\) its actual generic intersection multiplicity. Only the support of \(W\) is in \(E\); its scheme need not be contained in \(E\).

On the smooth quadric use the ruling of which \(C\) is a section. For the cubic \(K=0\) use its [normalization \(T=\mathbb F_1\)](../carriers/ruled_surface_degree_criterion.md#paired-secant-cubic-normalization-conductor-and-gauss-dual), with ruling
\[
 [Z_0:X_0]\longmapsto[Z_0:X_0:kX_0:k^2 Z_0].
\]
The reduced lifted curve \(\widehat C\) is given on this chart by \(X_0^2-kZ_0^2=0\), maps isomorphically to \(C\), and projects by \(\rho:[s:t]\mapsto[s^2:t^2]\). The normalized surface has hyperplane class \(H_T=e+2f\), with \(e^2=-1,ef=1,f^2=0\); \([\widehat C]=2e+2f\) and \(\widehat C^2=4\). On the quadric, \(C^2=6\) and \(C\) has unequal ruling degrees. Neither test surface can divide either generator under sole support: the other equation would cut a divisor supported only on \(C\) or \(\widehat C\), whose class is incompatible with a positive hyperplane multiple. This uses properness of the original pair and the finite normalization with reduced inverse support precisely \(\widehat C\).

In each test surface divide the restrictions of \(F,G\) by the canonical equation of its Cartier curve to powers \(r,j\) respectively. The divisions are regular: exact generic normal order implies membership in the corresponding ideal-sheaf power along the smooth curve, by the locally free successive quotients of its regular-embedding ideal filtration. The reduced support of the residual intersection is still contained in that Cartier curve. When the residual pair meets properly, write \(D_Q,D_K\) for the divisors of its local intersection lengths on \(C\), identifying \(\widehat C\cong C\).

The binary resultants in the two rulings, denoted \(R_Q,R_K\), have divisors \(D_Q,\rho_*D_K\). Indeed over a base DVR the residual sections on the projective ruling line have degrees \(d_1,d_2\ge0\) and finite proper intersection. Twist their Koszul sequence by \(d_1+d_2-1\): the left term \(\mathcal O(-1)\) is acyclic, and after pushforward the map on sections of the two middle summands to the right summand is the square Sylvester presentation of the finite intersection module (twisted by a line bundle). Its determinant valuation is the length; this also treats a constant row by the constant-power convention. If both degrees are zero there can be no common zero over a base point without a full common fiber, and the empty determinant is \(1\). Trivializing the ruled bundle on the base makes these local determinant divisors global. At a branch point pushforward of a length counts it unchanged, not twice; in the algebraically closed field all residue degrees are one. This is the same intersection-length mechanism as [Stacks, Tag 0B01](https://stacks.math.columbia.edu/tag/0B01), with the local determinant presentation supplied here.

## Comparing the actual intersection cycles before pushforward

Let \(\sigma_Q,\sigma_K\) be the sections of \(E\to C\) defined by the generic tangent directions of the two surfaces modulo the tangent of \(C\), extended across the endpoints. Write \(B[\sigma]=\pi_*(B\cdot\sigma)\), when \(\sigma\) is not a component of \(B\). Then the two comparisons are
\[
 \boxed{D_Q=V+B[\sigma_Q],\qquad
 D_K=V+B[\sigma_K]+(2m-rj)P.}\tag{1}
\]
Each formula is for a nonzero residual resultant, equivalently a proper residual intersection. Away from the marked endpoints the test surfaces are smooth along \(C\), and the test section is a component of \(B\) exactly when the divided restrictions have a common curve at the generic point of \(C\). Since the only possible residual common curve is the lifted \(C\), this tests properness globally. For \(Q\), at every point, and for \(K\) away from the endpoints, the blowup of the smooth test surface along its Cartier curve is an isomorphism. The divided restrictions are the restrictions of the strict surfaces on this lift. Their length is the intersection with the proper Cohen–Macaulay curve \(W\), computed on its cycle; each vertical fiber contributes \(v_p\) because the test surface meets \(E\) in a section. This proves (1) for the smooth test cut. The local length formula is the multiplicity associativity statement [Stacks, Tag 02QG](https://stacks.math.columbia.edu/tag/02QG).

### The endpoint correction on the normalized cubic

Near \(p_0\) write \(z=1\) and use regular coordinates \(x,h=H,q=Q\), so \(y=x^3+h\), \(w=x y-q\). On the normalization of \(K\) near the lifted endpoint take \((x,k)\) with \(\delta=k-x^2\). Then
\[
 h=x\delta,\qquad q=-k\delta,qquad I_C\mathcal O_T=\delta(x,k).
\]
The extra factor ideal here is not invertible, which prevents replacing the normalized cut by a smooth embedded test surface at the endpoint. To account for it deform the parametrization locally by
\[
 h=(x+\varepsilon a_0)\delta,\qquad q=-(k+\varepsilon b_0)\delta,
\]
with constants \(a_0,b_0\) and \(b_0\ne0\). Retain \(x\) and the reduced Cartier curve \(\delta=0\); divide the pulled back equations by \(\delta^r,\delta^j\) as before. Since the special residual intersection is finite near the endpoint, in the completed regular local ring \(\Bbbk[[\varepsilon,x,k]]\) the two divided equations and \(\varepsilon\) are a system of parameters. Their quotient is Cohen–Macaulay of dimension one, with \(\varepsilon\) a nonzerodivisor; it is finite over \(\Bbbk[[\varepsilon]]\) by completeness and the finite-dimensional special fiber. Hence it is finite flat over that DVR and the special length equals the generic total length (counted over the generic field).

On the generic fiber the preimage of the reduced curve lies in two disjoint loci, and there can be no other intersection support, by the original sole-support hypothesis:

- At \((x,k)=(-\varepsilon a_0,-\varepsilon b_0)\), \(\delta=-\varepsilon b_0-\varepsilon^2a_0^2\) is a unit, and the derivatives of \((h,q)\) with respect to \((x,k)\) are independent there. The map is a local smooth test surface transverse to \(C\), since the pullback of its two normal coordinates cuts a reduced point. Division by powers of \(\delta\) changes no length. The transverse cut thus contributes \(m\) by the Cohen–Macaulay parameter-length formula on \(Z\).
- On \(\delta=0\) the map is locally a smooth surface containing \(C\) on the generic fiber. Indeed \(x\) is retained and \((x+\varepsilon a_0,-x^2-\varepsilon b_0)\) never vanishes simultaneously there. The resulting test direction in the \((h,q)\) frame is precisely this ratio. In the blowup chart where \(x+\varepsilon a_0\ne0\), the lifted cut has equation \(q/h+(x^2+h/(x+\varepsilon a_0)+\varepsilon b_0)/(x+\varepsilon a_0)=0\), so it meets every exceptional fiber transversely; the other chart is analogous. The smooth-cut calculation contributes the vertical weight \(v_{p_0}\). For the horizontal part, choose a local equation \(b(x;h:q)\) of the effective Cartier divisor \(B\) in the product exceptional plane bundle, homogeneous of degree \(n\) in direction. Evaluate its polynomial representative at \((x+\varepsilon a_0,-x^2-\varepsilon b_0)\). At \(\varepsilon=0\),
  \[
  b(x;x,-x^2)=x^n b(x;1,-x).
  \]
  The second factor is nonzero as a germ because the extended cubic section is not a component of \(B\). The local zeros, counted with length in the generic completed neighborhood, therefore have total number \(n+B[\sigma_K]_{p_0}\): the one-equation quotient is again finite flat over the parameter DVR by the same nonzero-special-fiber and regular-sequence argument. No generic test point here coincides with the transverse point, which has \(\delta\ne0\). Thus the smooth local test formula accounts for precisely these horizontal and vertical lengths.

Adding the two contributions and specializing gives \(D_K(p_0)=v_{p_0}+B[\sigma_K]_{p_0}+m+n\). Reversal of coordinates gives the same formula at \(p_\infty\); hence the local extra coefficient at **each** endpoint is \(m+n=2m-rj\). It is not inferred solely from a total degree computation.

For comparison, expanding the two residual divisor classes on each smooth test surface gives the independent degree check
\[
 \deg D_Q=2ab-4(aj+br)+6rj,
 \qquad \deg D_K=3ab-4(aj+br)+4rj,
\]
whose difference is \(ab-2rj=2(2m-rj)\).

## Balanced directions and the power comparison

On the affine parameter line put \(u=t/s\) and use the normal frame
\[
 [U:W_0]=[h:uh+2q].
\]
With \(J=y^3-xw^2\), modulo the square of the curve ideal one has \(J=u^5(uh+2q)\). In the reversed chart \(h'=-J/w^3, q'=Q/w^2\), the corresponding linear frame is \((h',u^{-1}h'+2q')=-u^{-7}(uh+2q,h)\). Swapping the entries there gives the balanced product framing. Since \(K=h^2+u^3h+u^2q\) in the first chart, the extended test sections are
\[
 \sigma_Q=[s:t],\qquad \sigma_K=[s:-t].
\]
Assume \(n>0\) and that \(B=n\Gamma\) for one degree-\(d\) graph; in particular this holds if at least one normal order is one, since its first normal form has a single projective root over \(\Bbbk(C)\). Write \(\Gamma=[A:B_0]\) for a primitive pair of binary forms of degree \(d\ge0\). The horizontal contact divisors are \(\Theta_Q=\operatorname{div}(\phi_Q)\), \(\Theta_K=\operatorname{div}(\phi_K)\) for
\[
 \phi_Q=s B_0-t A,\qquad \phi_K=s B_0+t A,
\]
when nonzero. Their degree is \(d+1\). If one form is identically zero, the corresponding test section is the graph and its residual resultant is identically zero. Otherwise the contacts are disjoint off the endpoints. At a shared endpoint their minimum vanishing order is exactly one: for example at \(t=0\), \(B_0=0\) and \(A\ne0\), so the difference of the forms has simple zero there. Therefore the coefficientwise minimum of \(D_Q\) and \(D_K-(2m-rj)P\) is \(V\) off the endpoints, and equals \(V+n[p]\) at each shared contact endpoint. Recovery of vertical weights this way requires the contacts on \(C\), before projection.

On the secant base \([U_0:U_1]=[s^2:t^2]\) define \(\operatorname{Nm}(p_1)\) by the even binary product \(p_1(s,t)p_1(s,-t)\), expressed in \(U_0,U_1\) up to a scalar. Its divisor is \(\rho_*\operatorname{div}(p_1)\), including the unchanged multiplicities of endpoint roots (cf. [Stacks, Tag 02RS](https://stacks.math.columbia.edu/tag/02RS)). Thus for two nonzero residual resultants, subtracting their divisors cancels **all** vertical coefficients, even those over common singular points:
\[
 \boxed{\frac{R_K}{(U_0U_1)^{2m-rj}\operatorname{Nm}(R_Q)}
 \ \doteq\ \left(\frac{\operatorname{Nm}(\phi_K)}{\operatorname{Nm}(\phi_Q)}\right)^n .}\tag{2}
\]
Here \(\doteq\) denotes equality up to a nonzero scalar of rational functions on the base. A constant normal direction has constant norm quotient because reflection swaps its two contact divisors. A constant quotient is not a converse test for constant direction: e.g. even maps also give equal projected contacts. The two individual resultants retain information discarded by the quotient. See the [contact reconstruction](paired_contact_reconstruction.md) for the exact graph-recovery problem and the multiplicity-weighted ambiguity.

## The sextic eighth-power and parity tests

For a sole-support sextic pair in characteristic zero, the [order reduction](../carriers/sextic_pair_reduction.md#why-every-pair-is-generically-curvilinear) gives at least one order-one generator. Choose two general independent constant linear combinations of the pencil generators, so **both** have generic order one, without changing the CI scheme. Now \(m=9,n=8\) and the horizontal exceptional cycle is one graph of degree \(d\). The [sextic quadric restriction](../../results/sextic_single_spectral_quadric.md#limitations) is proper, hence \(\phi_Q\ne0\). Its length 30 yields
\[
 \deg V=30-8(d+1)=22-8d,\qquad 0\le d\le2.
\]
If \(R_K\ne0\), its degree is 64 and it has order at least 17 at both endpoints by (1). Removing the two weight-17 endpoint factors makes its divisor congruent pointwise modulo eight to \(\operatorname{div}\operatorname{Nm}(R_Q)\) by (2). If \(R_K=0\), then the graph is \(\sigma_K\) and \(d=1\), with \(\Theta_Q=P\); this alternative is not excluded by the test.

The [sextic saturated divisor profile](../carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric) already gives the actual first-cut length divisor \(D_Q=8\Theta_Q+2D_4\). Indeed the nonzero first normal class of the occupied quadric vanishes exactly on its contact divisor with the generic tangent graph. Comparing with (1) gives the pointwise identity \(V=2D_4\), not just equality of degrees. For a nonzero secant resultant,
\[
 D_K-17P=8\Theta_K+2D_4.
\]
Thus the adjusted secant resultant is a square up to scalar as well as passing the eighth-power comparison. These are necessary constraints only; the unrestricted sextic singleton remains open. For several horizontal components equation (1) still compares their weighted Cartier intersections, but the single power in (2) need not apply. For several reduced supports additional strict curves and branches can contribute, so the endpoint correction as written here is not an arrangement formula.
