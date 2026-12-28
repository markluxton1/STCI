# Arbitrary attachments on simple common fibers

Provisional proof for independent review, 24 December 2026. Same notation, field and actual-pair hypotheses as [vertical_rank.md](vertical_rank.md). We remove distinctness entirely from the simple vertical fibers. In particular, **if the generic normal initial ideal is a binary CI, the horizontal divisor is reduced and the equal degree satisfies \(a\le4e\), a common multiplier zero of order at least two is necessary**. This includes arbitrary ramification and singularities of the horizontal divisor. No Du Val assumption is used.

If repeated common fibers are also present, the argument still applies in combination with [repeated_vertical_rank.md](repeated_vertical_rank.md) provided the hypotheses of that note hold on the repeated fibers alone. The new ingredient is an estimate for the negative index at an attachment of any multiplicity. A small loss is allowed there. It can be charged to the discriminant of the horizontal equation.

## The local estimate

On a normal surface member near a simple fiber \(V\) we have
\[
 \operatorname{div}(z)=D+V,\qquad W=nD+wV,
\]
where \(z\) is the equation of the smooth exceptional surface. Set \(N=n-w\). Then \(ND\) is Cartier and has degree \(e+w>0\) on \(V\). In particular \(N>0\), since an effective Cartier divisor with no component on \(V\) has nonnegative degree there. At each attachment \(P\in D\cap V\) let
\[
 m=\operatorname{length}_P(D\cap V),\qquad
 k=\operatorname{ord}_P((\mathrm{eq}\,ND)|_V).
\]
The length is computed on the smooth exceptional surface. We have \(\sum m=e\), \(\sum k=e+w\). Write \(\nu\) for the negative Milnor index at the point, zero at a smooth point.

**Local claim.** We have \(k\ge m\) and
\[
 \nu\ge m(N-1)-\frac N2(k-m)-\frac N2(m-1). \tag{6}
\]
When \(m=1\) this is the transverse product calculation of [vertical_rank.md](vertical_rank.md). At a smooth point \(k=Nm\) by restriction, and (6) is immediate. Thus assume \(m\ge2\) and the surface is singular. Then \(N\ge2\), since \(V\) is smooth and a Cartier equation of \(V\) would make the local surface regular.

Choose analytic coordinates \(T,x,y\) in the ambient threefold at \(P\) with \(V=(x,y)\), \(T\) its parameter. For the surface equation \(f\), choose the coordinates so that
\[
 f\equiv T^r x\pmod{(x,y)^2},\qquad r\ge1.
\]
This uses the saturated normal linear form over the parameter DVR. The determinant of \(df,dz\) in the conormals of \(V\) has order \(m\), since in coordinates with \(z=0\) exceptional and \(V\) given by one more coordinate, the restriction of \(f\) to the exceptional surface is that coordinate times an equation of \(D\). Therefore \(r\le m\), and the free linear coefficient of \(z\) along \(y\) has order \(m-r\).

Let \(g\) be a local equation on the surface of \(NV\), lifted to the threefold. Such a \(g\) is provided by \(z^N/(\mathrm{eq}\,ND)\). Its generic normal derivative is proportional to that of \(f\) since \(N>1\), so \(g_y|_V=0\). Put
\[
 R=\mathbf C\{T\},\qquad
 \mathcal A=\mathbf C\{T,x,y\}/(f,g).
\]
This is a finite free \(R\)-algebra of rank \(N\) supported on \(V\), generically the truncated polynomial algebra on \(y\). Its relative socle, the annihilator of \((x,y)\), is a saturated line. Write \(\tau\) for the colength of \(R y^{N-1}\) in that line. The local power–socle formula gives
\[
 \operatorname{ord}_P((y^N/g)|_V)=r+\tau,\qquad
 k=N(m-r)+r+\tau. \tag{7}
\]
For the second equality divide \(z^N\) by \(g\), then restrict at the generic point of \(V\) and compare ordinary leading powers of \(z,y\). The first equality is the local statement of the [power–socle theorem](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/normal_index_socle_and_torsion.md#2026-10-14-generalization-normal-index-socle-theorem). Equivalently the determinant for the inclusion \((f,g)\subset(x,y)\) generates the relative socle, as can be checked on the special complete-intersection fiber. The determinant for \((f,y^N)\subset(x,y)\) reduces in \(\mathcal A\) to \(T^r y^{N-1}\), with all higher terms zero because \((x,y)^N=0\) generically and \(\mathcal A\) is free. Comparing determinants by the intermediate inclusion \((f,y^N)\subset(f,g)\) gives precisely the first equality.

In particular \(k-m=(N-1)(m-r)+\tau\ge0\). The right hand side of (6) equals
\[
 r(N-1)-\frac N2(\tau+r-1)+(m-r)(N-1-N^2/2).
\]
For \(r=1,m\ge2\) this is at most \(-(N-2)^2/2\). For \(r\ge2\) it suffices to prove
\[
 \nu\ge r(N-1)-\frac N2(\tau+r-1). \tag{8}
\]

### Slicing the top defect

We will use
\[
 \tau=\operatorname{length}
 \frac{\mathbf C\{T,x\}}{(f(T,x,0)/x,\ g(T,x,0)/x)}
 \ \ge\ \beta:=\min\{r,\operatorname{ord}_T g_x|_V\}. \tag{9}
\]
To see this let \(M\) be multiplication by \(y\) on the free algebra. Its generic rank is \(N-1\). The torsion length of its cokernel is the minimal valuation of the entries of \(\operatorname{adj}(M)\), which equals \(\pm M^{N-1}\) by the nilpotent characteristic polynomial. The image of the latter is \(R y^{N-1}\), with saturation the socle, giving torsion length \(\tau\). Setting \(y=0\), the torsion is exactly the summand generated by \(x\), identified with the indicated quotient by cancelling \(x\). Its ideal lies in \((x,T^\beta)\), explaining the inequality. Equality implies the ideal is \((x,T^\beta)\).

Perturb locally to \(f+\epsilon g\). The gradient along \(V\) splits off \(r-\beta\) simple zeros away from the origin for sufficiently small generic \(\epsilon\). Indeed the first coefficient is \(T^r+\epsilon g_x|_V\). At each such point \(g\) is a normal coordinate and the surface germ is \(A_{N-1}\). In coordinates \((T,g,y)\) its restriction to \(g=0\) is \(y^N\) times a unit by the unchanged complete intersection. The remaining coefficient of \(g\) has simple root on \(V\), giving the required analytic coordinates. The Milnor-ball argument of [strict_rank.md](strict_rank.md) yields
\[
 \nu\ge(r-\beta)(N-1).
\]
This implies (8) for \(\tau\le r-1\) since \(\beta\le\tau\), and the difference using \(\tau\) in place of \(\beta\) is \(N(r-1-\tau)/2+\tau\). For \(\tau\ge r+1\) the target is negative. For \(\tau=r>\beta\) even one split point suffices since the target is \(N/2-r\).

### The remaining double plane

It remains to prove \(\nu\ge N/2-r\) when \(\tau=r=\beta\), \(r\ge2\). In (9) the ideal is \((x,T^r)\), so a small general perturbation \(f+\epsilon g\) has nonzero \(x^2\) coefficient. This perturbation keeps the order \(r\), the free direction \(y\), and the complete intersection. The singular point at the origin remains isolated by upper semicontinuity of local fiber dimension for the gradient equations. Its negative index is at most the original by inclusion of its local Milnor ball in the original one. Replace \(f\) by this perturbation.

Prepare in \(x\) and complete the square, writing the surface as
\[
 U^2=\Delta(T,y),\qquad U=x+c(T,y)/2 .
\]
At \(y=0\) the prepared polynomial is \(x(x+c(T,0))\), with \(\operatorname{ord}_T c(T,0)=r\). In particular \(\Delta(T,0)\) has order \(2r\). Take the remainder of \(g\) in the form \(B(T,y)+A(T,y)U\). At \(y=0\) this is \(A(T,0)x\) since \(g\) vanishes on \(V\). In (9) the ideal now reads \((x+c(T,0),A(T,0))\) so \(A(T,0)\) has order \(r\). Consequently \(B(T,0)\) has order \(2r\). The sign in \(B(T,0)=-A(T,0)c(T,0)/2\) does not affect the calculation.

The norm \(B^2-A^2\Delta\) is a unit times \(y^N\), since its zero set on the base is \(y=0\) and the determinant of multiplication by \(g\) there has order \(N\) by the length of the quotient over the generic point of that line. Absorb the unit by scaling \(g\) by an analytic unit pulled back from the base. We obtain
\[
 (B+y^{N/2})(B-y^{N/2})=A^2\Delta . \tag{10}
\]
Here and below take Puiseux series in \(y\), allowing half-integral powers. The curve \(\Delta=0\) is reduced since the surface singularity is isolated.

### A discriminant estimate

Denote the two factors on the left of (10) by \(X,Y\), and put \(p=N/2\). Use the valuation \(v(y)=1\). Each of \(X,Y,\Delta\) has \(2r\) roots in \(T\) specializing to zero, counted with multiplicity by Weierstrass preparation. Write \(\phi_i\) for the distinct roots of \(\Delta\). We claim
\[
 \sum_{i\ne j} v(\phi_i-\phi_j)\ \ge\ pr . \tag{11}
\]
For a positive rational depth \(\lambda\), let
\[
 U_i(\lambda)=\sum_{x\text{ root of }X}\min\{\lambda,v(\phi_i-x)\},
\]
with multiplicities and \(v(0)=+\infty\). This is the Gauss valuation of \(X\) at \(T=\phi_i+y^\lambda Z\), since the preparation unit has valuation zero there. The same valuation for \(Y\) agrees while \(U_i<p\), because \(X-Y=2y^p\). The function extends continuously to all real depths. It is strictly increasing up to value \(p\), which it reaches since \(\phi_i\) is a root of one of \(X,Y\) and the other factor has valuation exactly \(p\) at it.

For \(0<s<p\) take the unique depth \(\lambda_i\) with \(U_i(\lambda_i)=s\). Ignore the finitely many values where a contact is exactly at a chosen depth. Form the balls \(v(T-\phi_i)>\lambda_i\). These are disjoint or equal. Indeed a center in another ball gives the same truncated valuations at that depth and hence the same depth by uniqueness. In each such ball let \(d_0\) be the number of roots of \(\Delta\), and let \(h\) be the number of roots of \(X\). Then \(h>0\) and there are exactly \(h\) roots of \(Y\) there too, by equality of the slopes of the two truncated valuation functions. Equation (10) implies \(d_0\) is even, so \(d_0\ge2\). Also \(\sum d_0=2r\) and \(\sum h\le2r\).

For each center count the other roots of \(\Delta\) at contact greater than \(\lambda\) and integrate in \(\lambda\). The resulting sum over centers is the left side of (11). Retain only depths with \(U_i<p\) and change variables to \(s=U_i(\lambda)\), which has derivative \(h\) there outside breakpoints. The retained integral is at least
\[
 \int_0^p\sum_{\text{balls}}\frac{d_0(d_0-1)}h\,ds
 \ \ge\ \int_0^p\frac12\frac{(2r)^2}{2r}\,ds=pr
\]
by Cauchy, proving (11).

The discriminant on the left of (11) has order \(I(\Delta,\Delta_T)=\mu(\Delta)+2r-1\). Indeed on each parameterized branch of the polar \(\Delta_T\), differentiate \(\Delta\) and use the vanishing of \(\Delta_T\) to get \(I(\Delta,\Delta_T)=I(\Delta_y,\Delta_T)+I(y,\Delta_T)\), summing with multiplicity. No polar component lies in \(y=0\) or in the reduced \(\Delta\). Also \(I(y,\Delta_T)=2r-1\). The double suspension has Milnor number \(\mu=\mu(\Delta)\). Durfee's formula \(\nu=\mu-2p_g\) and Tomari's double-point theorem \(8p_g<\mu\) give, even using only \(\nu\ge\mu/2\),
\[
 \nu\ge Nr/4-r+1/2\ge N/2-r .
\]
This proves (8) and (6).

## Global accounting

Returning to a reduced horizontal divisor \(D\), the moving fibers still contribute \(e(n-1)\) each. For a simple common fiber (6) gives at least
\[
 (n-w)(e-w/2)-e -\frac{n-w}{2}\sum_{P\in V\cap D}(m_P-1).
\]
The discriminant of the horizontal binary form has degree \(2d(e-1)\) on the base and is nonzero by reducedness and separability. Its valuation at the fiber is at least \(\sum(m_P-1)\). For example, take a local monic presentation with no roots at infinity, then use the corank of the trace pairing modulo the parameter, where each distinct root contributes rank one. Thus the extra loss in (6) is at most \(nd(e-1)\) in total. Repeated fibers satisfying the hypotheses of [repeated_vertical_rank.md](repeated_vertical_rank.md) can be included at their previous cost, using \(\alpha\) copies of weight \(w/\alpha\). Formula (5) of [vertical_rank.md](vertical_rank.md) and Cauchy now require
\[
 G(a,e)+ed\le \tfrac12 v(n-v/A)+nd(e-1),\qquad v=u-nd . \tag{12}
\]

If \(e\ge3\) and \(a/e\le23/6\), the right hand side is at most \(u\max\{n/2,e-1\}\), with
\[
 u/e^2\le295/144,\qquad n/(2e)\le385/288 .
\]
Their product is strictly below \(11/4\). This contradicts \(G\ge4e^3-26e/3+2>11e^3/4\) for \(e\ge3\). If \(23/6\le a/e\le4\), then
\[
 n/2-u/A\ge (385/288-1/3)e> e.
\]
Thus the right side of (12) is increasing in \(v\le u\) after substituting \(nd=u-v\). At \(v=u\) it gives precisely the bound contradicted in [vertical_rank.md](vertical_rank.md) for \(e\ge3\).

When \(e=2\) we have \(a=8,n=6,u=12,G=28\). If \(d\ge1\), the right side of (12) is at most \(3v+6d=36-12d\le24\). If \(d=0\), the horizontal divisor has constant distinct roots so the earlier transverse argument applies. This finishes the exclusion.

## Inputs and checks

* The local comparison is the special case of the actual power–socle theorem indicated in (7). It applies to the Cartier thickening \(NV\), without assuming that \(N\) is the minimal index.
* For the negative index use A. H. Durfee, *The signature of smoothings of complex surface singularities*, Math. Ann. 232 (1978), Proposition 3.1, also stated as [Djaljapayan, equation (3.2)](https://arxiv.org/pdf/2612.26121#page=6). M. Tomari, *The inequality \(8p_g<\mu\) for hypersurface two-dimensional isolated double points*, Math. Nachr. 164 (1993), 37–48, is recorded with its exact multiplicity hypothesis in [Kollár and Némethi, pp. 788–789](https://www.numdam.org/item/10.24033/asens.2332.pdf#page=4) and [Tomari's publication list, item 10](https://www5a.biglobe.ne.jp/~tomari/ronbun.html). This proof relies only on those stated classical results, not on a conjectural general bound.
* The Puiseux calculation is intrinsic to the local norm (10). No lifting from normal data to a global pair is asserted. The global pencil and its Milnor bound remain those of the companion notes.
