# Extreme weights, the two possible marks and the singleton

**17 December 2026 · Characteristic zero**

Let $Z=V(F,G)$ be a proper complete intersection of a quartic and a quintic in $\mathbf P^3_{[z:x:y:w]}$ over an algebraically closed field. Suppose its whole support is a union of curves
$$
C_{U,V}=[s^4:s^3t:Ust^3:Vt^4],\qquad UV\ne0.
$$
Write $[Z]=\sum n_i[C_{U_i,V_i}]$, $q_i=U_i/V_i$, $M_1=\sum n_iq_i$. Then $\sum n_i=5$. We assume neither the number of distinct curves nor a value of $M_1$.

**Result of the argument.** Normalize one mark by a diagonal change of $y,w$ to $(1,1)$. Then the least and greatest weight components of $F$ are nonzero scalar multiples of
$$
z(z^2y-x^3),\qquad w(y^3-xw^2).
$$
In particular $F$ is smooth at both endpoints. Every mark belongs to $\{(1,1),(1,-1)\}$. This last containment by itself allows a singleton.

The proof is organized by the terms of the equations. Sections 1–3 give the two possible marks in one argument. Sections 4–5 use the first moment in a pencil of planes to determine the actual extreme terms. Section 6 gives an example showing why these terms alone cannot enforce a second curve. Section 7 treats just the singleton, using additional normal information. It includes a small exact computation. No general exclusion of quartic surfaces is used.

## 1. Where the earlier argument used a second curve

Give $z,x,y,w$ weights $0,1,3,4$. The multiplicities $n_i$ are a different use of the word “weight”. Here an extreme means the lowest or highest nonzero weight component of an equation. All components vanish on each reduced curve since the torus preserves each curve separately. We make no invariance assumption on $Z$.

The quartic is irreducible. A factor of degree $j$ would meet the quintic in degree $5j$, necessarily divisible by four. The unique quadric through a given curve is $Q_q=xy-qzw$. Consequently no two distinct curves on our quartic can share the same $q$. Otherwise two curves of type $(3,1)$ would have to fit in a nonzero $(4,4)$ divisor on $Q_q$.

**The limit argument works for every support.** Take the torus limit of the quartic line together with the line of the quintic in the quotient by linear multiples of the quartic. This quotient is a vector bundle over the space of quartic lines, so the limit exists in its projectivization. At the limit take a weight representative of the nonzero quintic class. If the two forms have no common factor, their intersection is the flat limit by the Koszul resolution. Its support lies in the original reduced union since that union is fixed throughout the punctured family.

Such a proper pair of weight forms must avoid the two middle coordinate points. Each form can supply at most one of the two required pure powers of $x,y$, so the quintic has weight five or fifteen. All weight-five quintic monomials $x^5,z^2x^2y,z^3xw$ are divisible by $x$. Reversal gives a factor $y$ at weight fifteen. This would put a plane curve in the intersection, which is impossible. Thus the two limiting forms share a factor. The extreme quartic is reducible because the quintic class modulo it is nonzero.

The first use of a second curve was the **next** inference. If two distinct marks are present and a reducible extreme has two quadratic factors, those have to be the two distinct component quadrics. At one mark $QB$ works with any weight quadric $B$. A plane times a cubic could equally well be a plane times $Q$ times another plane. There is also a loss of rank when comparing the intervening weights. For example weight eight gives a binary quadratic in $xy,zw$. One mark imposes one condition, two distinct marks impose two.

## 2. What the ideal determines

Normalize one curve to $C=C_{1,1}$ and write
$$
Q=xy-zw,\quad H=z^2y-x^3,\quad K=zy^2-x^2w,\quad J=y^3-xw^2 .
$$
Write $S_d$ for the space of forms of degree $d$. We have direct sums
$$
I_C(3)=QS_1\oplus\langle H,K,J\rangle,\qquad
I_C(4)=QS_2\oplus HS_1\oplus JS_1 .
$$
In particular the dimensions are seven and eighteen. To see this, use the Segre chart on $Q$ with $z=1,w=xy$. Here $C$ is $y=x^3$. After dividing by $y-x^3$, the restrictions of the cubics $H,K,J$ are $1,y,y^2$. These span the residual system of bidegree $(0,2)$. For quartics the residual system has bidegree $(1,3)$, with basis
$$
1,x,y,xy,\ y^2,xy^2,y^3,xy^3 .
$$
The first and last four are the restrictions of linear multiples of $H$ and $J$ after division. The kernel of restriction to $Q$ consists of multiples of $Q$.

For any arrangement, in any degree, the monomial $z^a x^b y^c w^e$ of weight $j=b+3c+4e$ restricts on $z=1$ to $r^j U_i^c V_i^e$. The kernel of the evaluation matrix $(U_i^c V_i^e)_{i,(a,b,c,e)}$ at each weight is the full space of equations of that weight on the reduced union. This uses the parameter points, with no scheme multiplicities.

On our one normalized curve every quartic has the unique expression
$$
F=LH+MJ+BQ
$$
with $L,M$ linear and $B$ quadratic. Similarly $G=AH+EJ+TQ$ with $A,E$ quadratic and $T$ cubic, though the quintic expression need not be unique. On the other candidate $C_-=C_{1,-1}$ the two cubics $H,J$ vanish and $Q$ does not vanish identically. Thus a second component is equivalent to
$$
B\in kQ_-,\qquad T\in I_{C_-}(3),\qquad Q_-=xy+zw.
$$
For the reduced pair the cubics are exactly $\langle H,J\rangle$ and the quartics are $HS_1\oplus JS_1\oplus kQQ_-$. Indeed the common cubic must lose the $K$ and $QS_1$ terms by evaluation on $C_-$, where their weights are disjoint. For a singleton the missing conditions above cannot be read off from one evaluation row.

## 3. Force the same two outer cubics without assuming two curves

We strengthen the weight test by using the limiting **scheme** in the open torus. There the coordinates are
$$
r=x,\quad u=y/x^3,\quad v=w/x^4\qquad (z=1).
$$
Only $r$ changes under the torus. The flat limit is invariant and is a product of $\mathbf G_m$ with a scheme of length five in $(u,v)$. Indeed an invariant ideal in $k[r^{\pm1},u^{\pm1},v^{\pm1}]$ is extended from the last two variables, and each orbit closure here has degree four. The projective flat limit has degree twenty and is supported on the original curves. Flatness prevents extra components outside that closed union, and the two endpoints contribute no degree. In particular both lowest forms, even when taken before cancelling multiples, vanish on this same length-five scheme. We are not identifying the flat limit with their scheme intersection.

Let $m$ be the least weight in $F$. A monomial of unique weight cannot occur by itself. Thus $m\ge3$.

* If $m=3$, necessarily $F_m$ is proportional to $zH$.
* If $m=4$, write $F_m=a x^4+bz^2xy+cz^3w$. If $ac\ne0$ this is irreducible, being primitive and linear in $w$. That is impossible by §1. The alternatives are $xH$ and $z^2Q$, up to scalars. In the latter case $F$ contains the line $L_0=\{y=w=0\}$ and is smooth at $p_0=[1:0:0:0]$. On $F$ near $p_0$, $x,y$ are parameters. The line meets each branch to order three. So $G|_{L_0}$ would have order $3\sum n_i=15$, exceeding its degree five.
* Suppose $m\ge5$. The line $L_0$ lies on $F$, and meets the whole support only at $p_0$. Thus $G|_{L_0}=\gamma x^5$, $\gamma\ne0$. There is no weight-three quintic term, and a weight-four term could only be a multiple of $z^3Q$.

To eliminate that last possibility, assume it occurs. Then $G=0$ is smooth at $p_0$ with local coordinates $x,y$. On this surface the equation of $F$ is a unit times $\prod_i(y-U_i x^3)^{n_i}$. In the plane $w=0$ the equation of $G$ has a branch
$$
y=x^4(\eta+O(x)),\qquad \eta\ne0.
$$
Indeed substitute $y=x^4 h$ and divide by $x^5$. At $x=0$ the result is $\gamma$ plus a nonzero multiple of $h$. On this branch $F$ must have order fifteen. But its restriction to $w=0$ consists of monomials $x^b y^c$ of distinct orders $b+4c$, with $b+c\le4$. The only possible tie involves $x^4,y$, both absent. None has order fifteen. The restriction cannot be zero by irreducibility. This is a contradiction.

Hence $G$ has least weight five. On the open torus its lowest equation is the line
$$
\gamma+\beta u+\delta v=0,\qquad\gamma\ne0 .
$$
The polynomial $F_m(1,1,u,v)$ has total degree at most four. Its restriction to this line vanishes on a scheme of length five. It must vanish on the entire line, even if all five units of length are concentrated at one point.

If $\delta\ne0$, the line pulls back on the open torus to the irreducible quartic $\gamma x^4+\beta z^2xy+\delta z^3w$. It must divide $F_m$, forcing $m=4$, impossible. Thus the line is $u=1$ since the normalized mark is present. Its closure gives $H$. So the least term is $yH$ or $wH$, and $G_5$ is proportional to $x^2H$.

In every case the least quartic term is a coordinate times $H$, and all $U_i=1$. Reverse the four coordinates to obtain the other end. The reversed parameters are $U'_i=V_i^2/U_i^3$, $V'_i=V_i^3/U_i^4$. The greatest term is a coordinate times $J$, and all $V_i^2/U_i^3=1$.

**Conclusion so far.** Every mark is $(1,1)$ or $(1,-1)$. In particular $M_1=\sum n_i/V_i$ is an odd integer, hence nonzero. No assumption on the number of distinct marks has been made. The rest of the endpoint argument uses this nonvanishing.

## 4. A plane pencil that measures the first moment

Let $\Pi_\lambda$ be $w=\lambda y$. Its intersection with each $C_i$ consists of $3p_0$ and the moving point
$$
R_i(\lambda):\quad x=\lambda/V_i,\qquad y=(\lambda/V_i)^3,\qquad z=1.
$$
At zero the moving points specialize to $p_0$. Their speeds in the $x$ coordinate, counted with multiplicity, sum to $M_1$. The intersection of $F,G$ on this plane has cycle $15p_0+\sum n_i R_i(\lambda)$, with the two contributions combined when $\lambda=0$.

Here is the elementary variation argument used twice below. Work over a neighborhood of $\lambda=0$. Suppose a rational function on a family of curves is regular and invertible away from specified smooth sections, with no vertical divisor. If its central restriction has zero divisor on the integral projective central curve, including no poles, that restriction is a nonzero constant $c$. Then $(f-c)/\lambda$ on the central curve defines a rational function regular away from the specified points. Locally where the total family is smooth and the marked sections meet, use a relative parameter $x$ with the fixed section $P$ at $x=0$. A divisor $\sum n_i(R_i-P)$ contributes the factor
$$
\prod_i\left(1-\frac{\lambda}{V_i x}\right)^{n_i}
=1-\lambda M_1/x+O(\lambda^2).
$$
Thus the first variation has at most a simple pole at $P$, with nonzero principal part if $M_1\ne0$. Any regular unit factor contributes only a regular term after normalization. At another group of colliding sections with net coefficient zero, the variation likewise has at most a simple pole. These statements require smoothness only near the moving sections. Away from them the displayed functions below are ratios of units, so the variation is regular even if the central curve is singular there.

### 4a. Excluding $F_m=yH$

Up to scaling the plane quartic is $y S_\lambda$, where $S_\lambda$ is cubic. On $y=0$, $S_\lambda$ is a nonzero multiple of $x^3$ near $\lambda=0$. Indeed only $x^3y,x^3w$ can contribute, and the first coefficient is nonzero. The central cubic is smooth at $P=p_0$ since it has the term $z^2y$. It is integral since every component has to meet the line $y=0$ and there is just one smooth point of intersection, counted with multiplicity three. These properties persist near zero.

The removed line accounts for $5P$ of the quintic cut. Thus $G$ cuts $10P+\sum n_iR_i$ on the cubic, whereas $y^5$ cuts $15P$. Their ratio has divisor $\sum n_i(R_i-P)$. Its first variation would give a function with a single simple pole on the integral plane cubic. This is impossible. Its dualizing sheaf is trivial, so Riemann–Roch gives $h^0(\mathcal O(P))=1$. The first moment would have to vanish.

### 4b. Excluding $F_m=xH$

Scale the lowest form to $xH$. The plane quartic has an ordinary node at $p_0$ for $\lambda$ near zero. At zero the quadratic part is $y(x+b y)$ in $z=1$. Blow up this point in the planes. On the strict transforms $B_\lambda$ denote the two branches by $P,Q'$ with $P$ tangent to $y=0$. The coordinate $x$ is a parameter on $P$ and the moving points approach that branch. The line $y=0$ cuts $3P+Q'$ since its original intersection with the quartic has length four at the node.

Let $j$ be the order of $G$ at the transverse branch $Q'$. It equals one or two.

* If the weight-three term of $G$ occurs, its linear part at $p_0$ is proportional to $y$. Then $j=1$.
* Otherwise subtract appropriate multiples $zF,xF$ to remove weights four and five successively. This is possible because on the torus the lowest equation of $F$ is $u-1$ up to a scalar, and a linear equation in $1,u,v$ containing a scheme of length five on that line must vanish on the line. The remaining quintic has weight at least six. Its quadratic part at $p_0$ is a nonzero binary quadratic in $y,w$. Indeed the plane $x=0$ cuts length five at $p_0$, which is impossible if the orders of the plane equations are at least two and three. Thus on the transverse branch $j=2$ for general $\lambda$.

This order cannot jump at zero. Near $Q'$ the total family of strict transforms is smooth. The only possible horizontal zero of $G$ there is $Q'$ itself since all $R_i$ approach $P$. A vertical zero divisor would put an entire component of the central plane quartic in $G$, which contradicts the prescribed support. This proves the assertion including at zero.

The central strict transform is integral. Every plane component must meet $G$, hence passes through the node. A separate component on the transverse branch would have intersection number $j=1$ or $2$ with the quintic, impossible for a plane component of positive degree. The ordinary node also rules out repeated components.

On the blown-up plane let $L$ be the pullback of a line and $E$ the exceptional divisor. The strict transform has class $4L-2E$, arithmetic genus two, and dualizing class $(L-E)|_{B_0}$ by adjunction. The pencil of lines through the node gives the base point free canonical pencil, of degree two. In particular $2P$ is a canonical divisor, and the two branches have different canonical images because the tangent lines differ.

The divisor of $G/y^5$ on $B_\lambda$ is
$$
\sum_i n_i(R_i-P)+(5-j)(P-Q').
$$
At zero, $j=2$ would give $3Q'\sim3P$. But $h^0(3P)=h^0(2P)=2$ by Riemann–Roch, so every divisor in $|3P|$ contains $P$.

If $j=1$, then $4Q'\sim4P$ at zero. Since $h^0(4P)=3$, all sections of $4P$ come from quadratics in the canonical pencil. Thus $Q'$ is a ramification point too. Denote by $Q''$ the other point in the canonical fiber through $Q'$ in the family. It specializes to $Q'$ at zero. This section is obtained by removing $Q'$ from the degree-two fiber of the moving tangent line. If $\ell$ denotes that tangent line at the transverse branch, $\ell/y$ has divisor $Q'+Q''-2P$. Hence
$$
f=\frac{G}{y^5}\left(\frac{\ell}{y}\right)^2
\quad\text{has divisor}\quad
\sum_i n_i(R_i-P)-2(Q'-Q'').
$$
The first variation on $B_0$ has at most simple poles at $P,Q'$, with nonzero principal part at $P$. But $h^0(\mathcal O(P+Q'))=1$ by Riemann–Roch since $P+Q'$ is not a canonical fiber. Again the first moment would have to vanish. The argument avoids any smoothness assumption on the rest of the curve.

## 5. The remaining possibility $F_m=wH$

Here $m=7$ and $G_5$ is proportional to $x^2H$. Normalize these two coefficients. Substitute $(z,x,y,w)=(1,r,r^3u,r^4v)$. Then
$$
r^{-5}G=u-1+\sum_{i>0} r^i g_i(u,v).
$$
Solve recursively for $u=U(r,v)\in k[v][[r]]$, $U(0,v)=1$. The coefficient of $u$ at order zero is one. Put
$$
A(r,v)=r^{-7}F(1,r,r^3U(r,v),r^4v).
$$
Every coefficient $A_i(v)$ must be divisible by the same polynomial $\prod_i(v-V_i)^{n_i}$ of degree five. Indeed $U(r,V_i)=1$ by uniqueness. Over $k((r))$, in the completed local ring at $v=V_i$, the substitution parametrizes the smooth branch of $G$ and $F$ has order $n_i$ on it. Vanishing of the corresponding jets in $v$ holds coefficient by coefficient in $r$.

For a term $r^i v^j$ use the auxiliary integer $2i-3j$. Every term of $U$ has this integer at least $-1$. To see it, iterate the equation for $U$ starting with $1$. A term $r^i u^a v^b$ in the sum has $3a+4b\le5+i$ and $2i-a-3b\ge-1$ for $i\ge1$. The latter follows directly for $i=1,2$ and from $a+3b\le3(5+i)/4$ for $i\ge3$. Substitution preserves the bound.

For $A$ the constant-weight expression $v(U-1)$ has bound $-4$. All higher terms obey the same bound since $3a+4b\le7+i$ gives $2i-a-3b\ge-4$ for $i\ge1$. Hence $\deg A_i\le\lfloor(2i+4)/3\rfloor$. For $0\le i\le5$ this is at most four. All six coefficients must therefore vanish.

Set $v=0$. On the plane $w=0$ the only possible quartic monomials left are $x^2y^2,zy^3,xy^3,y^4$, of distinct weights $8,9,10,12$. Since $U(r,0)=1+O(r)$, their first nonzero term could not cancel. Vanishing through order five after division by $r^7$ forces $w\mid F$, impossible.

This leaves $F_3$ proportional to $zH$. Reversing coordinates leaves $F_{13}$ proportional to $wJ$. All these deductions have used the same argument for any number of components.

## 6. What the extreme terms cannot see

Compare these two quartics with the same quintic,
$$
\begin{aligned}
F&=zH-wJ+Q(xy+zw),\\
\widetilde F&=F-Q^2=zH-wJ+2zwQ,\\
G&=(x^2+yw)H+(y^2+zx)J.
\end{aligned}
$$
Only weight eight changes. Both quartics have the same two extreme terms, the same restriction to $Q$ and identical first derivatives on $C$. In the affine Segre chart the restrictions of the quartics and quintic are
$$
(y-x^3)(1-xy^3),\qquad (y-x^3)(x+y^2)^2.
$$
The quartics are irreducible since on $Q$ they cut the sum of two irreducible graphs of types $(3,1)$ and $(1,3)$, neither of which has the type $(j,j)$ of a surface section. The quintic does not contain the second graph, so both pairs are proper.

The original pair contains $C_-$, whereas $\widetilde F|_{C_-}=-4r^8$ on $z=1$. The modified pair has a common point $[0:1:1:-1]$ off $C$. This is exactly how it escapes the hypotheses. It shows why even correct extreme terms, plus first jets along the chosen curve, do not by themselves certify the absence of residual curves.

## 7. Using the endpoint conclusion to test a singleton

Suppose now that the support consists solely of $C$. This is the case of interest for the set-theoretic complete intersection question. The rest of the argument uses the normal structure of the given pair in addition to its extreme terms. The input from §§3–5 is that **a defect cannot be at either endpoint**. It removes the need for a separate cuspidal quartic calculation and for the endpoint normal calculation. The remaining test ends on a trisecant line of the original quadric.

### 7a. Normal layers

The restriction of $F$ to $Q=V(xy-zw)$ contains $C$ exactly once, by its type $(4,4)$ and the type $(3,1)$ of $C$. Thus $F$ is smooth at the generic point of $C$. The generic transverse algebra of $Z$ is curvilinear of length five. In this section use $K$ for the ideal of $C$ in $\mathcal O_Z$, and $P_i$ for the saturation of $K^i$ in $\mathcal O_Z$, obtained by intersecting its generic fiber with $\mathcal O_Z$. We have $P_0=\mathcal O_Z$, $P_1=K$, $P_5=0$ by purity. Each $E_i=P_i/P_{i+1}$ is a line bundle on $C$ for $0\le i\le4$. In this part line bundle degrees are on $\mathbf P^1$, so an ambient twist by $j$ adds $4j$.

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

At a point where either surface is smooth, the intersection on that smooth surface is locally the Cartier divisor $5C$. The products of successive layers are then surjective. In particular every point of $D$ is singular on both surfaces. By the extreme terms, all of $D$ is in the open orbit of $C$.

On a base chart take transverse coordinates $e,m$ given by an invertible linear combination of $u,v$ over the chart, with $e$ projecting to a frame of $\mathcal L$ and $m$ projecting to zero. Over the generic point, modulo $P_4$, write
$$
m=\phi(x)e^2+\psi(x)e^3.
$$
At a point of multiplicity $j>0$ in $D$, $\phi$ has pole order $j$ and $\psi$ has pole order at most $3j$. Indeed $E_2$ is generated by $m,e^2$. The latter vanishes to order $j$, so $m$ generates there. For a local parameter $h$ the difference $h^jm-(h^j\phi)e^2$ belongs to $P_3$. Its class in $E_3$ is $h^j\psi e^3$, where $e^3$ has order $2j$ by the layer formula. This proves the bound. Away from $D$ the powers of $e$ are local frames of the layers and both coefficients are regular.

### 7b. Constant direction

Write the images of $u,v$ as $a e,b e$ at first order, with constant $a,b$. Set $m=a v-bu$ and use $m'=a v'-b u'$ on the other chart. The torus $(x,y,w)\mapsto(\xi x,\xi^3 y,\xi^4 w)$ reduces the choices to $(1,0),(0,1),(-1,1)$. Use the same constant complement on both charts. The quadratic transition gives
$$
\phi_\infty(1/x)=x^7(\phi(x)+P(x)),\qquad
P=x^7[E^2](a v'-b u')\big|_{u=aE,\ v=bE}.
$$
Here $[E^i]$ takes a Taylor coefficient. Let $d(x)$ be a cubic section cutting $D$, including any zero at infinity. The finite poles force $d\phi$ to be a polynomial. The pole bound at infinity gives $d(\phi+P)=O(x^{-4})$ in Laurent series there. Thus $dP$ has zero coefficients at $x^{-1},x^{-2},x^{-3}$ and $d\phi=-(dP)_{\ge0}$.

For the two axes $P$ is $3/x^5$ and $3/(8x^2)$ respectively. In the first case the missing coefficients imply $\deg d\le1$, in the second $x^2\mid d$. For $(-1,1)$ they give $d$ proportional to $x(x+2)$ as an affine polynomial. In all three cases the degree-three divisor hits an endpoint, a contradiction.

### 7c. Moving direction

Here the single defect is an interior point $p$. Use the torus to set $p=1$. In the Taylor formulas below $P,Q,R,T,J$ denote Laurent coefficients, independently of the earlier surface notation.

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
Terms are retained through weights $3,2,1$ respectively with $e$ of weight one and $m$ of weight two. These expansions are computed directly from §7a in the function `check_linear`.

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
In particular $L_1=d(2ad+12b^2+16bc+9c^2)/8$, so $d\ne0$. Scale the quotient to $d=1$. Since $h^3\psi$ is a polynomial and $\psi_\infty$ is regular at infinity, set $H_*=\Delta h^3 S$. The relation $\Delta h^3\psi+H_*=O(x^{-7})$ implies
$$
[x^{-i}]H_*=0\qquad(1\le i\le6).
$$
Only the **two outside coefficients** $i=1,6$ are needed. These are normal transition conditions beyond the extreme components of the original defining equations.

Here is the precise computer-assisted step. In $\mathbf Q[a,b,c,t]$, after $d=p=1$, use the ideal generated by
$$
L_2-L_1,\quad L_3-L_2,\quad [x^{-1}]H_*,\quad [x^{-6}]H_*,\quad t\Delta L_1-1 .
$$
The accompanying verifier checks that $(a-1/2)^3,(b-1/4)^3,(c-1/2)^3$ reduce to zero by a Gröbner basis. Therefore the sole possible geometric values are
$$
(a,b,c,d)=(1/2,1/4,1/2,1).
$$

### 7d. A trisecant forced by the ideal

Return to $Q=xy-zw$. To first order in $e$ the chosen normal direction has $u=(a+bx)e,v=(c+dx)e$. Consequently
$$
Q=-u-\tfrac12 xv=-\tfrac12(x^2+x+1)e\pmod{e^2}
$$
along the double. At the two primitive cube roots of unity the extra normal direction lies in the tangent plane of the quadric. The first derivatives of both equations annihilate this direction as well as the tangent to $C$, and hence vanish on that tangent plane. At $x=1$ both surfaces are singular because of the defect.

On the affine chart of the quadric write
$$
F|_Q=(y-x^3)R(x,y),\qquad G|_Q=(y-x^3)S(x,y).
$$
The residual bidegrees are $(1,3)$ and $(2,4)$. The three derivative conditions say precisely that $R(x,1),S(x,1)$ vanish at all three roots of $x^3=1$. Their respective degrees in $x$ are at most one and two. They vanish identically. Thus the entire ruling line
$$
y=z,\qquad w=x
$$
lies on both surfaces, contradicting the support. Geometrically, the defect point and the two quadric contacts fill one fiber of the degree-three ruling map of $C$.

This last step uses information that the two extreme components alone did not supply. In particular it gives no automatic classification in higher bidegrees.

## Sources and verification

* [Hassett, Hyeon and Lee, Theorem 3, on flat limits and initial ideals](https://www.math.brown.edu/~bhassett/papers/GroebnerGIT/stabcomp30.pdf#page=16). The limit is taken for the ideal, and individual lowest forms are equations on it.
* [Macaulay2, the example of the smooth rational quartic](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/_monomial__Curve__Ideal.html) gives the standard four generators. Section 2 derives the low-degree spaces by restriction.
* [Stacks Project, Lemma 53.5.2](https://stacks.math.columbia.edu/tag/0BS6) for Riemann–Roch on proper equidimensional Gorenstein curves. The plane curves and divisors on the blown-up plane used here are locally hypersurfaces.
* [Bănică–Forster, §3](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) and [Manolache](https://arxiv.org/abs/0706.2204) for multiple-curve filtrations and duality.
* [Djaljapayan, Theorem 1.1](https://arxiv.org/pdf/2612.26121#page=2) states a stronger singleton exclusion for any smooth rational quartic in characteristic zero whenever one equation has degree at most four. This is context for the problem. The proof here does not invoke that theorem.
* Run `python3 check_extreme_weights.py` with SymPy and assertions enabled. It checks the perturbation, the constant-direction coefficient restrictions and the moving-direction elimination. The geometric arguments are given in the text.
