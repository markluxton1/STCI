# From a quartic and a quintic to a balanced pair of curves

**17 December 2026**

Work over an algebraically closed field of characteristic zero, in coordinates $[z:x:y:w]$. Let $Z=V(F_4,G_5)$ be a proper complete intersection whose entire support consists of curves
$$
C_{U,V}=[s^4:s^3t:Ust^3:Vt^4],\qquad UV\ne0.
$$
Write $[Z]=\sum n_i[C_i]$ for its cycle, $Y=Z_{\rm red}$ for the reduced union and $q_i=U_i/V_i$ for the marks.

**Claim.** The support consists of exactly two curves with parameters $(U,V)$ and $(U,-V)$. Their multiplicities are three and two, in some order. Subtracting one copy of the heavier curve gives a balanced cycle with multiplicities $(2,2)$ that admits a new $(4,4)$ complete intersection realization.

For a proof from the two given equations alone, use the appendix for Step 1. Steps 2–4 use the same geometric argument with either proof of Step 1.

1. **Exclude a single curve.** For a short proof, apply Theorem 1.1 of V. Djaljapayan, [*Smooth rational quartics and set-theoretic complete intersections*](https://arxiv.org/pdf/2612.26121#page=2), preprint of 16 December 2026. It asserts that both degrees must be at least five if the entire reduced intersection is a smooth rational quartic in characteristic zero. Each $C_{U,V}$ is such a quartic. For a proof independent of that preprint, see the appendix below, which uses only the present bidegree.
2. **Recover the incidence relations.** The extreme torus weights of $F$ force a common cubic. Comparing the restrictions of the same quintic to two conics forces a second common cubic. These two cubics determine the pair.
3. **Construct the new equations.** The common cubics and the two component quadrics give a pencil of quartics for every nonzero value of a parameter. An elementary identity verifies their intersection.
4. **Check the original multiplicities.** The transverse Jacobian on a hypothetical simple component and second-order contact on the other component rule out weights four and one.

The proof is independent of any prior classification of these arrangements. It uses no hypothesis on $M_1$.

## I. The geometry of the support and the new equations

Bézout gives $\sum n_i=5$. The quartic $F$ is irreducible. A factor of degree $j>0$ would meet $G$ properly and entirely in degree-four curves, forcing $4\mid5j$.

We now assume at least two distinct supports. The unique quadric through $C_{U,V}$ is $Q_q=xy-qzw$ by restriction of the ten quadrics in the coordinates. Each curve on it has type $(1,3)$ in the same ruling convention. Two distinct curves with the same $q$ would force the nonzero $(4,4)$ section $F|_{Q_q}$ to contain a divisor of type $(2,6)$. Thus distinct components have distinct $q$.

### 1. Why there is a common cubic

Give $z,x,y,w$ weights $0,1,3,4$. The corresponding one-dimensional torus preserves every curve. Hence every weight component of $F$ contains $Y$.

Both extreme nonzero weight components of $F$ must be reducible. Indeed take the torus limit of the quartic line together with the line of the quintic modulo linear multiples of the quartic. This limit exists in the projective bundle of the quotients $S_5/F S_1$ over the space of quartic lines. The limiting lines are fixed by the torus. A representative of a single weight can be chosen for the second line, since the quotient decomposes by weights. If the limiting quartic were irreducible the resulting pair would be proper, since the quintic has nonzero class modulo it. The family would then be flat at the limit by the Koszul resolution for regular sequences. The special support would lie in $Y$, since the support of each nonzero fiber is the same closed set $Y$ and flatness prevents a vertical component.

But a proper pair of weight forms supported on $Y$ must avoid both middle coordinate points. Consequently one generator supplies a pure power of $x$ and the other a pure power of $y$. The quintic must have weight $5$ or $15$. The weight-$5$ monomials are $x^5,z^2x^2y,z^3xw$, each divisible by $x$, and reversal gives the analogous factor $y$ in weight $15$. Either gives a plane curve in the intersection, which is impossible. Taking both limits proves the assertion.

Each irreducible factor of a weight form is a weight form because a connected torus fixes its finite set of factors. No plane contains one of our curves. A quadric contains at most one support. Consequently a reducible extreme through these curves is either a product of their two quadrics (only when there are two) or a coordinate plane times a common cubic. An enumeration in degree three leaves just the following possibilities for a common weight cubic, up to scaling.

| Weight | Equation | Common parameter |
|---|---|---|
| 3 | $z^2y-Ux^3$ | $U$ |
| 6 | $zy^2-\eta x^2 w$ | $\eta=U^2/V$ |
| 9 | $y^3-h^{-1}xw^2$ | $h=V^2/U^3$ |

The other repeated weights in degree three only give plane multiples of the unique quadric for a single mark. If there is no common cubic, both extremes must be the product of the two quadrics, of weight eight, contradicting irreducibility of $F$.

Two common parameters among the three in the table force either identical curves or the pair $(U,V),(U,-V)$. In the latter case the two common parameters are $U,h$ and there can be at most two curves. We show that precisely one common parameter is impossible.

### 2. The form of a quartic with one common cubic

Write $H$ for that cubic, of weight $e$. Either extreme of $F$ must have weight in $e+\{0,1,3,4\}$ or be the weight-eight product. For clarity, here is the complete check on the intervening weights. The non-singleton quartic monomial spaces have weights $3,4,5,6,7,8,9,10,11,12,13$. Weights $5,11$ give no common equation since the two monomials there have ratio $q$ on the parameter points. Weights $3,13$ have dimension two before restriction. Each remaining space has dimension three and contains two monomials with ratio $q$ or $1/q$. Thus the kernel of restriction to the curves at each such weight has dimension at most one.

In the possible weight ranges $[3,8],[6,10],[8,13]$, every remaining weight other than eight is already supplied by a coordinate multiple of $H$. At weight eight the equations are quadratic forms in $xy,zw$. Vanishing at three distinct marks kills every such form. With three or more supports we would have $F=HL$, impossible. With two supports the only remaining form is
$$
F=HL+\lambda Q_1Q_2,\quad L\text{ linear},\quad\lambda\ne0.
$$

### 3. Compare the same quintic on the two plane conics

Inside $L=0$ put $R_i=V(L,Q_i)$. The quintic cuts length ten on each conic. Here and below the intersection of a curve with a proper Cartier divisor is counted by the local length, as in [Stacks, Lemma 43.16.4](https://stacks.math.columbia.edu/tag/0B05). Off the endpoints $p_0=[1:0:0:0]$, $p_\infty=[0:0:0:1]$, a point of $R_i$ on the support lies only on $C_i$. Here $dF=\lambda Q_j\,dQ_i\ne0$. On this smooth surface the divisor cut by $G$ is $n_i C_i$ locally, so its intersection with $R_i$ there has length $n_i$ times the local plane-cut length on $C_i$.

Let $e_0,e_\infty$ be the two orders of $L$ at the endpoints, the same on both curves by the four distinct exponents $0,1,3,4$. The sum of endpoint lengths on $R_i$ is
$$
10-(4-e_0-e_\infty)n_i.
$$
At either endpoint of order $e$ the two conic lengths sum to $5e$, by intersecting the cycle with the plane and using $F|_{L=0}=\lambda Q_1Q_2$.

* If a positive endpoint order is three, after reversal we have $L=Cy+Dw$ with $CD\ne0$. One component of $R_i$ is the line $x+(q_i C/D)z=0$ in this plane. It misses both endpoints and meets $C_i$ at the one simple remaining point of the plane cut. Thus the degree-five restriction of $G$ to this line forces $n_i=5$, impossible.
* If $L$ is a coordinate plane, reversal reduces to $x=0$ or $w=0$. In either case the line $x=w=0$ lies on $F$ and meets the support only at $p_0$. The restriction of $G$ to this line has order five there. On the plane $x=0$, the restriction of $F$ is divisible by $w$ and vanishes to order at least two at $p_0$, since $H,L,Q_i$ all vanish there. The residual factor contributes at least one further unit of local intersection length. But the plane $x=0$ cuts the cycle with length exactly five at $p_0$. This also handles endpoint order four.
* In the remaining cases both orders are zero or one. Order zero at both ends would require $4n_i=10$. At an endpoint of order one, the plane conics are smooth with the same tangent line, as follows from $dQ_i$ and $dL$. If one quintic restriction has order one, so does the other, contrary to the sum five. Hence both orders are at least two. With just one endpoint present the heavier multiplicity is at least three and its available endpoint length is at most $10-3\cdot3=1$. With both endpoints present the only possibility is weights $3,2$ and orders $2,3$ respectively at each end.

In the last case $L=Bx+Cy$ with $BC\ne0$. Near $p_0$ the conics have $x=-(C/B)y$ and $w=-(C/Bq_i)y^2$. The different quadratic coefficients of the two restrictions of $G$ imply $G_w(p_0)\ne0$. The linear term of $G$ kills the curve tangent and the conic tangent, so the tangent plane of $G$ is $w=0$. Reversal gives tangent plane $z=0$ at the other end. On the smooth surface $G=0$ the local equation of $3C_1+2C_2$ has order five at each end. Yet $Q_1Q_2|_G$ has order at least four and $HL|_G$ has order two or three at one of the ends, by the three cubic equations in the table. For the weight-three cubic use $p_0$ where the leading term is $y$. For the weight-six cubic use $p_0$ where it is $y^2$. For the weight-nine cubic use $p_\infty$ where it is a nonzero multiple of $x$. This contradicts order five.

### 4. Recover the balanced subcycle and construct a new intersection

Two independent common weight cubics force $U_1=U_2$ and $V_1^2=V_2^2$. Distinctness forces $V_2=-V_1$. Thus
$$
M_1([C_1]+[C_2])=q_1+q_2=0.
$$
One copy of each is available in the original cycle. In fact $M_1([Z])=(n_1-n_2)q_1\ne0$ since $n_1+n_2=5$. No particular split of the multiplicities was used here.

Normalize the two curves by rescaling $y,w$ so they become $C_+=C_{1,1}$ and $C_-=C_{1,-1}$. Put
$$
H=z^2y-x^3,\qquad J=y^3-xw^2,\qquad Q_\pm=xy\mp zw.
$$
Take any $\lambda\in k^\times$ and set
$$
A_\lambda=xJ-\lambda yH,\qquad B_\lambda=Q_+Q_- -\lambda xH+\lambda^{-1}yJ.
$$
The identity
$$
x^2B_\lambda=(z^2+\lambda^{-1}xy)A_\lambda+\lambda H^2
$$
gives the ideal $(A_\lambda,H^2)$ where $x\ne0$. Its support there is $H=J=0$, which gives just the two curves. The generic lengths are two since $H,J$ are transverse there. At $x=0$ the equations reduce to $-\lambda z^2y^2$ and $-z^2w^2+\lambda^{-1}y^4$, with just the two endpoints as common zeros. Hence the equations define a proper $(4,4)$ CI of cycle $2[C_+]+2[C_-]$. The balanced reduced subcycle and this new scheme are separate conclusions.

## II. Why the original weights are three and two

The incidence argument already produces a balanced pair and the smaller CI. To see that the smaller **cycle** is contained in the original one, it remains to exclude weights $(4,1)$. This additional argument uses first and second derivatives only. The coefficient identities are also checked in the verifier.

Assume for a contradiction that $C_+$ has weight four and $C_-$ has weight one, interchanging the sign of $w$ if necessary. Set $D=Q_+Q_-=x^2y^2-z^2w^2$. We can write
$$
F=LH+MJ+dD,\qquad G=AH+BJ+ND,
$$
where $L,M,N$ are linear, $A,B$ quadratic and $d$ constant. We can arrange $N\in\langle z,w\rangle$.

Here is a direct justification. On the line $x=y=0$, either equation restricts to a multiple of $z^2w^2$. At $p_0$ compare its two evaluations at $w=\pm r^4$, $x=r,y=r^3,z=1$. Their difference forces the $w$-derivative to vanish there, and reversal gives the other endpoint. Subtract a multiple of $D$ to make the restriction zero. The ideal $(H,J)$ cuts out the reduced union of this line and the two curves. Indeed on $x\ne0$ the equations give just the pair, and on $x=0$ the only additional component is the line. They meet in the expected dimension, and the three components already have total degree nine. Bézout and purity give the assertion. This proves the presentation.

### The transverse Jacobian on the light curve

The two first normal classes along $C_-$ have determinant in $\det N^*_{C_-/\mathbf P^3}\otimes\mathcal O_{C_-}(9)$, of degree $-14+36=22$ by the tangent sequence. It is nowhere zero away from the endpoints. Indeed there the pure intersection is generically reduced and has just one smooth branch of multiplicity one, hence is reduced throughout that open set. On $C_+$ the analogous determinant is identically zero.

Use $z=1,x=r,y=r^3,w=\epsilon r^4$. In the frame $H,J$ at the generic point, $D$ has coefficients $(-r^5,1/r)$ by $xD=z^2J-y^2H$. Hence the scalar determinant in this frame is the evaluation
$$
P_\epsilon=\left[LB-MA+\frac{LN-dA}{r}+r^5(MN-dB)\right]_{C_\epsilon}.
$$
The actual determinant in the normal coordinates $y,w$ is $-2\epsilon r^5P_\epsilon$. Since $P_+=0$ and changing the sign of $w$ changes any polynomial evaluation by a multiple of $r^4$, $P_-$ vanishes to order at least three at zero. Thus the Jacobian has order at least eight there. Reversal gives the same bound at infinity. Both orders therefore lie between eight and fourteen.

Both surfaces must be singular at both endpoints. If one were smooth there, the two branches on it would meet with multiplicity four, since their ideals differ by $2r^4$ in the $w$ coordinate near zero and likewise after reversal. On the smooth surface the second equation would be a unit times the fourth power of a local equation of $C_+$ times a local equation of $C_-$. The Jacobian along $C_-$ would have order sixteen, impossible.

### The endpoint plane sections

The plane $x=0$ cuts length five at $p_0$. Since both equations there have order at least two, their binary quadratic terms must both be nonzero and have a common factor. Otherwise their local intersection length would be at least six or exactly four. Write $L_w$ for the coefficient of $w$ in $L$ and $A_{zw}$ for the coefficient of $zw$ in $A$, and similarly for the other coefficients. Singularity gives $L_z=A_{z^2}=M_w=B_{w^2}=0$. The two initial quadratics on $x=0,z=1$ are
$$
L_y y^2+L_w yw-dw^2,\qquad A_{zy}y^2+A_{zw}yw-N_z w^2 .
$$

If $d\ne0$, replace $G$ by $G-(N/d)F$, so $N=0$. We must have $A_{zw}\ne0$, since $y^2$ is coprime to the first quadratic. The coefficient of $r^3$ in $P_+-P_-$ is then $-2d A_{zw}\ne0$. This gives order eight at zero and, by reversal, also at infinity, contradicting the total of twenty-two.

Now $d=0$. If $N_z\ne0$ the same plane argument gives $L_w\ne0$ and the coefficient of $r^3$ in $P_+-P_-$ is $2 N_z L_w$. So the order is eight. Likewise $N_w\ne0$ gives order eight at infinity and $M_z\ne0$. Both coefficients of $N$ cannot be nonzero and both cannot vanish since then $F,G$ would share the line $x=y=0$. After reversal and rescaling assume $N=w$ and $M_z=1$. The orders at zero and infinity are now fourteen and eight, so $P_-$ is a nonzero constant times $r^9$.

### The second-order condition on the heavy curve

Write
$$
L=\ell x+by+cw,\quad M=z+mx+gy,\quad
\alpha=A_{w^2},\quad\beta=B_{y^2},\quad j=B_{xw}.
$$
Put $P_o=(P_+-P_-)/2$ and $P_e=(P_++P_-)/2$. Both are monomials in degree nine and $P_e=-P_o$. The coefficient of $r^{12}$ in $P_o$ is $g$, so $g=0$. The line $x=z=0$ is now on $F$ and meets the support only at $p_\infty$. There $G$ restricts to $\beta y^5$, forcing $\beta\ne0$ and $B_{yw}=0$. Comparing coefficients gives
$$
\begin{aligned}
0=[r^{10}]P_o&=m+\beta c,\\
1=[r^9]P_o&=-[r^9]P_e=-(b\beta+cj-m\alpha).
\end{aligned}
$$

Evaluate at $C_+$ on $z=1$. In the transverse plane with $x=r$ a tangent vector to $F$ is
$$
(U,V)=(-F_w,F_y)=(2r^5 M,L+3r^6M).
$$
Here subscripts on the forms in derivative expressions denote partial derivatives. The ratio of the first derivatives of $G,F$ is $\varphi=(B+r^3)/M$ from the $w$-derivatives. Along $y=r^3+Uh,w=r^4+Vh$, the coefficient $W$ of $h^2$ in $G-\varphi F$ must vanish. Indeed its first derivatives already vanish, so the second coefficient is the same on this line as on the smooth branch of $F$ with that tangent vector. Contact of order at least three is required there.

Expansion gives
$$
\begin{aligned}
W={}&(A_yU+A_wV)U-2r^5L(B_yU+B_wV)\\
&-2r^5(B+r^3)(bU+cV)-2r^6U^2+2r^5UV-2r^4V^2 .
\end{aligned}
$$
In degree seventeen this yields
$$
0=12m(\alpha m-\beta b-cj)-14\beta c-28m=-2m.
$$
Thus $m=c=0$ and $b\beta=-1$. In degree sixteen it now yields
$$
0=-12b\beta-14=-2,
$$
a contradiction. This proves that the original weights are $(3,2)$ up to exchange. Consequently the new cycle is obtained by subtracting one copy of the heavier curve. No containment of the new **scheme** in the original scheme is asserted.

## Appendix. An independent exclusion of a fivefold singleton

For this argument we retain only the elementary irreducibility observation from the start of §I. Normalize the single curve to $C=C_{1,1}$. We use the filtration of Bănică and Forster, with the layer identities established directly below. The calculation of the transition conditions in §§7–8 is computer-assisted.

### 5. The possible normal directions

The restriction of $F$ to $Q=V(xy-zw)$ contains $C$ exactly once, by its type $(4,4)$ and the type $(1,3)$ of $C$. Thus $F$ is smooth at the generic point of $C$. The generic transverse algebra of $Z$ is curvilinear of length five. Write $K$ for the ideal of $C$ in $\mathcal O_Z$, and $P_i$ for the saturation of $K^i$ in $\mathcal O_Z$, obtained by intersecting its generic fiber with $\mathcal O_Z$. We have $P_0=\mathcal O_Z$, $P_1=K$, $P_5=0$ by purity. Each $E_i=P_i/P_{i+1}$ is a line bundle on $C$ for $0\le i\le4$. In this part line bundle degrees are on $\mathbf P^1$, so an ambient twist by $j$ adds $4j$.

Multiplication gives perfect pairings $E_i E_{4-i}\to E_4$. Here is a local justification. Over the completed parameter ring $R$ of the support, the curve algebra is free of rank five since the parameter is regular. As a relative complete intersection it admits a perfect multiplication pairing into $R$ via a generator of its relative dualizing module. Equivalently one may lift a functional giving a perfect pairing on the Artin CI special fiber, then use Nakayama. The orthogonal complement of $P_i$ is $P_{5-i}$, first generically by curvilinearity and then everywhere by saturation. The successive quotients are free, giving the asserted perfect pairings and a local trivialization of $E_4$.

Write $E_1=\mathcal L$ and let $D$ now denote the zero divisor of $\mathcal L^2\to E_2$. Associativity and the perfect pairings give
$$
E_0,\ldots,E_4=\mathcal O,\ \mathcal L,\ \mathcal L^2(D),\ \mathcal L^3(2D),\ \mathcal L^4(2D).
$$
The complete intersection has genus $51$. Adding Euler characteristics gives $2\deg\mathcal L+\deg D=-11$.

On $z=1$ use $x$ as base coordinate and the following two transverse variables,
$$
v=y-x^3,\qquad u=w-x^4-\tfrac32xv.
$$
On the opposite chart use
$$
X=y/w,\qquad
u'=\tfrac12(x/w-X^3),\qquad v'=2/w+X^4-3(x/w)X.
$$
The last formulas express the opposite chart in the finite chart's coordinates. Direct expansion gives $u'=x^{-7}u,\ v'=x^{-7}v$ modulo $(u,v)^2$. Thus $\mathcal L$ is a quotient of $\mathcal O(-7)^2$ and the only choices are
$$
(\deg\mathcal L,\deg D)=(-7,3),\quad(-6,1).
$$

### 6. A local pole test from the first four layers

On a base chart take transverse coordinates $e,m$ given by an invertible linear combination of $u,v$ over the chart, with $e$ projecting to a frame of $\mathcal L$ and $m$ projecting to zero. Over the generic point, modulo $P_4$, write
$$
m=\phi(x)e^2+\psi(x)e^3.
$$
At a point of coefficient $j>0$ in $D$ with local parameter $h$, the pole orders of $\phi,\psi$ are **exactly $j,3j$**. Both functions are regular outside $D$.

Indeed $E_2$ is generated by $m,e^2$. The order of $e^2$ is $j$, so $m$ generates at the point and $\phi$ has the stated pole. Put $f=h^j\phi$, a unit. Modulo $P_4$, the elements
$$
h^jm-fe^2,\quad em,\quad e^3
$$
generate $E_3$. To see this, expand in $e,m$ and cancel the coefficient in $E_2$. Its relation module is generated by the first displayed relation, and $m^2$ is in $P_4$. The last two generators have orders $j,2j$ by the layer products. The first must therefore generate, giving the exact pole of $\psi$. If $j=0$, $e$ generates the entire transverse algebra locally, giving regularity.

In particular, for any equation of $Z$, its coefficient of $m$ at first order must vanish to order at least $2j$. The coefficient of $e^3$ after substitution is of the form $h_F\psi+g_F\phi+k_F$ with regular coefficients. A pole of order greater than $j$ in the first term could not cancel.

### 7. Constant normal direction, $\deg\mathcal L=-7$

Write the images of $u,v$ as $a e,b e$ at first order, with constant $a,b$. Set $m=a v-bu$ and use $m'=a v'-b u'$ on the other chart. The torus $(x,y,w)\mapsto(\xi x,\xi^3 y,\xi^4 w)$ reduces the choices to $(1,0),(0,1),(-1,1)$. Use the same constant complement on both charts. The quadratic transition gives
$$
\phi_\infty(1/x)=x^7(\phi(x)+P(x)),\qquad
P=x^7[E^2](a v'-b u')\big|_{u=aE,\ v=bE}.
$$
Here $[E^i]$ takes a Taylor coefficient. Let $d(x)$ be a cubic section cutting $D$, including any zero at infinity. The finite poles force $d\phi$ to be a polynomial. The pole bound at infinity gives $d(\phi+P)=O(x^{-4})$ in Laurent series there. Thus $dP$ has zero coefficients at $x^{-1},x^{-2},x^{-3}$ and $d\phi=-(dP)_{\ge0}$.

For the two axes $P=3/x^5$ and $P=3/(8x^2)$ respectively. The first forces $\deg d\le1$, $\phi=0$, giving only a double pole at infinity. The second forces $x^2\mid d$ and $\phi=-3/(8x^2)$, giving only a double pole at zero. Both contradict the required exact degree three. For $(-1,1)$ one obtains
$$
P=\frac{3}{8x^2}-\frac{3}{4x^3}+\frac{3}{2x^4}-\frac3{x^5},
\qquad d\sim x(x+2),\qquad \phi=-\frac{3}{8x(x+2)}.
$$
The divisor also contains infinity. In this case $v=e,\ u=-e-m$.

**The quartic equation is forced.** Substitute $y=x^3+e$, $w=x^4+(-1+3x/2)e+3e^2/(8x(x+2))$ into a general quartic on $z=1$. Require its first three coefficients (degrees $0,1,2$ in $e$) to vanish. Also require the first normal coefficient $-F_w|_C$ to vanish to order two at zero by §6. These linear equations on 35 coefficients have rank 34. The function `check_constant` in the verifier constructs all rows and checks the rank and kernel. With
$$
A=4x^2+(x+4)y,\qquad B=(x+4)^2w-8x^3-2(x+4)(x-2)y
$$
the resulting equation is proportional to $(B^2-A^3)/(x+4)^2$.

Now pass to the generic plane section over $k(x)$, on $z=1$. The affine coordinate change $(y,w)\mapsto(A,B)$ is invertible. The carrier is the cusp $B^2=A^3$, parametrized by $A=t^2,\ B=t^3$. The marked point on $C$ has $t=x(x+2)\ne0$. The restriction of $G$ is a nonzero polynomial in $k(x)[t^2,t^3]$ vanishing at this point and nowhere else over the algebraic closure of $k(x)$. It must be a nonzero scalar times $(t-x(x+2))^n$ for some $n>0$. This has nonzero derivative at zero in characteristic zero. Every element of the cusp ring has derivative zero there. This excludes the constant direction.

### 8. Varying normal direction, $\deg\mathcal L=-6$

Now $D$ is a single point $p$. Reversal exchanges the two endpoints, and the torus acts transitively on the interior. Normalize to $p=0$ or $1$ on the finite chart. In particular the other chart has no defect at infinity.

The two linear forms defining the quotient $\mathcal O(-7)^2\to\mathcal O(-6)$ have no common zero. Write them as $a+bx,c+dx$, so $\Delta=ad-bc\ne0$. Choose the following adapted frames,
$$
\begin{aligned}
m&=(a+bx)v-(c+dx)u,&e&=(du-bv)/\Delta,\\
m'&=(b+aX)v'-(d+cX)u',&e'&=(-cu'+av')/\Delta.
\end{aligned}
$$
Thus $u=(a+bx)e+b m/\Delta$ and $v=(c+dx)e+d m/\Delta$. On the overlap define the Laurent polynomials $P,Q,R,T,J$ by the Taylor expansions
$$
\begin{aligned}
x^8 m'&=m+Pe^2+(Q/\Delta)em+Re^3+\cdots,\\
x^6 e'&=e+(T e^2+m/x)/\Delta+\cdots,\\
X&=1/x+Je+\cdots.
\end{aligned}
$$
Terms are retained through weights $3,2,1$ respectively with $e$ of weight one and $m$ of weight two. These expansions are computed directly from §5 in the function `check_linear`.

Comparing quadratic and cubic coefficients in $m'=\phi_\infty(X)e'^2+\psi_\infty(X)e'^3$ gives
$$
\begin{aligned}
\phi_\infty(1/x)&=x^4(\phi+P),\\
x^{-10}\psi_\infty(1/x)&=\psi+S,\\
S&=(Q\phi-2(T+\phi/x)(\phi+P))/\Delta+R\\
&\qquad+Jx^2\left(\frac{d}{dx}(\phi+P)+4(\phi+P)/x\right).
\end{aligned}
$$
The derivative term comes from the first-order change of the base coordinate $X$ in $\phi_\infty(X)$. It must be retained even though $\phi_\infty$ first occurs in a quadratic term.

Put $h=x-p$ and $L_i=[x^{-i}]P$. The only finite pole of $\phi$ is simple at $p$. Regularity at infinity requires
$$
\phi=-P_{\ge0}-L_1/h,\qquad
L_2=pL_1,\qquad L_3=pL_2,\qquad L_1\ne0.
$$
In particular $L_1=d(2ad+12b^2+16bc+9c^2)/8$, so $d\ne0$. Scale the quotient to $d=1$. Since $\psi$ has an exact triple pole at $p$, $h^3\psi$ is polynomial and nonzero at $p$. Set $H_*=\Delta h^3 S$, a Laurent polynomial. Regularity of $\psi_\infty$ requires
$$
[x^{-i}]H_*=0\quad(1\le i\le6),\qquad
(H_*)_{\ge0}(p)\ne0.
$$
Indeed $\Delta h^3\psi+H_*=O(x^{-7})$ at infinity.

**Exact elimination.** In $\mathbf Q[a,b,c,t]$ impose the two equations from the quadratic transition, the six equations from the cubic transition, and $t\Delta L_1-1=0$. The last equation keeps precisely the required open set. The verifier checks the following by Gröbner reduction in graded reverse lexicographic order.

* For $p=1$, each of $(a-1/2)^3,(b-1/4)^3,(c-1/2)^3$ reduces to zero. On geometric points this gives $(a,b,c)=(1/2,1/4,1/2)$ and $\phi=-3x(x+1)/(8(x-1))$.
* For $p=0$, each of $a,\,2b+c,\,c^4t-4$ reduces to zero. In particular $c\ne0$ and $\phi=-(4c^2+6cx+3x^2)/(8x)$.

**Both configurations force a cubic.** The upper bound of three on the pole of $\psi$ suffices for this step. Put $Q=xy-zw$, $H=z^2y-x^3$, $J=y^3-xw^2$ and $R=zy^2-x^2w$. In the two cases the following nonzero cubics vanish on the length-three truncation $T$ defined in $Z$ by $P_3$.
$$
\begin{aligned}
p=1:\quad &-H-J+2R+(-z-x+y+w)Q,\\
p=0:\quad &J+2cwQ.
\end{aligned}
$$
To check this substitute $m=\phi e^2$ modulo $e^3$ in the adapted frames above. At $p=1$ we have $u=(1/2+x/4)e+2m/3$, $v=(1/2+x)e+8m/3$. At $p=0$ we have $u=-cxe/2-m/c$ and $v=(c+x)e+2m/c^2$. In either case the three coefficients of orders zero through two vanish. Generic vanishing suffices since $T$ is pure.

**A cubic through the triple exceeds the Bézout bound.** Here $\deg\mathcal L=-6$ and $\deg D=1$, so
$$
E_3=\mathcal L^3(2D)\simeq\mathcal O_{\mathbf P^1}(-16),\qquad
E_3(3)\simeq\mathcal O_{\mathbf P^1}(-4).
$$
Let $Z_i$ be the truncation defined in $Z$ by $P_i$, so $Z_3=T$. Because the cubic vanishes on $Z_3$, its restriction to $Z_4$ belongs to the kernel of
$$
\mathcal O_{Z_4}(3)\longrightarrow\mathcal O_{Z_3}(3).
$$
This kernel is exactly $E_3(3)$ and has no nonzero sections. Thus the cubic contains $Z_4$. But $F$ is irreducible, so $F$ and the nonzero cubic meet properly in degree $4\cdot3=12$. They cannot contain $Z_4$, whose degree is $4\cdot4=16$.

In fact, $E_4(3)\simeq\mathcal O_{\mathbf P^1}(-10)$ would force containment of the full fivefold structure by the same argument. One extra layer already suffices. This finishes the independent exclusion.

## Background and verification

* For the framework of saturated multiple structures, see [Bănică–Forster, *Multiplicity Structures on Space Curves*, §3](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) and [Manolache, *Gorenstein Multiple Structures on Smooth Algebraic Varieties*](https://arxiv.org/abs/0706.2204). The layer identities needed here are derived in §§5–6.
* Run `python3 check_quartic_quintic.py` with SymPy installed and assertions enabled. The checks use exact rational arithmetic. The independent singleton appendix uses computer algebra. The optional coefficient check for §II verifies the two expansions shown there.
