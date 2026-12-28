# Collision moments of marked quartic arrangements

*STCI research note · 20 December 2026 · Algebraically closed field of characteristic zero*

A collision in one pencil draws a curve in the **opposite** endpoint plane. When that collision forces a factor of one defining equation, the other equation cuts out the entire weighted group on this curve. Several such groups have to come from a single polynomial. In particular, knowing one group can determine all the others.

The statements below concern the framed pencils. We keep a common pencil parameter and affine scale within each end. All multiplicities refer to cycles unless a local length is specified.

## 1. Inputs and the question

For a proper intersection $Y=V(F_a,G_b)$ in $\mathbf P^3_{[z:x:y:w]}$ with $a\le b$, suppose the entire fundamental cycle is

$$
[Y]=\sum n_i[C_i],\qquad C_i=[1:t:u_it^3:v_it^4],\qquad
u_i v_i\ne0,\quad 4\sum n_i=ab .
$$

The pairs $(u_i,v_i)$ are distinct. Put $q_i=u_i/v_i$ and use the two frames
$$
 (u_i^+,v_i^+)=(u_i,v_i),\qquad
 (u_i^-,v_i^-)=(v_i^2/u_i^3,v_i^3/u_i^4),\qquad h_i^\pm=1/v_i^\pm.
$$
Both ratios $u_i^\pm/v_i^\pm$ equal $q_i$. The moving marks are
$\tau_i^\pm(S)=q_i+S h_i^\pm$, with anchors $0,\infty$. For example, substituting in $z^2(w-y)-Sx^3$ leaves one residual mark at $\tau_i^+(S)$ after the two ends are removed. Reversing $[z:x:y:w]$ gives the other pencil.

**Existing results.** [Urzúa, Theorem 4.1 and Corollary 4.3](https://arxiv.org/pdf/0910.4928) give the line model for primitive arrangements of $d\ge3$ sections of $(\mathbf P^1,\mathcal O(1))$ with empty common intersection. Here one includes the zero section. When all the sections pass through the same point, the framed expressions still make sense and the stabilized moduli map is constant.

The project's [reduced realization criterion](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/transverse_chow_moment_realization.md) tests the two evaluation systems and properness. Its [fixed cubic calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_realization_moment_separation.md) and [quartic calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/invariant_quartic_spectral_image.md) already describe individual restrictions. The latter gives the exact invariant $(4,b)$ spectral image for $b\ge6$, and the actual image there with at least three distinct spectral roots. The [relative conductor calculation](https://github.com/markluxton1/STCI/blob/main/research/investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md) identifies the value and derivative conditions even as the branches merge. For general background on these subalgebras see [Grönkvist, Leffler, Torstensson and Ufnarovski](https://arxiv.org/abs/2107.11916).

The question here is when a collision in a pair of *arbitrary* degrees forces one of these restrictions, and how the restrictions fit together. The arguments below give necessary conditions without an invariant-ideal hypothesis and a converse when the detected factors fill an equation. The general problem with undetected residual factors remains open in this analysis.

## 2. Which collisions force equations?

Work in the plus frame and omit the sign. For each affine line
$$
 L:\ Au+Bv=1
$$
take all labels on it. The equation of the line is equivalent to
$$
 \boxed{ h_i=Aq_i+B,\qquad \tau_i(S)=(1+AS)q_i+BS. }
$$
For $A\ne0$ this is a simultaneous collision at $S_0=-1/A,\ T_0=B S_0$. For $A=0$ the sections collide at infinity in the coordinate $T/S$. The $q_i$ within a group are distinct. The case $B=0$ is precisely a group whose pairwise cross ratios with the anchors stay constant. The corresponding $u_i$ all equal $1/A$.

The locus swept out by the translates on $L$ has irreducible equation
$$
 D_L=\begin{cases}
 x^3-Az^2y & B=0,\quad d_L=3,\\
 x^4-Az^2xy-Bz^3 w & B\ne0,\quad d_L=4 .
 \end{cases}
$$
This follows by substitution and primitivity of the equation, linear in $y$ or $w$. For a collision at $S=0$ the line instead goes through the origin, and $q_i=c$ gives the quadric $xy-czw=0$. All these descriptions reverse at the other end.

At a label on $L$ let
$$
 e_{i,L}=\operatorname{length}\bigl(\mathcal O_{Y,\eta_i}/(D_L)\bigr),
 \qquad E_L=\sum_{i\in L}e_{i,L},\qquad k_L=\#\{i\in L\}.
$$
Here $\eta_i$ is the generic point of $C_i$. Equivalently $e_{i,L}$ is the minimum of the orders of the two restrictions on the smooth torus of $D_L$, with the zero restriction assigned infinite order. Thus $1\le e_{i,L}\le n_i$. The distinction matters even for powers of reduced equations.

**Forcing rule.** If $4 E_L>a d_L$, then $D_L\mid F$. In particular the visible test $4k_L>a d_L$ suffices. Otherwise a proper intersection of $D_L$ with $F$ would already have degree at least $4 E_L$. Once forced, $D_L\nmid G$ and
$$
 [V(D_L,G)]=\sum_{i\in L}e_{i,L}[C_i],\qquad E_L=d_L b/4 .
$$
Indeed this intersection is contained in $Y$, every listed support on $D_L$ occurs, and the generic lengths are precisely the orders of $G|_{D_L}$. A forced cubic requires $4\mid b$. If $D_L^r\mid F$ its contribution is $r e_{i,L}$, by additivity of intersections. Dividing $F$ by the factor removes exactly this subcycle. If a positive degree remains, the residual pair is still proper. This is a geometric instance of forgetting labels or lowering their weights.

| Event in the pencil | Visible sufficient threshold | Mass of one forced factor |
|---|---:|---:|
| Collision with zero, $B=0$ | $k_L>3a/4$ | $3b/4$ |
| Other collision with $S_0\ne0$, including parameter infinity | $k_L>a$ | $b$ |
| Equal spectral value at $S=0$ | $k_L\le\lfloor a/3\rfloor$ is necessary | No quadric factor possible |

For the last row, the quartics are all of one ruling type $(1,3)$ on the same smooth quadric. A multiple of the hyperplane class $(1,1)$ cannot be a positive sum of them. Thus the quadric cannot divide either equation. Restricting $F$ gives the stated bound, also valid for the sum of the analogous cut lengths.

**Sharper reduced rule.** If every $n_i=1$, purity gives reducedness and the ideal is invariant. Choose eigenform generators. On $z=w=0$ they restrict to two monomials with no common zero, thus to pure powers $x^d,y^f$ after orientation. Here $(d,f)$ is a permutation of $(a,b)$. The first equation has weight $d$, so on the orbit torus, after removing $t^d$, its terms are $u^r v^s$ with $3r+4s\le d$. Its restriction to $L$ has degree at most $\lfloor d/3\rfloor$ in $u$ when $B\ne0$, or $\lfloor d/4\rfloor$ in $v$ when $B=0$. Hence

$$
\begin{array}{lll}
 B\ne0: & k_L\le\lfloor d/3\rfloor &\text{or } k_L=f,\\
 B=0: & k_L\le\lfloor d/4\rfloor &\text{or } k_L=3f/4 .
\end{array}
$$

Exceeding the first bound forces the factor in that generator. At the opposite end exchange $d,f$. The eigenform argument uses the diagonal torus action on the minimal generators, as in the [invariant degree theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/invariant_translated_cycle_degree_types.md). For a moving nonreduced ideal use the general thresholds above.

## 3. One equation on the opposite plane

Let $X=1/q$. On $L$, $1/u=A+BX$. The opposite endpoint coordinates trace the curve
$$
 \psi_L(X)=(U,V)=\bigl(X^2(A+BX),\,X^3(A+BX)\bigr).
$$
Write $R_b=\langle U^r V^s:3r+4s\le b\rangle$. The following is the simultaneous restriction test.

**There is a single $H\in R_b$ with $H(0,0)=1$ such that for every plus collision**
$$
 P_L(X):=\prod_{i\in L}(1-q_i X)^{e_{i,L}}
 \quad\text{divides}\quad H(\psi_L(X)).
 \tag{1}
$$
**For every factor $D_L\mid F$ there is equality.** The same statement holds in reverse, with a polynomial in the first endpoint plane.

*Proof.* The $y$-vertex lies off $Y$. Select $G$ if its $y^b$ coefficient is nonzero, and otherwise use $y^{b-a}F$. Scale to make this coefficient one. Extract the weight-$3b$ part for weights $(0,1,3,4)$. Its monomials are precisely
$$
 x^r z^s y^{b-3r-4s}w^{2r+3s},\qquad 3r+4s\le b.
$$
After division by $y^b$ these give $U^r V^s$. To see why extraction works, restrict first to $D_L$ on the torus using independent $t,X$. Vanishing to order $e_{i,L}$ at $X=1/q_i$ over $k(t)$ implies the same divisibility in each power of $t$, since those powers are linearly independent over $k$. All denominators in $X$ are units at the marked values. This proves (1), even if the original ideal moves.

For $B\ne0$ the right side has degree at most $b$. For $B=0$ its degree is at most $\lfloor3b/4\rfloor$, by $2r+3s\le3(3r+4s)/4$. When $D_L\mid F$, the mass in §2 exhausts the degree and the two constant terms are one. In this case $G$ itself supplied the $y^b$ term. This proves the assertion.

This also gives an intrinsic test at an unforced collision where the cut lengths are unknown. One may first replace all $e_{i,L}$ by $1$ to obtain necessary linear conditions. A group filling the degree bound then has all $e_{i,L}=1$ and equality in (1). Such equality alone need not put $D_L$ in the original equation.

## 4. What the logarithmic differential measures

In this section assume equality in (1). Write $H=1+c_{10}U+c_{01}V+\cdots$, $m_L=E_L$, $p_j(L)=\sum_{i\in L}e_{i,L}q_i^j$. Since
$$
 -X\,\partial_X\log P_L=\sum_{j\ge1}p_j(L)X^j,
$$
comparison through order three gives
$$
 \boxed{p_1=0,\qquad p_2=-2A c_{10},\qquad
                  p_3=-3(B c_{10}+A c_{01}).} \tag{2}
$$
The coefficients $c_{10},c_{01}$ have to work simultaneously on every such group in the same pencil. For a group with constant cross ratios and $u_i=u_*$ this means $u_*p_2$ and $u_*p_3$ are independent of the group. More generally, for every finite collision away from $S=0$,
$$
 S_0 p_2(L)=2c_{10},\qquad S_0 p_3(L)=3(c_{01}-T_0c_{10}).
$$

### A direct balance of spreads

Use probabilities $e_{i,L}/m_L$ on a group. The mean of $q$ is zero and the mean of $h$ is $B$. Put $D_q=\sum e_{i,L}q_i^2$ and $D_h=\sum e_{i,L}(h_i-B)^2$. For $c_{10}\ne0$,
$$
 D_h=A^2D_q=\frac{D_q^3}{4c_{10}^2}.
$$
Thus among real groups of equal mass cut by the same equation, the standard deviations satisfy $\sigma_h=m_L\sigma_q^3/(2|c_{10}|)$. A wider distribution of exceptional markings goes with a wider spectrum in this setting. In complex coordinates these are algebraic moments, so no assertion about Euclidean spread follows. No such constraint applies to free point choices.

### The exceptional curve

For $A\ne0$ use $\xi=(T-T_0)/(S-S_0)$. The pole positions on the exceptional curve are $h_i=B+Aq_i$. With $Q_L(W)=\prod(W-q_i)^{e_{i,L}}$ the differential on the group is
$$
 d_T\log\prod(T-\tau_i(S))^{e_{i,L}}
 =d_T\log Q_L\!\left(\frac{T-BS}{1+AS}\right).
$$
Every zero $z$ of $d\log Q_L$ therefore gives the exceptional zero $B+Az$, with multiplicity. The tail carries $k_L-1$ zeros. The other groups' terms tend to zero on this tail. If the actual cycle assigns larger weights, this formula with $e_{i,L}$ describes the subcycle selected by the factor. For the full differential replace those weights on the tail by $n_i$. At parameter infinity the analogous tail positions are the $q_i$ themselves.

When $AB\ne0$, the two values $0$ and $\lambda=-A/B=1/T_0$ map to the same point $(0,0)$ of the opposite plane. Hence $P_L(\lambda)=1$. Since $h_i/B=1-q_i/T_0$,
$$
 \boxed{\sum_{i\in L}e_{i,L}h_i=m_L B,\qquad
        \prod_{i\in L} h_i^{e_{i,L}}=B^{m_L}.} \tag{3}
$$
For real marks the ratios $h_i/B$ cannot all be positive. They would have arithmetic and geometric means one, forcing every $q_i=0$. In fact the total weight on the negative side is positive and even. Thus $T_0$ lies strictly between the extreme $q_i$. For $A=0$, (2) forces $p_2=0$, impossible for a nonempty real group of nonzero spectral marks.

For completeness, the remaining individual condition for $AB\ne0$ is
$$
 \frac{P_L'(\lambda)}{P_L(\lambda)}
 =\lambda p_2(L)+\frac{\lambda^2}{3}p_3(L).
$$
It follows by differentiating $H\circ\psi_L$ at $\lambda$ and using (2). Equivalently the logarithmic derivative of $Q_L$ at the collision value is
$$
 \frac{Q_L'(T_0)}{Q_L(T_0)}
 =\frac{m_L}{T_0}-\frac{p_2(L)}{T_0^3}-\frac{p_3(L)}{3T_0^4}.
$$
These individual value and derivative equations recover the project's conductor test. The extra requirement here is simultaneous extension across different groups.

### What the exceptional zeros alone recover

Suppose $A\ne0$. Write $\xi_j$ for the exceptional zeros of the group differential, with multiplicity. Comparing the expansion at infinity of the two sides of
$$
 \sum_i\frac{e_{i,L}}{W-(h_i-B)}
 =m_L\frac{\prod_j(W-(\xi_j-B))}{\prod_{i\in L}(W-(h_i-B))}
$$
gives
$$
 \sum_{i\in L}(h_i-B)^2-\sum_j(\xi_j-B)^2
 =\frac{2D_h}{m_L}=\frac{4c_{10}}{m_L S_0^3}.
$$
The denominator uses each distinct pole once. To check the comparison, multiply by $W/m_L$ and take the formal logarithm. The linear term vanishes by centering, and the $W^{-2}$ coefficient on the left is $D_h/m_L$.

For simple cuts $e_{i,L}=1$ and $k_L>2$, put $k=k_L$. Eliminating the poles gives
$$
 \boxed{\frac{k}{k-2}\, S_0^3\sum_j(\xi_j-B)^2=2c_{10}.}
$$
Thus **the exceptional zero divisors alone must agree on a single coefficient** across all these collisions in one framed pencil. For a reduced arrangement the weights of these differentials are the actual residues.

There is more when $B\ne0$. Set $z_j=(\xi_j-B)/A$. For simple cuts, $Q_L'$ has degree $k-1$, leading coefficient $k$, and precisely these roots. The usual ambiguity in taking an antiderivative disappears because $P_L(1/T_0)=1$ fixes $Q_L(T_0)=T_0^k$. In characteristic zero,
$$
 \boxed{Q_L(T)=T_0^k+k\int_{T_0}^T\prod_{j=1}^{k-1}(w-z_j)\,dw.}
$$
The integral is polynomial antidifferentiation. Its roots give all the $q_i$, hence $h_i=Aq_i+B$ and $(u_i,v_i)=(q_i/h_i,1/h_i)$. This reconstructs the unordered group from the framed collision and its zero divisor, subject to the remaining realization tests. With repeated cuts, $Q_L'$ also contains the factors $(T-q_i)^{e_{i,L}-1}$, so the same reconstruction from just the zeros is unavailable.

For example, take $F=x^4-z^2xy-z^3w$ and $G=y^4-zw^3$. Here $A=B=1$, $S_0=T_0=-1$ and $H=1-V$. The three exceptional zeros satisfy $4(\xi-1)^3=1$. Starting with just this zero divisor and frame, integrate $4T^3-1$ from $-1$ and add $1$. This recovers $Q_L(T)=T^4-T-1$, with four simple roots avoiding $0,-1$. Substitution confirms $P_L=1-X^3-X^4=H\circ\psi_L$. The factor is given in this example, so the strict numerical forcing threshold is unnecessary.

At a collision with the zero anchor ($B=0$), a cubic factor has $k=3b/4$ for simple cuts. The integration constant $Q_L(0)$ is the top coefficient of $P_L$ and equals $c_{0,b/4} A^{b/4}$, by the single highest monomial $V^{b/4}$. Across all such cubics one common scalar remains. Varying that coefficient alone changes none of their derivative polynomials. Other collision types can still constrain the scalar.

## 5. How much of the arrangement does one group determine?

Fix distinct lines $L_1,\ldots,L_r$ of one orientation. In the opposite plane the kernels of restriction to their parametrizations are generated by
$$
 K_L=\begin{cases}
 U^3-A V^2 & B=0,\\
 U^4-AUV^2-BV^3 & B\ne0 .
 \end{cases}
$$
On $U\ne0$ substitute $X=V/U$ to get the graph $U=X^2(A+BX)$. Neither polynomial has a factor $U$, proving the kernel claim. The $K_L$ are distinct irreducibles. For weights $3,4$ on $U,V$, each has weighted degree $3d_L$.

Put $D=\sum_j d_{L_j}$ using each distinct factor once, and $N(b)=\#\{(r,s)\in\mathbf N^2:3r+4s\le b\}$, with $N(b)=0$ for $b<0$ and $R_b=0$ there. Unique factorization and additivity of weighted degree give
$$
 \ker\bigl(R_b\longrightarrow\bigoplus_j k[X]\bigr)
   =\bigl(\prod_j K_{L_j}\bigr)R_{b-3D}.
$$
For a nonempty list of lines, the affine space of simultaneous restrictions normalized at zero consequently has dimension
$$
 \boxed{N(b)-1-N(b-3D).} \tag{4}
$$
This counts tuples of polynomials at fixed lines, before imposing root multiplicity strata or dividing by changes of frame.

**Determination.** As soon as the known full restrictions have $3D>b$, they determine $H$ uniquely, hence every further full restriction. In particular one forced cubic suffices when $b<9$, and one forced quartic when $b<12$. For a further group on a line not yet known to be a factor, (1) still confines its marks to the roots of the predicted polynomial.

**Induction.** Given a lift $H_0$ for the first groups, the only freedom is to add $(\prod K_{L_j})J$ with $J\in R_{b-3D}$. For the next line $L$, form
$$
 \frac{P_L-H_0\circ\psi_L}{\prod_j(K_{L_j}\circ\psi_L)} .
$$
The denominator is nonzero as a polynomial. The new group extends the previous ones exactly when the quotient is a polynomial in the image of $R_{b-3D}$ on $\psi_L$, a single linear membership test. This accounts for all intersections of the opposite plane curves, including the high contact at the origin.

### A converse allowing arbitrary multiplicities

Suppose $F=\prod_L D_L^{r_L}$, all in the plus orientation and $a=\sum r_L d_L$. This includes the case when distinct forced factors have total degree $a$. A proposed cycle occurs with this $F$ **if and only if** all its labels are covered, there are positive integers $e_{i,L}$ on the incidences such that
$$
 \sum_{i\in L}e_{i,L}=d_L b/4,\qquad
 n_i=\sum_{L\ni i}r_L e_{i,L},
$$
and one $H\in R_b$, $H(0,0)=1$, gives $P_L=H\circ\psi_L$ on every line. Necessity was proved above. For sufficiency write $H=\sum c_{rs}U^r V^s$ and take
$$
 G=\sum_{3r+4s\le b} c_{rs}x^r z^s y^{b-3r-4s}w^{2r+3s}.
$$
Each restriction is nonzero and has the specified generic lengths. They exhaust Bézout on each factor, which excludes extra components. Additivity gives the desired cycle, even if factors or roots repeat. Properness follows since no factor of $F$ divides $G$.

If both orientations occur in the product $F$, use the test on each side and form the two lifts $G_+$ of weight $3b$ and $G_-$ of weight $b$ in the original frame. Add the linear conditions that $G_+$ vanish on every minus factor and $G_-$ on every plus factor. Then $G=G_++G_-$ works by the same proof. To see necessity, on each plus factor the weight-$3b$ part alone has the same zeros and orders on the open torus as the entire mate. In the variables $t,X$ the ratio of the two restrictions is a unit of
$k[t^{\pm1},X^{\pm1},1/(A+BX)]$. Its $t$-dependence is a single power. Since the weight-$3b$ part is nonzero there, all other weight parts vanish there. Reverse the argument on minus factors. Only divisibility by each distinct opposite factor is required. Use the same mass and incidence formulas over both signs.

## 6. A condition joining both pencils even without forced factors

Let $p$ be the largest sum of cubic cut lengths over a group with constant cross ratios at the plus end, and $r$ the corresponding maximum at the minus end. Single labels are allowed as groups. Then
$$
 \boxed{p+r\le b.}
$$
In particular the sum of the two largest *numbers of distinct labels*, one at each end, cannot exceed $b$.

Indeed, on $z=1$ a form $J=F$ or $G$ restricts to a plus cubic as $J(1,t,u_*t^3,w)$. Over $k(t)$ this is divisible by $\prod(w-v_i t^4)^{e_{i,L}}$. Monic division extends the divisibility over $k[t]$. At $t=0$ we obtain $w^p\mid J|_{\{x=y=0\}}$. Reversal gives $z^r$ on the same secant line. At least one restriction is nonzero.

There is a paired moment condition at equality. Take a surviving degree-$b$ restriction and normalize it to $z^r w^p$. Its weight-$4p$ part, evaluated at $z=x=1,y=u,w=v$, has leading terms
$$
 v^p+(a_0+c u)v^{p-1}+\cdots .
$$
Indeed the weight still needed for the second coefficient is four, supplied by $x^4$ or $xy$. On each maximal plus group this monic polynomial is precisely $\prod(v-v_i)^{e_{i,L}}$, by the same separation of powers of $t$ as in §3. The monomial $z^{r-1}xyw^{p-1}$ gives the **same** coefficient $c$ in reverse. Thus for maximal groups
$$
 \sum e_{i,L} v_i^+=-a_0-c u_*^+,\qquad
 \sum e_{i,L} v_i^-=-a_\infty-c u_*^- .
$$
For example, when the visible cardinalities already sum to $b$, all the cut lengths on these groups equal one. Their two lists of sums must lie on affine lines of the same slope.

Sharpness follows from $(x^3-z^2y)^k,(y^4-zw^3)^k$. The three marks have $u=1$, $v^3=1$ and generic lengths $k^2$. The two local equations before powering have independent linear terms on the orbit torus. On the plus cubic the second has simple zeros before powering, and on each minus cubic the first has a simple zero. Thus $p=3k,r=k$, attaining $b=4k$.

## 7. Same spectrum, different realizability

Take the sextic and octic from the previous marked-arrangement example
$$
 F=(x^3-z^2y)(2x^3-z^2y),\qquad
 G=\prod_{j=13,14}(y^4-jxyw^2+12zw^3).
$$
For $u=1,2$, let $f_{u,j}(T)=T^3-(j/u)T+12/u$. Use the roots of each entry below as $q$ on the indicated group, with $v=u/q$ and all weights one.

| Group | Original | After interchanging two triples |
|---|---|---|
| $u=1$ | $f_{1,13} f_{1,14}$ | $f_{1,13} f_{2,13}$ |
| $u=2$ | $f_{2,13} f_{2,14}$ | $f_{1,14} f_{2,14}$ |

The product of the two rows is unchanged. Each row has six distinct real nonzero roots and mean zero. The only spectral overlap between the two groups in either arrangement is $q=1$, contributed by $f_{1,13}$ and $f_{2,14}$. Its exceptional positions remain $1,1/2$ in the plus pencil and $1,2$ in the minus pencil. The respective exceptional zeros are $3/4$ and $3/2$. Thus the full ordinary differential at $S=0$ and the exceptional differentials there coincide. The plus partition still has two groups of six, and the minus partition still consists of singletons. The full moving families differ.

Each row separately is a $(3,8)$ complete intersection with a suitable octic. On a fixed cubic the six monomials $1,U,V,U^2,UV,V^2$ give precisely the exponents $0,2,3,4,5,6$ in $X$. Hence every such centered row has a unique normalized lift. For the original pair both give
$$
 H=(1-13U+12V)(1-14U+12V).
$$

For the proposed $(6,8)$ any six labels on a cubic force that cubic, since $24>18$. Both cubics together use the whole sextic. The common-coefficient test (2) now decides the question.

| $u$ | Original $u\sum q_i^2$ | After interchange $u\sum q_i^2$ |
|---:|---:|---:|
| 1 | 54 | 39 |
| 2 | 54 | 84 |

Equivalently let $\xi_j$ be the five zeros on each exceptional curve over $S_0=-u$ in the plus pencil. Here $B=0$. The values of $u^3\sum_j\xi_j^2$ are **36 and 36** before interchange, **26 and 56** afterwards. These follow from the preceding table by the factor $(6-2)/6$. The collision of the two $q=1$ marks at $S=0$ missed this incompatibility.

Thus the interchanged arrangement fails the simultaneous restriction test. In fact it has **no homogeneous CI realization in any degrees**. It is reduced, so choose the oriented eigenform degrees $d,f$ of §2. Both are at least three, since the corresponding weight-$d$ or reversed weight-$f$ space below three gives only a pure power and cannot vanish at a translate. Since $df=48$, $d\le16$. Six marks exceed $d/4$, forcing $6=3f/4$ and therefore $(d,f)=(6,8)$. This is the type just excluded.

The accompanying exact SymPy checks verify the root and overlap assertions by discriminants, gcds and resultants, the two distinct lifts after interchange, and the restriction ranks in sample degrees. The general assertions follow from the proofs above.

## 8. Scope for the STCI question

The useful object on this locus is the collection of logarithmic differentials of the collision groups together with their extension to the same opposite plane. The distribution at $S=0$ forgets which marks travel together. The example isolates that loss.

For arbitrary moving thickenings the cut lengths in (1) can be strictly smaller than the cycle multiplicities. Partial restrictions leave freedom in both the added roots and the residual homogeneous equations. A singleton gives no nontrivial collision among distinct labels. The tests here do not exclude it in arbitrary degree. For comparison, [Djaljapayan, Theorem 1.1, preprint](https://arxiv.org/pdf/2612.26121) gives the separate lower bound of five on both defining degrees for a single smooth rational quartic over an algebraically closed field of characteristic zero.
