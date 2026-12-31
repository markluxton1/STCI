# When the relative base points force a projected residual divisor

30 December 2026 · Research note · characteristic zero

## Conclusion and scope

There is an exact, valuation-by-valuation base-point budget for the proposed projected divisor. It includes the whole cluster of infinitely near intersections, not only the degree of the projected cycle or the common first symbols. A strict excess over the diagonal and exceptional budget at any valuation forces an additional projected divisor.

There is, however, no unconditional theorem of the proposed form for arbitrary proper homogeneous pairs containing \(C\). There are actual pairs in arbitrarily high degrees and multiplicities whose entire strict intersection on the joining-line bundle is supported on the separated quartic, with the lost degree lying on an original axis. Even excluding axis components and quadric factors of the two displayed equations does not force a projected divisor outside the diagonal: residual curves on the quadric can exhaust the difference.

A further issue is invisible joining-line fibers, for which we give an exact zero-dimensional coefficient scheme and a relative cohomological identification. This completes the detection of residual support in the model, but does not prove its universal positivity for characteristic-zero singleton candidates.

## 1. Literature and project baseline

The established inputs are the surface blowup intersection formula (Noether's formula), the binary resultant as a determinant of the relative Koszul/Sylvester complex (Eisenbud–Schreyer, [Resultants and Chow forms via Exterior Syzygies](https://arxiv.org/abs/math/0111040), Proposition 1.3 and Theorem 1.4 for the Chow complex), and the Cartier intersection length formula ([Stacks 0B01](https://stacks.math.columbia.edu/tag/0B01)). The project already retains exact relative Sylvester modules, exceptional-support removal, and multiplication maps in [chow_endpoint_spectral_module_and_cores.md](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/chow_endpoint_spectral_module_and_cores.md), and the actual homogeneous multiplication blocks in [chow_bundle_maps.md](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/equations/chow_bundle_maps.md). Our previous notes give the order-three collision equation and the joint residual degree/contact bounds.

For the unrestricted problem, Djaljapayan, [Smooth rational quartics and set-theoretic complete intersections, Theorem 1.1](https://arxiv.org/abs/2612.26121), proves that in characteristic zero both degrees of a hypothetical STCI pair must be at least five. Neither that result nor the above relative theory establishes the proposed uniform exclusion. The present note uses existing theory to identify the precise remaining valuation comparison and the information lost when projecting.

## 2. Retain the actual strict pair and its projections

Let \(A=V(x_2,x_3)\), \(B=V(x_0,x_1)\), \(Q=V(q)\), \(q=x_0x_3-x_1x_2\). On \(X=\operatorname{Bl}_{A\sqcup B}\mathbf P^3\), use \(p:X\to S=\mathbf P^1_u\times\mathbf P^1_v\), \(H=L_u+E_B=L_v+E_A\), as before. Then \(\widetilde Q=p^{-1}\Delta\), where \(\Delta\) is the diagonal.

For a proper pair of degrees \(a,b\), let the axis orders be \(r_A,r_B,s_A,s_B\). Their proper strict intersection \(Z'\) has equations of classes \(D_F=aH-r_AE_A-r_BE_B\) and \(D_G=bH-s_AE_A-s_BE_B\). Put \(f=a-r_A-r_B\), \(g=b-s_A-s_B\); these are nonnegative since they are the degrees on a generic joining fiber. Write

$$
 [Z']=m[\widetilde C]+\widetilde R_Q+\widetilde R^\circ+\Xi_A+\Xi_B.
$$

Here \(\widetilde R_Q\) is the strict residual cycle lying in \(Q\), excluding the axes, \(\widetilde R^\circ\) is the residual cycle off \(Q\), and \(\Xi_A,\Xi_B\) are the components in the exceptional sections. Put \(z=L_u\cdot\widetilde R_Q=L_v\cdot\widetilde R_Q\). The projected divisor decomposes as

$$
 D_{\mathrm{tot}}=p_*[Z']
 =\underbrace{(m+z)\Delta+p_*\Xi_A+p_*\Xi_B}_{D_{\mathrm{rem}}}
  + D_{\mathrm{surv}},\quad D_{\mathrm{surv}}=p_*\widetilde R^\circ.
 \tag{1}
$$

As usual a curve mapping to a point contributes zero to the pushforward one-cycle. When \(f+g>0\), the binary resultant of the strict pair is nonzero with divisor \(D_{\mathrm{tot}}\), with convention that a fiber-degree-zero form contributes its \(g\)th or \(f\)th power, respectively. When \(f=g=0\) the projected intersection divisor is zero; no binary resultant detects common entire fibers in that case. The proof of the divisor statement is local over the DVR at the generic point of each base curve, by the same length calculation as below.

The distinctions in (1) are essential. Subtracting the entire diagonal removes more than the marked cycle when \(z>0\). The original axis multiplicities are not encoded in the strict cycle alone: the previous blowup calculation gives
$$
 \mu_A=r_As_A+\deg(\Xi_A\to A),\qquad
 \mu_B=r_Bs_B+\deg(\Xi_B\to B).
 \tag{2}
$$
The degrees in (2) include cycle weights and omit contracted curves over points.

## 3. An exact base-point budget on every trait

Take a DVR \(V\) with valuation \(\nu\), along a trait of the base whose generic point lies outside the resultant divisor. This includes divisorial valuations of the base's function field centered at points and on further blowups. Trivialize the relative line bundles and the projective line bundle over \(V\). Let \(\alpha,\beta\) be the orders of the coefficient ideals of the two strict equations, respectively: the minimum of the orders of their binary coefficients. Factor the corresponding powers of the uniformizer from each equation, obtaining primitive binary forms \(F_0,G_0\).

Their generic resultant is nonzero, they do not vanish identically on the closed fiber, and they have no common component on the smooth relative \(\mathbf P^1_V\). Their proper intersection has finite length on the closed fiber. Let \(b_\nu\) be that length, including residue-field degrees. Then

$$
 \boxed{\nu(D_{\mathrm{tot}})=g\alpha+f\beta+b_\nu.}\tag{3}
$$

The first two terms follow from the bidegrees \((g,f)\) of the resultant as a function of its two sets of coefficients. The remaining term is the resultant length of the primitive pair: the relative Sylvester presentation (Koszul twist \(f+g-1\)) gives a square matrix with finite-length cokernel over the DVR. Its determinant order equals that length. The underlying intersection is finite (the primitive special fiber has no whole line), and twisting by an invertible sheaf does not change length. Alternatively, choose a fiber coordinate whose infinity avoids the roots of one primitive form and use the monogenic multiplication determinant locally. If one relative degree is zero, its primitive coefficient is a unit, and \(b_\nu=0\) as required. We exclude the case of both degrees zero from the resultant formulation.

Resolving the primitive common base points on this regular surface expresses \(b_\nu\) as the sum of the products of successive multiplicities of the two curves, including all common infinitely near points and residue degrees, by the local blowup intersection formula. This is precisely the full relative base-point geometry on the trait, without any assumption of simple roots or transversal intersection.

Combining (1) and (3) gives the exact surplus

$$
 \boxed{\nu(D_{\mathrm{surv}})
 =g\alpha+f\beta+b_\nu-\nu(D_{\mathrm{rem}}).}\tag{4}
$$

Thus if the left-hand cluster cost exceeds the removed-divisor budget for even one valuation, an additional divisor must survive. Conversely, all those costs equal the removed-divisor budgets if the remainder vanishes. Divisorial valuations of \(S\) itself already detect a nonzero effective remainder; higher valuations refine the mechanism and give tests at the attachment points.

For example, under the singleton hypothesis and when neither surface contains either axis, the full pullback is proper, \(f=a,g=b,z=0\) and the exceptional components are the two fibers over \(p_0,p_\infty\) with multiplicity \(3m\) each. On the base this gives

$$
 D_{\mathrm{rem}}=m\Delta+3mV(u=0)+3mV(v=\infty).
$$

This is the budget that the *same* pair must satisfy on every trait. It does not follow from the orders of the coefficient ideals or the special base cycles alone. The unresolved STCI-specific step is to force strict excess in (4), or to show that a different kind of residual survives. The calculation is an exact test rather than a positive lower bound on the excess.

## 4. Axis-loss control: the strict scheme can be supported entirely on the quartic

This is a uniform counterexample to requiring a projected remainder for all proper pairs containing the marked quartic.

On the joining-line bundle write the original points as

$$
 [x_0:x_1:x_2:x_3]=[s\lambda:t\lambda:S\mu:T\mu].
$$

The familiar two equations \(q=x_0x_3-x_1x_2\), \(c=x_0^2x_2-x_1^3\) pull back as

$$
 q=\lambda\mu(sT-tS),\qquad
 c=\lambda^2(s^2S\mu-t^3\lambda).
$$

After removal of their axis factors the strict equations are

$$
 \delta=sT-tS,\qquad c'=s^2S\mu-t^3\lambda.
$$

On \(\Delta\), identify \([S:T]=[s:t]\); then \(c'=s^3\mu-t^3\lambda\). Its coefficients have no common zero on the diagonal. It defines exactly one section, namely the separated quartic \(\widetilde C\). Consequently the strict intersection of the powers \((q^k,c^\ell)\) for arbitrary positive \(k,\ell\) is the complete intersection \((\delta^k,(c')^\ell)\) supported entirely on \(\widetilde C\), with length \(m=k\ell\) transversely at the generic point. There are **no** other strict components, not even exceptional curves or contracted joining lines. The projected strict divisor is \(k\ell\Delta\).

Downstairs the cycle is exactly

$$
 [V(q^k,c^\ell)]=k\ell[C]+2k\ell[B].
$$

Indeed on \(Q\simeq\mathbf P^1\times\mathbf P^1\) the divisor of \(c\) is \(C+2B\). This also follows from (2): the axis orders at \(B\) are \(k,2\ell\) and there is no exceptional component of the strict intersection. The residual degree \(2k\ell\) was lost in the strict-transform operation before the projection, not in a missing divisor over a general base point.

This is not merely a low-degree example. For \(k=3n,\ell=2n\), replace the generators by

$$
 F=q^{3n}+c^{2n},\qquad G=q^{3n}+\eta c^{2n},\quad
 \eta\ne0,1.
$$

They give the same proper ideal in degree \(6n\) on both sides, neither displayed equation divisible by \(q\), for arbitrarily large \(n\). Their strict transform can now include exceptional curves, because the individual axis orders of the generators changed; after removing those actual curves it has the same single diagonal contribution. The example does not assert that this pair is minimal in the problem's support sense.

The geometry is why one cannot demand a surviving projected component in arbitrary degrees even with full *strict* base scheme data. One must also retain the original axis multiplicities in (2).

## 5. Diagonal-loss control without axis components

Let \(U\) be a degree-\(a\) surface containing \(C\) whose restriction to \(Q\) is \(C+D\) with \(D\) an effective divisor of class \((a-1,a-3)\), not containing \(C\) or either axis (take \(a\ge3\)). Such a restriction exists by basepoint freeness of the indicated system, and lifts because \(H^1(\mathbf P^3,\mathcal O(a-2))=0\).

Choose \(b=2n\ge a\) and a form \(L\) of degree \(b-a\), not divisible by \(q\) and not identically zero on either axis. The pair

$$
 F=U,\qquad G=UL+q^n
$$

has proper ideal \((U,q^n)\). Neither displayed equation contains \(Q\), and neither axis is a component of their intersection. Their cycle is \(n[C]+n[D]\), with residual support entirely on \(Q\). Thus **after removing the entire diagonal and exceptional terms, there is no remaining projected divisor**, although the residual degree is \(n(2a-4)>0\). This control is uniform in the allowed \(a,n\). It warns against removing the entire diagonal rather than its known coefficient \(m\) if the aim is to detect all residual curves.

## 6. Full relative geometry also detects the missing joining-line fibers

A projected divisor only counts curves with one-dimensional image. A joining line contained in the pair maps to a point of \(S\). We can recover its coefficient scheme exactly, directly from the two strict equations in arbitrary relative degrees.

Let \(J\subset\mathcal O_S\) be the ideal generated locally by every coefficient of both strict fiber polynomials, and \(T=V(J)\). The definition is intrinsic: \(J\) is the image of the dual of the vector of sections of \(p_*\mathcal O_X(D_F)\oplus p_*\mathcal O_X(D_G)\). At a closed point of \(S\), both fiber equations vanish identically exactly when its whole joining line lies in \(Z'\). Thus \(T\) is finite, since a positive-dimensional family of whole fibers would give a common surface. This uses properness of the strict intersection and includes relative degrees zero.

There is an exact canonical identification

$$
 \boxed{ R^1p_*\mathcal O_{Z'}(-2H)
 \simeq R^1p_*\mathcal O_X(-2H)\otimes\mathcal O_T.}\tag{5}
$$

To prove it, twist the strict Koszul resolution by \(-2H\). Its three locally free terms have fiber degrees \(-2-f-g,-2-f/-2-g,-2\), respectively. Push forward along \(p\). All ordinary pushforwards of these terms vanish, and there are no direct images in degrees greater than one. In particular the required first higher direct image is the cokernel of
$$
 R^1p_*\big(\mathcal O_X(-2H-D_F)\oplus
                  \mathcal O_X(-2H-D_G)\big)
 \longrightarrow R^1p_*\mathcal O_X(-2H).
$$
Relative Serre duality on the projective line identifies the source with the dual of \(p_*\mathcal O_X(D_F)\oplus p_*\mathcal O_X(D_G)\) tensored with the indicated target line bundle. The map is dual to the two sections, so its image is \(J\) times that line bundle. This proves (5); on the joining-line bundle the line bundle is \(\mathcal O_S(-1,-1)\). It can also be verified on trivializations by the two-chart Laurent-monomial pairing of \(H^1(\mathcal O(-2-f))\) with \(H^0(\mathcal O(f))\).

Formula (5) gives scheme information, not just a set of corank-jump points. At \(s\in T\) the generic intersection length \(\mu_s\) along the joining line satisfies
$$
 \mu_s\ge \ell(\mathcal O_{T,s}).
$$
Indeed in the two-dimensional regular local ring at the generic point of that line, the ideal of the actual two equations is contained in the extension of their coefficient ideal. The coefficient-ideal quotient has length \(\ell(\mathcal O_{T,s})\) after extension of residue field to the function field of the line. Taking the quotient by fewer constraints cannot decrease length. Equality is not asserted.

If \(f+g>0\), any point of \(T\) lies in the resultant divisor. A point outside the support of \(D_{\mathrm{rem}}\) therefore forces a projected survivor; if it lies on the removed divisor, it may be invisible in the remaining divisor despite its full fiber. For both relative degrees zero even this implication need not hold.

Thus the exact residual criterion is the vanishing of all four of the following:
- original residual-axis multiplicities \(\mu_A,\mu_B\);
- diagonal surplus \(z\) beyond \(m\);
- off-diagonal projected divisor \(D_{\mathrm{surv}}\);
- the whole-fiber coefficient scheme \(T\) (including points on \(\Delta\)).

Necessity follows from the cycle decomposition. For sufficiency, any other residual component has either a one-dimensional projected image or is a whole joining fiber; the former contributes positively to a projected divisor, the latter to \(T\). The only curves removed altogether by the original blowup are the two original axes.

## 7. Refine the previous endpoint contact budget

Let \(T_{\mathrm{off}}=T\setminus\Delta\), the finite subscheme supported on off-diagonal base points. The corresponding joining lines are off \(Q\). On each such line both base maps are constant, so it contributes no off-diagonal comparison charge \(T_0,T_\infty\) (branches through the endpoints are contained in the respective special longitudinal plane).

Subtract the entire cycle of these lines from \(R^\circ\), obtaining an effective residual cycle of degree \(d_{\mathrm{mov}}\) with the same projection degrees \(d_u,d_v\) and the same counted off-diagonal branch charges and axis surpluses \(U_0,U_\infty\). Its degree satisfies
$$
 d_{\mathrm{mov}}\le d-\ell(T_{\mathrm{off}}).
$$
Apply the previous joint budget to it. This yields the new combined bound
$$
 \boxed{\begin{aligned}
 3T_0+T_\infty+U_0+\ell(T_{\mathrm{off}})&\le d,\\
 T_0+3T_\infty+U_\infty+\ell(T_{\mathrm{off}})&\le d.
 \end{aligned}}\tag{6}
$$
Likewise \(\max\{d_u,d_v\}+\ell(T_{\mathrm{off}})\le d\). The scheme measuring whole joining fibers and the moving projected residual share the same global residual degree. The off-diagonal comparison points of the earlier local graph are different from points of \(T_{\mathrm{off}}\) on the base; the notation and proof distinguish them.

## 8. Varying the axes clarifies what can and cannot disappear

As a geometric alternative to the higher direct image, choose two distinct pairs of disjoint axes from the same ruling on the distinguished quadric, whose union contains at least three distinct lines in that ruling. Use the same original equations for both projections. In each case the preimage of the diagonal is the strict distinguished quadric. Any off-quadric residual curve is contracted by such a projection only if it is one of its joining lines. A line contracted by both projections would meet at least three distinct lines on \(Q\). By degree two of \(Q\) it would be contained in \(Q\), a contradiction.

Hence an off-quadric residual component must survive in at least one of the two projected divisors. This includes arbitrary cycle multiplicities; the curve cannot itself be an original axis because all these axes lie on \(Q\). It is an exact family-level detector for off-quadric residual support. It does not force the existence of such support. Residual components contained in \(Q\) still project to the diagonal or a point in these models. If one subtracts only the marked diagonal multiplicity, rather than all diagonal contributions, using two disjoint pairs in each ruling (four projections) detects every residual curve, including those lying in \(Q\): a residual ruling line is detected by a pair of axes in its own ruling not containing it, and any other curve in \(Q\) has nonconstant projection in at least one of the rulings. This removes the particular blind spots of the fixed-axis projection without asserting positivity.

## 9. What remains genuinely unresolved

The full relative base-point geometry now gives:
- an exact divisorial surplus test (4) at every trait, including all infinitely near intersections;
- an exact coefficient scheme (5) for missing whole fibers;
- a quantitative joint residual degree bound (6) for both types of geometry.

But the projected divisor alone, even enhanced by the entire strict base scheme, cannot always be forced to have a surviving component. The actual homogeneous controls above exhaust the diagonal or move the residual degree onto the removed axes. Neither is a counterexample to STCI nonexistence: they have genuine residual degree. To settle the unrestricted problem, one must show that when all four residual detectors are assumed to vanish, the actual homogeneous equations cannot meet all the joint valuation budgets. No such uniform positive-excess theorem is obtained here. In particular, no claim is made that generic-fiber base-point interpolation, abstract complete-intersection support on the separated bundle, or the resultant determinant by itself settles this remaining descent/existence gap.
