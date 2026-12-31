# Why the reduced support of a translated (4,5) complete intersection is ACM

**Proof with exact arithmetic • 17 December 2026**

## Statement and method

Work over an algebraically closed field of characteristic zero. Let $Z=V(F,G)\subset\mathbf P^3$ be a proper complete intersection of degrees $4,5$. Suppose every component is a curve
$$
C_{U,V}=[s^4:s^3t:Ust^3:Vt^4],\qquad UV\ne0.
$$
Set $Y=Z_{\rm red}$. Then $Y$ is arithmetically Cohen–Macaulay. In fact, after one diagonal change of ambient coordinates it equals $C_{1,1}\cup C_{1,-1}$. Its two spectral marks $q=U/V$ are opposite.

The proof does not assume a second component, the classification of these intersections, or an exclusion theorem for quartic carriers. Part I uses the global equations for two or more components. Part II tests a possible fivefold structure on a single curve. It uses elementary normal expansions through cubic order, with two polynomial calculations over the rationals. The standalone file **check_acm45.py** verifies those calculations. No claim of priority is intended.

The full-support hypothesis matters. A general statement about reductions of arbitrary complete intersections would be false. The result below is specific to the indicated family and characteristic.

## I. If there are at least two curves

Use coordinates $[z:x:y:w]$. Bézout gives $\sum n_i=5$. The quartic $F$ is irreducible. A factor of degree $j>0$ would meet $G$ properly and entirely in degree-four curves, forcing $4\mid5j$.

The unique quadric through $C_{U,V}$ is $Q_q=xy-qzw$ by restriction of the ten quadrics in the coordinates. Each curve on it has type $(1,3)$ in the same ruling convention. Two distinct curves with the same $q$ would force the nonzero $(4,4)$ section $F|_{Q_q}$ to contain a divisor of type $(2,6)$. Thus distinct components have distinct $q$.

### 1. Why there is a common cubic

Give $z,x,y,w$ weights $0,1,3,4$. The corresponding one-dimensional torus preserves every curve. Hence every weight component of $F$ contains $Y$.

Both extreme nonzero weight components of $F$ must be reducible. Indeed take the torus limit of the quartic line together with the line of the quintic modulo linear multiples of the quartic. This limit exists in the projective bundle of the quotients $S_5/F S_1$ over the space of quartic lines. The limiting lines are fixed by the torus. A homogeneous weight representative can be chosen for the second line. If the limiting quartic were irreducible the resulting pair would be proper, since the quintic has nonzero class modulo it. The family would then be flat at the limit by the Koszul resolution for regular sequences. The special support would lie in $Y$, since the support of each nonzero fiber is the same closed set $Y$ and flatness prevents a vertical component.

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

Inside $L=0$ put $R_i=V(L,Q_i)$. The quintic cuts length ten on each conic. Off the endpoints $p_0=[1:0:0:0]$, $p_\infty=[0:0:0:1]$, a point of $R_i$ on the support lies only on $C_i$. Here $dF=\lambda Q_j\,dQ_i\ne0$. On this smooth surface the divisor cut by $G$ is $n_i C_i$ locally, so its intersection with $R_i$ there has length $n_i$ times the local plane-cut length on $C_i$.

Let $e_0,e_\infty$ be the two orders of $L$ at the endpoints, the same on both curves by the four distinct exponents $0,1,3,4$. The sum of endpoint lengths on $R_i$ is
$$
10-(4-e_0-e_\infty)n_i.
$$
At either endpoint of order $e$ the two conic lengths sum to $5e$, by intersecting the cycle with the plane and using $F|_{L=0}=\lambda Q_1Q_2$.

* If a positive endpoint order is three, after reversal we have $L=Cy+Dw$ with $CD\ne0$. One component of $R_i$ is the line $x+(q_i C/D)z=0$ in this plane. It misses both endpoints and meets $C_i$ at the one simple remaining point of the plane cut. Thus the degree-five restriction of $G$ to this line forces $n_i=5$, impossible.
* If $L$ is a coordinate plane, reversal reduces to $x=0$ or $w=0$. In either case the line $x=w=0$ lies on $F$ and meets the support only at $p_0$. The restriction of $G$ to this line has order five there. On the plane $x=0$, the restriction of $F$ is divisible by $w$ and vanishes to order at least two at $p_0$, since $H,L,Q_i$ all vanish there. The residual factor contributes at least one further unit of local intersection length. But the plane $x=0$ cuts the cycle with length exactly five at $p_0$. This also handles endpoint order four.
* In the remaining cases both orders are zero or one. Order zero at both ends would require $4n_i=10$. At an endpoint of order one, the plane conics are smooth with the same tangent line, as follows from $dQ_i$ and $dL$. If one quintic restriction has order one, so does the other, contrary to the sum five. Hence both orders are at least two. With just one endpoint present the heavier multiplicity is at least three and its available endpoint length is at most $10-3\cdot3=1$. With both endpoints present the only possibility is weights $3,2$ and orders $2,3$ respectively at each end.

In the last case $L=Bx+Cy$ with $BC\ne0$. Near $p_0$ the conics have $x=-(C/B)y$ and $w=-(C/Bq_i)y^2$. The different quadratic coefficients of the two restrictions of $G$ imply $G_w(p_0)\ne0$. The linear term of $G$ kills the curve tangent and the conic tangent, so the tangent plane of $G$ is $w=0$. Reversal gives tangent plane $z=0$ at the other end. On the smooth $G$ the local equation of $3C_1+2C_2$ has order five at each end. Yet $Q_1Q_2|_G$ has order at least four and $HL|_G$ has order two or three at one of the ends, by the three cubic equations in the table. Contradiction.

### 4. The surviving pair is ACM

It follows that the only possible reduced union with at least two components is, after normalization, $Y=C_{1,1}\cup C_{1,-1}$. Set
$$
H=z^2y-x^3,\quad J=y^3-xw^2,\quad D=x^2y^2-z^2w^2.
$$
The maximal minors of
$$
\begin{pmatrix}
y^2&w^2\\
-z^2&-x^2\\
x&y
\end{pmatrix}
$$
are $H,J,D$ up to signs. The ideal has height two since $H,J$ are coprime and the minors vanish on $Y$. Hilbert–Burch gives
$$
0\longrightarrow S(-5)^2\longrightarrow S(-3)^2\oplus S(-4)
\longrightarrow (H,J,D)\longrightarrow0 .
$$
This is a saturated ideal of an ACM curve of degree eight. Both curves together already have degree eight, so purity gives equality with $Y$. This part of the argument never needed to decide which of the possible positive weights summing to five occurs.

## II. Could the support be a single curve?

A single curve $C$ would fail the ACM test already in degree one. The restriction of the four coordinates misses $s^2t^2$ in $H^0(\mathbf P^1,\mathcal O(4))$. This section is exactly the obstruction that has to be excluded. We now work in coordinates in which $C=C_{1,1}$ and derive a contradiction from the existence of the equations.

### 5. The possible normal directions

The restriction of $F$ to $Q=V(xy-zw)$ contains $C$ exactly once, by its type $(4,4)$ and the type $(1,3)$ of $C$. Thus $F$ is smooth at the generic point of $C$. The generic transverse algebra of $Z$ is curvilinear of length five. Write $K$ for the ideal of $C$ in $\mathcal O_Z$, and $P_i$ for the saturation of $K^i$ in $\mathcal O_Z$, obtained by intersecting its generic fiber with $\mathcal O_Z$. We have $P_0=\mathcal O_Z$, $P_1=K$, $P_5=0$ by purity. Each $E_i=P_i/P_{i+1}$ is a line bundle on $C$ for $0\le i\le4$. In this part line bundle degrees are on $\mathbf P^1$, so an ambient twist by $j$ adds $4j$.

Multiplication gives perfect pairings $E_i E_{4-i}\to E_4$. Here is a local justification. Over the completed parameter ring $R$ of the support, the curve algebra is free of rank five since the parameter is regular. As a relative complete intersection it admits a perfect multiplication pairing into $R$ via a generator of its relative dualizing module. Equivalently one may lift a functional giving a perfect pairing on the Artin CI special fiber, then use Nakayama. The orthogonal complement of $P_i$ is $P_{5-i}$, first generically by curvilinearity and then everywhere by saturation. The successive quotients are free, giving the asserted perfect pairings and a local trivialization of $E_4$.

Write $E_1=\mathcal L$ and let $D$ now denote the zero divisor of $\mathcal L^2\to E_2$. Associativity and the perfect pairings give
$$
E_0,\ldots,E_4=\mathcal O,\ \mathcal L,\ \mathcal L^2(D),\
\mathcal L^3(2D),\ \mathcal L^4(2D).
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

* For $p=1$, the cube of $(H_*)_{\ge0}(1)$ reduces to zero. At every geometric solution its value therefore vanishes, contradicting the exact triple pole.
* For $p=0$, each of $a,\,2b+c,\,c^4t-4$ reduces to zero. In particular $c\ne0$ and $\phi=-(4c^2+6cx+3x^2)/(8x)$.

In the endpoint case substitute $m=\phi e^2$ modulo $e^3$, $u=-cxe/2-m/c$ and $v=(c+x)e+2m/c^2$. Direct expansion shows that the nonzero homogeneous cubic
$$
K_c=y^3-xw^2+2cw(xy-zw)
$$
vanishes on the length-three truncation $T$ defined in $Z$ by $P_3$. Generic vanishing suffices since $T$ is pure.

**Linkage forbids this cubic.** The double $B$ defined by $P_2$ is residual to $T$ in $Z$. Indeed the annihilator equality holds generically in the length-five algebra, and both ideals are saturated in $\mathcal O_Z$. As $Z$ has dualizing sheaf $\mathcal O_Z(5)$, the Noether linkage sequence gives
$$
0\to\mathcal I_Z(3)\to\mathcal I_T(3)\to\omega_B(-2)\to0.
$$
The two outer terms have no global sections. For the right-hand term use duality and
$$
0\to\mathcal O_{\mathbf P^1}(2)\to\mathcal O_B(2)
\to\mathcal O_{\mathbf P^1}(8)\to0,
$$
where the first term is $\mathcal L(2)$ in ambient twist notation. This gives $H^1(\mathcal O_B(2))=0$. Thus there is no cubic through $T$, contradicting $K_c$. This finishes the singleton exclusion and the proof.

## III. What the ACM argument establishes

If one links the reduced support $Y$ directly in $Z$ and calls the residual $R$, linkage gives
$$
H^1(\mathcal I_R(4))\simeq H^1(\mathcal I_Y(1))^\vee.
$$
For instance this follows by using the Noether sequence twisted to degree four and dualizing the map from $H^1(\omega_Y(-1))$ to $H^2(\mathcal I_Z(4))$. The dual map is restriction of linear forms. A hypothetical singleton would give a one-dimensional class on both sides. This is why linkage of the reduction alone does not prove ACM. In §8 it is the **double and triple** that give decisive additional information.

In characteristic zero, under the hypotheses in this note, the two distinct spectral marks must be $q,-q$. One copy of each therefore gives a nonempty balanced subcycle. This conclusion is obtained without constructing a new complete intersection on that cycle. The argument does not give a general ACM theorem in other degrees.

### How the low-degree equations construct a smaller CI

For the pair in §4, take any $\lambda\in k^\times$ and set
$
A_\lambda=xJ-\lambda yH,\qquad B_\lambda=Q_+Q_- -\lambda xH+\lambda^{-1}yJ.
$
The identity
$
x^2B_\lambda=(z^2+\lambda^{-1}xy)A_\lambda+\lambda H^2
$
gives the ideal $(A_\lambda,H^2)$ where $x\ne0$. Its support there is $H=J=0$, which gives just the two curves. The generic lengths are two since $H,J$ are transverse there. At $x=0$ the equations reduce to $-\lambda z^2y^2$ and $-z^2w^2+\lambda^{-1}y^4$, with just the two endpoints as common zeros. Hence the equations define a proper $(4,4)$ CI of cycle $2[C_+]+2[C_-]$. The balanced reduced subcycle and this new scheme are separate conclusions.

### What can fail in taking the pure sign intersection

Use the specific $F=F_1,G=G_1$ defined in the next paragraph on parity, with $\tau[z:x:y:w]=[z:-x:-y:w]$. For completeness, the plane $x=0$ gives the coprime restrictions $z^3y-wy^3-z^2w^2$ and $y^2(z^2w+y^3)$. Hence $F,G$ meet properly. Work at the generic point of each curve with $z=1,x=r$, and put $\rho=r^5$. Direct differentiation gives the first normal classes
$
[G]=r^2(1+\rho)[F]/(1-\rho)\quad\text{on } C_+,\qquad
[G]=r^2[F]\quad\text{on } C_- .
$
Both lengths are at least two. On $C_+$ put $y=r^3+h,\ w=r^4+(1+3\rho)h/(2r^4)$. This line is tangent to $F=0$ in the transverse plane. The coefficient of $h^2$ in $(1-\rho)G-r^2(1+\rho)F$ vanishes by substitution. Since its first jet vanishes as well, restriction to the smooth branch of $F$ gives order at least three. Bézout now forces lengths three and two and no other component.

Consider
$
Z_c=V\big(F^2+z(Q_++cz^2)G,\ G^2\big),\qquad
W_c=(Z_c\cap\tau Z_c)_{\rm pure}.
$
These $(8,10)$ intersections have the same support and cycle $4[Z]$ since the first equation modulo $G$ is $F^2$ and the second equation doubles the divisor of $G$. At either generic point $A=F,A'=\tau F$ form a regular system of parameters. Indeed $D$ and $zH-wJ$ are independent in the frame $H,J$ there, by $xD=z^2J-y^2H$. Whenever the multiplier of $G$ is a unit, the two degree-eight equations generate the maximal ideal. For $c\ne0$ this holds on both curves. For $c=0$ it holds on $C_-$ only. On $C_+$ at $c=0$ one has $Q_+=(A+A')/(2Q_-)$. The squares of the quintics give the initial terms $A^2,(A')^2$ up to units and the first equation has a nonzero mixed term. Nakayama gives the square of the maximal ideal. Thus
$
W_c=Y\quad(c\ne0),\qquad W_0=V(\mathcal I_{C_+}^2)\cup C_-.
$
Indeed the displayed schemes are pure and agree at the generic points. The latter has weights $(3,1)$. It is also non-ACM by an elementary count. The first infinitesimal neighborhood of $C_+$ has Euler characteristic $1+2(1-7)=-11$ by the conormal computation in §5. Its intersection with $C_-$ has length eight at each endpoint, since the ideal of $C_+$ restricts to order four there before squaring. To see the order, use $H,Q_+$ as local generators at $p_0$ and $J,Q_+$ at $p_\infty$. Hence
$
\chi(\mathcal O_{W_0}(3))=16\cdot 3-11+1-16=22>20=h^0(\mathcal O_{\mathbf P^3}(3)).
$
There are sections that cannot extend. This rules out automatic ACM extraction for every realization and leaves open the possibility of choosing a better realization in other degrees.

### Why the specific parity deformation cannot supply the motion

For the normalized example put $F_s=D+s(zH-wJ)$ and $G_t=x^2H+y^2J+t(ywH+zxJ)$. Here $s,t$ are now deformation parameters. At a point $[1:r:r^3:r^4]$ on $C_+$ with $r^5=\epsilon=\pm1$, the normal class of $D$ is $-\epsilon$ times that of $zH-wJ$ and the normal class of $ywH+zxJ$ is $\epsilon$ times that of $x^2H+y^2J$. The classes of $zH-wJ$ and $x^2H+y^2J$ are independent. Dependence of the normal classes of $F_s,G_t$ thus requires $(s-\epsilon)(1+\epsilon t)=0$ for both signs, forcing $s=t=1$ or $s=t=-1$. Changing the original quintic by a linear multiple of $F$ only adds combinations of the first two quartic classes after the parity split, which disappear in these determinants. This excludes a positive-dimensional family preserving the original cycle **within this deformation**. It does not assert uniqueness of a construction.

## Background and verification

* For the framework of saturated multiple structures, see [Bănică–Forster, *Multiplicity Structures on Space Curves*, §3](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) and [Manolache, *Gorenstein Multiple Structures on Smooth Algebraic Varieties*](https://arxiv.org/abs/0706.2204). The layer identities needed here are derived in §§5–6.
* For linkage of pure locally Cohen–Macaulay subschemes of a Gorenstein complete intersection, including shared components, see [Franco–Kleiman–Lascu, Propositions 2.1 and 2.3](https://arxiv.org/pdf/math/0003075#page=3).
* Run `python3 check_acm45.py` with SymPy installed and assertions enabled. The checks use exact rational arithmetic. This is a computer-assisted proof. The computer-assisted steps are confined to the singleton case.
