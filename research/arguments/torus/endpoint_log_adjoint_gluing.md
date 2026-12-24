# What the two endpoint restrictions have in common

*STCI · Arbitrary degrees · Algebraically closed field of characteristic zero*

Source: December 18–23 note `STCI-higher-endpoint-restrictions.md`. Use the [determinant frames and moment spaces](endpoint_determinant_triples.md), and the existing [endpoint normalization filtrations](arrangement_endpoint_delta.md). Distinguish the homogeneous Artin quotient from a scheme-theoretic intersection of the two projectively disjoint cuts.

Let $S=k[z,x,y,w]$, $Z=V(F_a,G_b)$ a proper complete intersection, $a\le b$, $A=S/(F,G)$ and $d=a+b-4$. Assume the whole cycle is $\sum_i n_i[C_i]$ with $N$ distinct translates
$$
C_i=\overline{\{[1:t:u_it^3:v_it^4]\}},\qquad u_iv_i\ne0.
$$
Write $Y=Z_{\rm red}$, $R=Z:Y$ for its residual and $E_0(r)=V_Z(w^r)$, $E_\infty(s)=V_Z(z^s)$. Throughout, $r,s\ge1$ count layers, so $r=1$ is the first plane section. Put $\ell=r+s$.

**The distinction.** A measurement readable at both ends can arise from one ambient polynomial, or it can be a coincidence specific to the finite set of marks. The second possibility has an exact interpretation. It is a section on $Y$ that fails to lift to projective space. The common equations force a dual failure on $R$ in complementary degree.

## 1. The common quotient of the two endpoints

The two endpoints are disjoint in projective space. Their homogeneous coordinate rings have the common Artin quotient
$$
B_{r,s}=A/(w^r,z^s).
$$
Because $z=w=0$ misses $Z$, the coordinates $z,w$ form a regular sequence on the Cohen–Macaulay complete intersection ring $A$, which is finite graded free over $k[z,w]$. Thus
$$
0\to A/(w^rz^s)\longrightarrow A/(w^r)\oplus A/(z^s)
\xrightarrow{\text{difference}} B_{r,s}\to0. \tag{1}
$$
This is just gluing two polynomial congruences. In degree $j$, the middle terms are the systems cut out by ambient degree-$j$ forms on the endpoint schemes. A pair of individually liftable jets comes from one degree-$j$ form exactly when its images in $(B_{r,s})_j$ agree.

The common quotient is defined by a regular sequence of degrees $a,b,r,s$, so its socle degree is $d+\ell$. The perfect multiplication pairing matches degrees $d$ and $\ell$. One can test agreement in degree $d$ by multiplying the difference by every form of degree $\ell$ and reading a single socle coefficient. This perfect pairing is ordinary graded Artin CI duality. Compare [Eisenbud–Popescu, Corollary 2.6](https://arxiv.org/pdf/math/9807127#page=9) for finite projective Gorenstein Gale duality (the projective $a$-invariant of $V_Z(w^rz^s)$ is $d+\ell-1$, rather than the Artin socle degree $d+\ell$).

## 2. Which measurements does that quotient carry?

Use the mark coordinates
$$
q=u/v,\qquad h_+=1/v,\qquad h_-=u^4/v^3,\qquad h_+h_-=q^4
$$
as vectors of values on the labels. Use the two costs

| Function | At $0$ | At $\infty$ |
|---|---|---|
| $q$ | 1 | 1 |
| $h_+$ | 1 | 3 |
| $h_-$ | 3 | 1 |

Add costs in a monomial. Reduce $h_+h_-$ to $q^4$, which preserves both costs. Let $W_r^+$ span the evaluations of monomials with first cost at most $r$, and $W_s^-$ those with second cost at most $s$. Define
$$
M_{r,s}=\operatorname{span}\big\{q^i h_+^j:i+j\le r,\ i+3j\le s\big\}
+\operatorname{span}\big\{q^i h_-^j:i+3j\le r,\ i+j\le s\big\},
$$
with all exponents nonnegative. It is essential to impose both bounds **before** taking the span. All spaces contain the constant vector.

Write $L(c)=\sum_i c_iL_i$ in the linked determinant frames. On $z=1$, $L_i=\Delta_i/t$, with $\Delta_i$ the determinant expressing $F,G$ in $y-u_it^3,w-v_it^4$. On $w=1$ the corresponding expression is $\Delta_i^-/s_i$ with $s_i=y/w$, $u_i^-=v_i^2/u_i^3$, $v_i^-=v_i^3/u_i^4$ and the ordered column $(z-v_i^-s_i^4,x-u_i^-s_i^3)^t$ in this chart.

Use the [actual determinant annihilator and exact endpoint moment test](endpoint_determinant_triples.md#1-one-common-normalization): \(t^k\mid\sum c_i\Delta_i\) iff \(c\) kills the moments of weights \(3p+4b<k\). This is full-thickening divisibility, not just restriction to the reduction.

It follows that $L(c)$ is global of degree $d$ iff $\sum c_i=0$. For example, regularity of $L(c)/w^r$ at zero tests $u^p v^{b-r}$ for $3p+4b\le 4r$, precisely $W_r^+$. For balanced $c$ we have two different tests
$$
\begin{aligned}
L(c)\in(w^rz^s)A &\iff c\perp (W_r^++W_s^-),\\
L(c)\in(w^r,z^s)A &\iff c\perp M_{r,s}. \tag{2}
\end{aligned}
$$
The first means both restrictions vanish. The second means their common image in $B_{r,s}$ vanishes.

**Proof of the second test.** Give $z,x,y,w$ weights $0,1,3,4$. A degree-$\ell$ monomial $P$ of weight $k$ has orders $k,4\ell-k$ on every normalized branch. If $k>4r$, then $PL(c)$ is divisible by $w^r$ since the individual terms still have nonnegative order after the simple pole and division. If $k<4r$, the same argument gives divisibility by $z^s$. At the other end the denominator is a unit. Global sections lift to forms by the Koszul resolution.

At weight $4r$, write $P|_{C_i}=f_i z^sw^r$. Then
$$
PL(c)=z^{s-1}w^{r-1}\sum_i c_i f_i(zwL_i).
$$
All $zwL_i$ have the same class modulo $(z,w)$, since $L_i-L_j$ is regular. Their common class generates the socle there. Indeed $J=F_xG_y-F_yG_x=4\sum n_i zwL_i$ by the [relative determinant calculation](endpoint_determinant_triples.md#1-one-common-normalization), and $J$ reduces to the nonzero [binary complete intersection Jacobian](https://arxiv.org/pdf/1608.05669#page=6). Multiplication by $z^{s-1}w^{r-1}$ carries that generator to the socle of $B_{r,s}$, as is immediate from freeness over $k[z,w]$. The weight-$4r$ monomials divided by $z^sw^r$ give exactly $M_{r,s}$, by factoring out powers of $xy$ and then $x^4$ or $y^4$. Perfect pairing proves (2).

## 3. When two local log adjoints can be the same global one

Suppose the jets are represented separately by $L(c_+)$ at zero and $L(c_-)$ at infinity, both balanced. Put $\beta=c_+-c_-$. Equations (1) and (2) give the exact comparison

| Desired common lift of the two jets | Condition |
|---|---|
| Any homogeneous degree-$d$ class | $\beta\perp M_{r,s}$ |
| A single log adjoint $L(c)$ | $\beta\perp(W_r^+\cap W_s^-)$ |

For the second line, one must solve $c-c_+\in(W_r^+)^\perp$, $c-c_-\in(W_s^-)^\perp$. This is possible iff $\beta$ belongs to the sum of those orthogonals. Equivalently the measurements shared by the log maps are $(W_r^+\cap W_s^-)/k\mathbf1$.

At $(1,1)$ the universal space $M_{1,1}$ is $\langle1,q\rangle$. An extra common measurement occurs precisely if $h_+$ and $h_-$ are both outside that span and are proportional modulo it. Geometrically the marked points satisfy $h_-=A+Bq+Ch_+$ with $C\ne0$ and the stated independence. This qualifies the assertion that the two ends share just the quadric. At $(1,3)$ the universal space already contains the whole plus net $\langle1,q,h_+\rangle$. At $(3,1)$ it contains the opposite net.

## 4. The residual accounts for the extra measurements

Put $G_{r,s}=(W_r^+\cap W_s^-)/M_{r,s}$. The torus acts on $Y$ with the weights above, whether or not it acts on $Z$. With the convention that $x$ has weight one,
$$
\boxed{G_{r,s}\simeq H^1(\mathbf P^3,\mathcal I_Y(\ell))_{4r}.} \tag{3}
$$

A weight-$4r$ section on the normalization of $Y$ is a tuple $a_i z^s w^r$. At zero its affine value is $a_i v_i^r t^{4r}$. For this tuple to be regular on $Y$, its coefficient must be a linear combination of $u^p v^b$ with $3p+4b\le4r$. Indeed the corresponding local monomials are $x^{4r-3p-4b}y^pw^b$. This is exactly $a\in W_r^+$. The other end requires $a\in W_s^-$. The sections cut out by ambient forms are precisely $M_{r,s}$. The ideal sheaf sequence gives (3).

**Where the common equations enter.** Write
$$
D_X(j)=H^0(X,\mathcal O_X(j))/\operatorname{im}S_j,\qquad S_j=0\text{ for }j<0.
$$
This is the degree-$j$ part of the Hartshorne–Rao module. For a pure subcurve $Y$ of a proper complete intersection $Z$, the [Noether linkage sequence](https://arxiv.org/pdf/math/0003075#page=4) gives
$$
0\to\omega_Y(-\ell)\to\mathcal O_Z(d-\ell)\to\mathcal O_R(d-\ell)\to0.
$$
By [duality for proper curves](https://stacks.math.columbia.edu/tag/0E31), the map on $H^1$ of the first arrow is dual to restriction $A_\ell\to H^0(Y,\mathcal O_Y(\ell))$. Therefore
$$
D_Y(\ell)^\vee\simeq D_R(d-\ell),\qquad
\boxed{\sum_{\substack{r+s=\ell\\r,s\ge1}}\dim G_{r,s}\le\dim D_R(d-\ell).} \tag{4}
$$
For $Y=Z$ both sides of the duality are zero. In general the inequality sums distinct weight spaces in a single degree. The other weights need not vanish. We use weights on $Y$ only and make no equivariance assumption about the linkage isomorphism.

A direct interpretation of (4) is useful. For two jets that admit a homogeneous lift $H$, its restriction to $R$ vanishes on the two prescribed endpoint cuts since every log adjoint vanishes on $R$. Hence $H|_R/(w^rz^s)$ is a section on $R$ in degree $d-\ell$. Changing the lift changes the quotient by a polynomial. In fact, this class in $D_R(d-\ell)$ is zero **exactly** when the jets admit a single log lift.

For necessity take the log lift itself. For sufficiency, subtract $w^rz^s$ times a polynomial from $H$ to make it vanish on $R$. Now $H$ belongs to $H^0(\omega_Y)$ by linkage. Its differences from the two prescribed log sections retain their endpoint divisibilities inside $\omega_Y$. Indeed $\mathcal M=\operatorname{Ann}\mathcal I_{Y/Z}$ satisfies $\mathcal M\cap w^r\mathcal O_Z=w^r\mathcal M$ by regularity of $w$, and similarly for $z$. On $Y$ the subspaces with these divisibilities are torus-stable. Take the invariant part of $H$ in $H^0(\omega_Y)$. It still gives the required jets, and on each punctured branch an invariant differential is a constant times $dt/t$. Thus this projection is a balanced log adjoint. The torus is used only on the reduced curve.

### Consequences for the cycle

Suppose first that $n_i\le2$ for every label. The residual is empty or the reduced union of the doubled labels. Indeed it is pure and has generic length $n_i-1$. A nonempty such union is connected because all its branches share both endpoints.

- If $\ell\ge d$, then $D_R(d-\ell)=0$. Negative twists have no sections, and every degree-zero section is constant. Thus $W_r^+\cap W_s^-=M_{r,s}$ at every such split. **A strict excess at these orders forces a label of multiplicity at least three.**
- At $\ell=d-1$, the sum in (4) is at most one. If it is nonzero, there must be a doubled label and all doubled labels lie on one middle cubic $zy^2=\eta x^2w$.
- If all labels are simple, every $G_{r,s}$ vanishes, at every order.

For the middle claim, on the normalization of $R$ a section of degree one is a polynomial of degree at most four on each plus chart. Regularity at zero forces the coefficients of $1,t,t^2$ to agree across branches, since the branch equations first differ at order three. At infinity the same holds in $s_i=q_i/t$ after dividing by $v_i t^4$. The terms of orders $0,1,3,4$ are therefore a linear combination of $z,x,y,w$. The only possible extra term is a common multiple of $t^2$. Its coefficient at the other end is multiplied by $v_i/u_i^2$, so it exists precisely when $u_i^2/v_i$ is constant. This proves the claim. A common cubic permits this one-dimensional residual space. It need not be detected by the particular weights $4r$ in (4).

If some $n_i\ge3$, (4) still holds. For $\ell>d$ the residual sections on the right restrict to zero on the reduction. At $\ell=d$ one first subtracts a constant. Thus any excess in these orders requires sections supported in the nilpotent ideal of the residual. A multiplicity of three alone does not guarantee them.

### Keeping every weight

For any reduced subarrangement $X$ and $\ell\ge0$, its entire $D_X(\ell)$ can be computed from the marks. Put $E_k^\pm=\langle (u^\pm)^p(v^\pm)^b:3p+4b\le k\rangle$ on those labels, with plus denoting $u,v$. At weight $k$ between $0$ and $4\ell$, the numerator and denominator of $D_X(\ell)_k$ are respectively
$$
E_k^+\cap(v^{\ell}q^{4\ell-k}E_{4\ell-k}^-),\qquad
\langle u^p v^b:\ i+3p+4b=k,\ i+p+b\le \ell,\ i,p,b\ge0\rangle.
$$
The same normalization proof gives these formulas by transforming $a_i t^k$ to the opposite chart. Thus when all labels are simple or double, the identity $\dim D_Y(\ell)=\dim D_R(d-\ell)$ is completely computable from the cycle. Still assuming every $n_i\le2$, distribute the simple labels between two unions and put every doubled label in both. Those two reduced unions are residual to each other by purity, so the same complementary-degree equality holds for every such distribution.

## 5. Two additional tests using the same $F,G$

**All divisions of a given total order use the same degree.** Put $K_{r,s}=(W_r^++W_s^-)^\perp$, allowing zero orders with $W_0^\pm=k\mathbf1$. For $0\le j\le d$ the map
$$
\bigoplus_{r+s=d-j} K_{r,s}\longrightarrow A_j,\qquad
(c^{r,s})\longmapsto \sum_{r+s=d-j}\frac{L(c^{r,s})}{w^rz^s}
$$
is injective. At the generic point of branch $i$, the terms are multiples of its nonzero socle generator by $c_i^{r,s} v_i^{-r}t^{-4r-1}$. Distinct $r$ give distinct powers of $t$, so the terms cannot cancel. Every class restricts to zero on the union $Y_{\rm rep}$ of repeated reduced branches. Thus
$$
\boxed{\sum_{r+s=d-j}\operatorname{codim}(W_r^++W_s^-)
\le\dim(I_{Y_{\rm rep}})_j-\dim(I_Z)_j.} \tag{5}
$$
Here use $I_\varnothing=S$. In degree two with any repeated label there can be at most one dimension of deficiency **across the entire diagonal**. A deficiency requires all repeated labels to share a quadric.

**Multiplication between different orders.** Let $I$ index the simple labels and let $V_j\subset k^I$ be the projection of $\sum_{r+s=d-j}K_{r,s}$ to $I$. One nondegenerate diagonal pairing on $k^I$ makes $V_j$ orthogonal to $V_{j'}$ for every $j+j'\le d-1$. In particular
$$
\dim V_j+\dim V_{d-1-j}\le |I|.
$$
To see this, take a general plane fiber $w=\lambda z$ with $\lambda\ne0$ and set $z=1$. Its affine algebra has a perfect residue functional killing polynomials of degree less than $a+b-2=d+2$. Indeed its associated graded ring for ordinary degree is the binary complete intersection of the leading forms $F(0,x,y,0),G(0,x,y,0)$, which are coprime. The graded quotient surjects onto the associated graded algebra and both have length $ab$. Choose a functional killing all smaller degrees and nonzero on the top graded class. Graded Gorenstein duality supplies a complementary-degree partner to each nonzero leading term, so the induced filtered pairing is perfect.

On this fiber every divided section equals $L(c)$ up to a scalar. Multiply two of them by one fixed general quadratic before applying the functional. Degree forces zero. Cross terms vanish because the $L_i$ occupy disjoint factors, and the squares on repeated factors vanish because they belong to nonfield socles. For each simple label the four points are distinct and $1,x,x^2,y$ interpolate them. Hence a general quadratic makes every simple diagonal coefficient nonzero simultaneously. Indeed on each simple label the residue weights and the values of $L_i$ are nonzero, so the diagonal evaluation on the four-dimensional interpolation system is not identically zero. On the affine fiber, quotients with different $r,s$ differ from $L(c)$ by nonzero factors $\lambda^{-r}$, preserving the projected sum. The same quadratic works for all orders, for $0\le j\le d-1$. This test is empty when all labels repeat.

## 6. If the full embedded endpoint schemes are given

This is stronger input than the restricted log maps and extends the first-cut [matching of equation frames](two_endpoint_cut_frames.md#matching-the-two-equation-frames). Suppose two schemes are already known separately to be proper complete intersections of the displayed types,
$$
D_+=V(F_+,G_+,w^r),\qquad D_-=V(F_-,G_-,z^s),
$$
with the same generator degrees $a,b$ and supports at the respective endpoints. The displayed triples are homogeneous regular sequences; their homogeneous ideals are saturated. Put $J=(w^r,z^s)$. Then there is one proper homogeneous pair of degrees $a,b$ giving both schemes if and only if
$$
\boxed{I(D_+)+J=I(D_-)+J\quad\text{in } S.} \tag{6}
$$
Necessity is immediate. For sufficiency the binary reductions modulo $(z,w)$ are coprime, since the schemes miss the center. Thus the two generators on each side stay minimal modulo $J$. Equality of the ideals gives an invertible homogeneous generator change modulo $J$, triangular with nonzero scalar diagonal for unequal degrees or a constant invertible matrix for equal degrees. Lift it to $S$ and align the generators. The polynomial congruence sequence (1) with $S$ in place of $A$ now glues the two aligned pairs. Their binary reductions guarantee a proper intersection.

The criterion alone does not impose a prescribed cycle. However, if the reduced support $Y$ is given and a realizing pair exists, its ideal is uniquely determined as soon as $r+s\ge b-1$. In degrees $j\le b$ one has
$$
(I_Z)_j=(I(D_+\cup D_-))_j\cap (I_Y)_j.
$$
Indeed the saturated ideal of the union is $(F,G,w^rz^s)$, so the only ambiguity is $w^rz^s$ times a form of degree at most one. The latter must vanish on $Y$, which contains a nondegenerate quartic. The degrees through $b$ generate $I_Z$. Without given support the same argument works for $r+s>b$.

**Conclusion.** The common Artin quotient controls which two individually extendible jets have any homogeneous lift. The residual controls the additional compatibility for a log lift. These tests apply in arbitrary generator degrees with no curvilinearity or eigenform assumption. For a singleton the balanced log space is zero, so one needs information beyond its two restriction maps.

The [full Laurent moment criterion and simple-label separator](endpoint_determinant_triples.md#all-pole-orders-and-the-simple-label-residual-attachment) extend the endpoint divisibility dictionary; the [embedded cut recovery](embedded_jacobian_endpoint_cuts.md#5-how-much-of-the-pair-survives) requires the actual embedded scheme, not its abstract torsion.
