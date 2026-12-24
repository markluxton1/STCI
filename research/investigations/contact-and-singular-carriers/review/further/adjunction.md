# Independent verification of normalized adjunction and repeated attachments

Checked 24 December 2026 against STCI `1132587e7c8522d30556664d9b88dfd2c5e3aec1`, in addition to the [earlier audit](audit.md). These arguments have different scheme hypotheses. Work over an algebraically closed field of characteristic zero throughout.

## Integral full exceptional cut

The [normalized adjunction proof](../../exceptional/strict_adjunction.md) checks through (17) and the local root test. The version with clarified (14) has SHA-256 `8ba2c7353391cca2aecf870c4d86ea4fe5c1e46aba2d8d82dda8e49300bf1c1e`.

* I checked the scope of R-0077 and R-0153. The entire exceptional cut of the individual strict transforms must be integral. Generic order at least two gives \(n\ge5e/4>e\), hence \(n\ge3\). Every factor contains the quartic by purity, and its exceptional form has positive fiber degree. The integral generic fiber precludes any further factors. The smaller strict surface is regular at the generic point of \(D\). On its finite normalization no divisor lies above a point, so the pulled-back strict mate cuts precisely \(n\Gamma\). This proves the required rational Cartier property. The general plane system on the resolution has surface image and is birational, so its general member computes the stated geometric genus.
* Intersection with \(K_X\) gives
  \[
  2g=2+a+\frac a{4e}(2de-d-9e+ec-B\Gamma)+\frac ebK_XV.
  \]
  This is (5) by (1). On the resolution exceptional orthogonality and adjunction on the Cartier curve \(\Gamma'\) give (6). The correction \(K_{\rm rel}\le0\) by minimality and the intersection matrix. In (7) every component is contracted by \(H\), so has negative square. A nonexceptional component over a simple root has \(EL=-1\) and \(L\cdot\pi^*\Gamma=e/n>0\). Since \(E-L\) dominates \(\pi^*\Gamma\) and is integral, \(L^2\le-2\). Elsewhere the weighted mapping degrees bound the possible contribution of curves of square minus one.
* For (8)–(10), finite duality identifies the dualizing module upstairs with the conductor times the dualizing generator downstairs. This uses the finite case of [Stacks 0BUK](https://stacks.math.columbia.edu/tag/0BUK) and [0BUL](https://stacks.math.columbia.edu/tag/0BUL), identifying the Hom module inside the common function field. Thus the rational form \(\eta\) has divisor \(-B\) on the normalization. On the smooth resolution, after the simple pole along \(\Gamma'\) is removed from \(\eta/t\), its coefficient has divisor \(-\pi^* B-Z+K_{\rm rel}\). The total is integral, and each rational summand has no \(\Gamma'\) component. Restrict its local Cartier components to the normalized branch and sum their orders by rational linearity. This is meaningful even at a singular point of \(\Gamma'\). The two Gorenstein curves have dualizing generators of orders \(-u_y\) and \(-u'_y\) by the same finite duality. Comparing the generic residues gives (9). Summation gives (8) since conductor lengths are twice the deltas and \((-K_{\rm rel}\cdot\Gamma')_p=K_YR_p\) by exceptional orthogonality. Applied at the generic point of a singular curve of the hypersurface, the one-dimensional conductor length includes the residue degrees. Projecting the Cartier divisor \(n\Gamma\) gives (10). The cusp cylinder in the proof indeed gives conductor exponent two with no multiplier root.
* The integral divisor \(Z\) dominates \(\pi^*V\), whose branch order is \(\operatorname{ord}_y P/n\). The ceiling in (11) is justified on each normalized branch separately. Riemann–Hurwitz gives the second equality there. The bracket in (12) equals \(2d(e-1)+e(c-r)-B\Gamma\). Its nonnegativity gives (14) before applying (7). In (15) one can discard every normal point since the local conductor term is zero there. For (17), expanding \(r=c-(c-r)\) and \(c=4a-7e-d\) leaves the term \(-3ad(e-1)/(4e)\). Using (1) gives coefficient \(3e(e-1)\) of \(c/b\) before subtracting the threshold.
* The quotient modulo \(t^n\) glues by injectivity of multiplication by \(G'\) on the graded pieces. At a repeated root its normal derivative along the fiber is intrinsic and of degree one. Under the independent-differentials hypothesis, take \(u=G',z=w\). On the critical section \(u,z\in(t^{n-1})\), so \(t-t_0\in(t^{n-1})\) and \(t\) has order \(k_p\). The product term has order at least \(2(n-1)k_p>nk_p\). The splitting argument gives \(A_{nk_p-1}\), without needing \(dt\) independent of both other differentials. The argument handles a singular \(D\) and a nonnormal \(S\) at the same point in the conductor formulas. The root test itself proves normality when its independence condition holds.

## Common-order pencil

The [repeated-attachment proof](../strict/repeated_attachments.md) checks for its full generic ordinary binary CI, equal degrees \(a\le4e\), \(e\ge2\), actual homogeneous equations and sole support. The version checked has SHA-256 `82b3d1ef30ce60a16b504242984e2e1b8d110ffb333fa16fea02c36b4534c4f3`.

At the specified attachments a change of lift modifies a normal derivative by zero or by a multiple of \(f(x,0)\) of order at least two. The absence of a joint double zero gives the stated open conditions on a general pencil member. An off-attachment zero of the derivative section exists on each repeated fiber and gives \(\alpha\mid w\) by the earlier local index argument. With \(X=A\), splitting the pair \(tX\) keeping \(y\) fixed gives \(j\ge\alpha+1\) since the critical section lies in \((y^\alpha)\). Normality ensures finite \(j\). On \(V\) the ratios \(t/y^\alpha\) and \(T'/y^j\) have orders \(m-1,-1\), respectively. Thus \(t^j/(T')^\alpha\) cuts \(jD\) with restriction order \(j(m-1)+\alpha\), giving the asserted \(k\) for the full scheme length. This computation needs no parametrization of \(D\). The integer reciprocal estimate and the extra rank from all derivative zeros give the claimed fiber bound. The odd parity check for \(e=2\) applies on simple fibers.

For a repeated horizontal component of multiplicity \(m\), the alternative of generic singularity of the entire pencil must be retained. Otherwise a fixed member can be chosen generically smooth along every component. At moving fibers avoiding the listed finite values, that member and \(z\) cut the reduced component. On its smooth surface the mate has divisor \(mnH_0\), so the ratio of multipliers gives the longitudinal parameter after division by \(z^m\). This yields \(A_{mn-1}\) and the required rank. This argument uses the full horizontal cycle and the hypothesis on the actual common-order restrictions.

### Scope of the uniform-cycle extension

The generic CI gives integral \(n\). For the broader final sentence, a nonreduced \(D\) can have an integral cycle \(n[D]\) with rational \(n\). The proof as written needs integral \(n\) for its reciprocal step. The following additional argument, proposed for independent checking, removes that numerical assumption.

For rational \(n\), each component multiplicity times \(n\) is integral. Hence \(Nm\) is integral at every attachment by additivity of intersection with the fiber. The local formula for \(k\) still holds since \(ND=W-w'E\) is Cartier. If \(0<N<2\), for \(e\ge3\) use \(n\ge16e/9\) to get
\[
 N(e-w'/2)-e\le (N/9-1)e+N^2/2\le2-7e/9<0.
\]
The extra \((e+1)(\alpha-1)\) still comes from the derivative zeros independently. For \(e=2\) the only degree is eight with integral \(n=6\).

For \(N\ge2\), at a simple-zero singularity put \(s=Nm-k=N-l\). This is a positive integer and \(ml\) is integral. The exact difference is
\[
 2(N/l-1-B)=N(l-1)(l-2)/l+(m-1)(N-1)(N-2).
\]
Only \(1<l<2\) needs a new estimate. Then \(m-1\ge(2-l)/(l-1)\) and \(N\ge l+1\). The function \((N-1)(N-2)/N\) increases for \(N\ge2\), so
\[
 (m-1)(N-1)(N-2)/N\ge (2-l)l/(l+1)\ge(2-l)(l-1)/l.
\]
This restores the claimed rank inequality. Transverse simple attachments force \(N\) integral, and the moving-fiber calculation uses only the integral exponent \(mn\).

[adjunction_checks.py](adjunction_checks.py) passed with \(3276\) formal rational substitutions and \(26741\) local targets, including \(3575\) instances of \(1<l<2\). These finite checks test identities and signs only.
