# A quartic–quintic intersection and its sign conjugate

**Research note · 17 December 2026**
All geometric statements below are over an algebraically closed field of characteristic zero. The goal is to decide whether the smooth rational quartic $C_{1,1}$ can be a set-theoretic complete intersection in $\mathbf P^3$. This note does not resolve that question.

**Result of the check.** The pure intersection recovers the reduced pair. The full projective intersection adds precisely ten length-one embedded contributions on the lighter curve. An explicit family in §4 disproves universal ACM extraction by this operation, even among CIs with the same bidegree and the same full Chow cycle. Section 6 gives a test for a global lift in one sextic case. Whether the obstruction always survives the stated tests remains open here.

The calculations in §§1–2, the application of linkage in §3, the counterexample in §4 and the test with fixed restrictions in §6 were checked for this note. The links identify the existing results they use. They do not imply repository review of these additional deductions. Repository snapshot [markluxton1/STCI at 0026455b175a388342b817b5544e461bc6291e79](https://github.com/markluxton1/STCI/tree/0026455b175a388342b817b5544e461bc6291e79).

## 1. What the involution recovers

Use coordinates $[z:x:y:w]$. Put $C_\epsilon=[s^4:s^3t:st^3:\epsilon t^4]$, $\epsilon=\pm1$, and let $Y=C_+\cup C_-$. Write

$$
\begin{aligned}
H&=z^2y-x^3,& J&=y^3-xw^2,& Q_\epsilon&=xy-\epsilon zw,\\
D&=Q_+Q_-,& P&=zH-wJ,&
F&=P+D,\\
G&=(x^2+yw)H+(y^2+zx)J.
\end{aligned}
$$

By [R-0089](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_nonzero_first_moment.md), $Z=V(F,G)$ is proper and $[Z]=3[C_+]+2[C_-]$. By [R-0106](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/opposite_sign_quartic_union_canonical_module.md), $I_Y=(H,J,D)$ and $Y$ is arithmetically Cohen–Macaulay (ACM) of degree eight and genus seven. Its cubic equations form the pencil spanned by $H,J$, whose base scheme is $Y$ linked to the line $x=y=0$ in a $(3,3)$ intersection.

The involution $\tau[z:x:y:w]=[z:-x:-y:w]$ changes the signs of $H,J$ and fixes $D$. For the full scheme intersection $B=Z\cap \tau Z$ the ideal sheaf is the sheafification of

$$
(F,\tau F,G,\tau G)=(P,D,x^2H+y^2J,ywH+zxJ).
$$

This equality uses characteristic different from two. On $x\ne0$, write the first two equations as rows in $H,J$, using $xD=-y^2H+z^2J$. The determinant is $z^3-wy^2$. On $z=1$ and $C_\epsilon$ it is $1-\epsilon t^{10}$.

### The interior

Along the torus part of $C_\epsilon$ the other quadric equation is a unit. Thus $D$ cuts out $Q_\epsilon$ locally. On $z=1$ set $w=\epsilon xy$ and $v=y-x^3$. Then $H=v$, $J=y^2v$, and the ideal on the quadric is

$$
\mathcal I_{B/Q_\epsilon}
=v\,(1-\epsilon xy^3,\ x^2+y^4,\ (1+\epsilon)xy^2).
$$

Here the notation is local, since the entire $B$ is not a subscheme of a single quadric.

**Heavy component.** The last coefficient is a unit. More explicitly the restrictions of $G/v$ and $\tau G/v$ on $Q_+$ are $(x+y^2)^2$ and $-(x-y^2)^2$. At all ten determinant zeros on $C_+$ exactly one coefficient is a unit. Thus the intersection has ideal $(v)$ on the quadric. At the five points $t^5=-1$ the displayed $G$ is singular. Indeed $dH,dJ$ are independent there and its two normal coefficients on $C_+$ are $t^2(1+t^5)$ and $t(1+t^5)$. The first normal quotient associated to the residual of $Y$ in $Z$ sends $H,J,D$ to $s,-t,-(s^5+t^5)$ in the normalized frame of [R-0147](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_ideal_fiber.md#the-quotient-determines-a-net-of-quartics). The last formula also follows by applying that quotient to $F$. Since $Q_-$ is a unit, these are exactly the five interior tangencies of the retained normal direction to $Q_+$. Replacing $G$ by $G+LF$ can change its singularities while preserving $B$ and this divisor.

**Light component.** Set $R=1+xy^3$ and $S=x^2+y^4$. On $C_-$, $R=1+t^{10}$ and $S=t^2(1+t^{10})$. The identity $S-x^2R=y^3v$ gives $(R,S)=(R,v)$. Each zero of $1+t^{10}$ is simple, so $u=R,v$ are regular parameters at that point. The local ideal on $Q_-$ is $(uv,v^2)$. Its quotient onto the reduced curve has kernel $(v)/(uv,v^2)\simeq k_p$, a single embedded contribution.

### Endpoints and global comparison

On $z=1$, $P=(1-wy^2)H-wxD$ and $J=xD+y^2H$. At $p_0$ these give $(P,D)=(H,D)=I_Y$. On $w=1$, $P=(zx^2-1)J-zyD$ and $H=x^2J-yD$, giving the same conclusion at $p_\infty$. The two endpoint germs are the reduced, singular $A_7$ unions of R-0106. They contribute no additional embedded terms. All possible points have now been checked since the support of $B$ is $Y$.

$$
0\longrightarrow \bigoplus_{t^{10}=-1} k_{[1:t:t^3:-t^4]}
\longrightarrow\mathcal O_B\longrightarrow\mathcal O_Y\longrightarrow0 .
$$

Thus $B_{\rm pure}=Y$ and $P_B(n)=8n+4$, whereas $P_Y(n)=8n-6$. The ten terms here occur on the projective curve. They are distinct from torsion at the irrelevant ideal in [R-0086](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/sign_symmetrized_source_defect.md).

## 2. Rulings, singularities and the two sets of contacts

In Segre coordinates $[ac:ad:bc:\epsilon bd]$ on $Q_\epsilon$, restriction gives

$$
F|_{Q_\epsilon}=(bc^3-ad^3)(a^3c-\epsilon b^3d).
$$

In the affine ruling coordinates $x=d/c,\ y=b/a$, the two equations are $y=x^3$ and $x=\epsilon/y^3$. Both maps extend to the projective lines. Their graphs meet at the fixed scheme of $x\mapsto\epsilon/x^9$. Its equation is $t^{10}=\epsilon$ in the affine parameter and has no endpoint roots. The graph classes $(1,3)$ and $(3,1)$ have product $10$. The two sets make up the twenty roots of $t^{20}=1$ in the common parameter, partitioned by $t^5=1,-1,i,-i$. Each set of five is an orbit for $\mu_5$ in the normalized example. The sign involution exchanges the two orbits on each curve.

At $t^5=1$ on $C_+$ the quartic has type $A_2$. For an independent check at $(x,y,w)=(1,1,1)$, the gradient vanishes and the Hessian is

$$
\begin{pmatrix}-4&4&3\\4&-4&-3\\3&-3&4\end{pmatrix}.
$$

Its null line is spanned by $(1,1,0)$, with $F(1,1+h,1+h,1)=2h^3+h^4$. Splitting off the nondegenerate quadratic part gives type $A_2$. The $\mu_5$ action transports the calculation. At $t^5=-1$ on $C_+$ the quartic is smooth, as is clear from $xF=(xz-y^2)H+(z^2-xw)J$. The same formula gives smoothness at every interior point of $C_-$.

There is a second way to measure compensation. On the residual graph in $Q_+$, $G$ has intersection orders three at the five points $t^5=-1$ and one at the five points $t^5=1$. The equation $\tau G$ interchanges the orders. On the graph in $Q_-$ both have order two at all ten contacts. This follows by substitution in the coefficients above, using $x=\epsilon/y^3$ and the simple zeros of $v$ on either graph. Each total is $20$, the degree of a quintic on a quartic. See [quadric residuals](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/two_support_overlap_quadric_residual.md) and [quintic generators](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/quintic_mate_family.md). The sign involution here preserves each marked curve. The separate map $w\mapsto-w$ in the quintic family exchanges the curves.

**A limitation that affects the ranking.** In [R-0150 and its proof](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/quartic_pencil_contact_slopes.md), $F+\lambda Q_+^2$ has the same restriction to $Q_+$ and the same first normal equation along $C_+$. The two graphs on this quadric and their ten contacts remain unchanged. For $\lambda\ne0$ the five $A_2$ points become nodes and a degree-$b$ section with multiplicities $m,n$ on $C_+$ and the residual graph satisfies $15m+n\le8b$. This excludes $b=5,m=3$. The comparison does not preserve the whole two-component CI, or assert that the restriction to $Q_-$ stays fixed.

## 3. A general way to read the two quintics

Let $X=V(F,\tau F)=V(P,D)$. It is a proper $(4,4)$ intersection. The two restrictions to $Q_\pm$ show that $X$ consists of $Y$ and the two residual graphs. All four components are generically reduced and $X$ is pure. The residual $R=X:Y$ is the union of the residual graphs. In particular, $X$ has extra support. This is one reason that the two quartics obtained by taking signs do not themselves solve the descent problem.

Here is a degree-independent version of the local calculation. Suppose $F,G$ have degrees $a,b$, $X=V(F,\tau F)$ is proper, $B=V(F,G,\tau F,\tau G)$, and $W=B_{\rm pure}$ is a nonempty locally Cohen–Macaulay curve properly contained in $X$. Put $R=X:W$. The Noether linkage sequence of [Franco, Kleiman and Lascu, Proposition 2.3](https://arxiv.org/pdf/math/0003075) gives
$$
\mathcal I_W/\mathcal I_X\simeq\omega_R(4-2a).
$$
Taking the quotient by the two sections induced by $G,\tau G$ gives
$$
(\mathcal I_W/\mathcal I_B)(b)=
\operatorname{coker}\!\left[
\mathcal O_R^{\oplus 2}\xrightarrow{(G,\tau G)}
\omega_R(b+4-2a)\right].
$$
The map factors through $\mathcal O_R$ by the annihilator description of linkage. Its cokernel measures exactly the finite contribution lost in passing to the pure intersection. Where the target is invertible, this is a base scheme calculation after a local trivialization.

In the example the contact with $Y$ accounts for one order at each graph crossing. Removing it leaves orders $(2,0)$ or $(0,2)$ on the positive graph and $(1,1)$ on the negative graph. This explains both outcomes of §1 using the same construction. No projective Cohen–Macaulay conclusion about $W$ follows from this exact sequence alone.

By [R-0118](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_cycle_image.md) and [R-0147](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_ideal_fiber.md) every proper translated $(4,5)$ CI in characteristic zero in the stated family of translates belongs to the diagonal orbit of the displayed ideal. Diagonal changes commute with $\tau$. Thus the scheme calculation transports over that entire locus. The normalized roots of unity in §2 require a choice of parameter, and the singularities of a particular quintic require a choice of generator.

## 4. A fixed-cycle counterexample to universal ACM extraction

With $F,G$ as above, consider the family
$$
Z_c=V\big(F^2+z(Q_++cz^2)G,\ G^2\big),\qquad c\in k.
$$
Both generators are homogeneous, of degrees eight and ten. Setting $G^2=0$ set-theoretically forces $G=0$ and then $F=0$. This proves properness. On $G=0$ the first equation restricts to $F^2$, so doubling the Cartier section there and using $G^2$ doubles the multiplicities twice. Consequently
$$
[Z_c]=4[Z]=12[C_+]+8[C_-],\qquad M_1(Z_c)=4.
$$
The Koszul resolution has the same degrees and is exact in every fiber, giving a flat projective family.

Let $W_c=(Z_c\cap\tau Z_c)_{\rm pure}$. Work at the generic point of either component in the regular local surface ring of the ambient space, with maximal ideal $\mathfrak m$. The determinant in §1 implies that $A=F,\ A'=\tau F$ are parameters. The linear symbols of $G,\tau G$ are nonzero multiples of $A,A'$, respectively. Indeed the explicit coefficients of $dH,dJ$ do not vanish generically and the respective intersection lengths are at least two, so each pair of symbols is dependent.

* For $c\ne0$, the multiplier $z(Q_++cz^2)$ is generically a unit on both curves and is sign invariant. The two degree-eight equations generate $\mathfrak m$ there, so purity gives $W_c=Y$.
* At $c=0$ this still holds on $C_-$. On $C_+$ one has $Q_+=(A+A')/(2Q_-)$ with $Q_-$ a unit. All four equations belong to $\mathfrak m^2$. The initial quadratics of $G^2,(\tau G)^2$ span $A^2,(A')^2$. The quadratic of $F^2+zQ_+G$ has a nonzero mixed coefficient. The three quadratics generate $\mathfrak m^2/\mathfrak m^3$, so Nakayama gives precisely $\mathfrak m^2$, of colength three.

Thus
$$
[W_0]=3[C_+]+[C_-],\qquad M_1(W_0)=2 .
$$
It is sign invariant and entirely supported on translates. By [R-0084](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/chow_acm_parity_vanishing.md) any such ACM curve avoiding the projection center in characteristic different from two has $M_1=0$. This proves $W_0$ is not ACM.

The example changes the answer to the extraction question at fixed bidegree and fixed embedded cycle. It does not refute the possibility of choosing a favorable representative, any claim restricted to minimal CI cycles, or the existence of a balanced subcycle. It deliberately uses a square generator. All its members admit obvious degree descent and have the same balanced subcycles.

## 5. Comparing the four options

Ranked for progress on the characteristic-zero singleton question.

1. **Rulings with higher normal information (option 4).** If a surface of degree $a$ cuts $rC+R_a$ on a smooth $Q$ with $C$ of type $(1,3)$, and $C$ is absent from $R_a$, then $R_a$ has type $(a-r,a-3r)$ and $C\cdot R_a=4a-6r$. This remains meaningful for multiple-valued correspondences. The opposite graph for $a=4,r=1$, the monomial maps, and the decomposition into four orbits are special. In general the relevant data is a base scheme on the quadric and the compatibility of its lifts to thickenings. Section 2 explains the need for higher normal information.
2. **A balanced integral subcycle (option 2).** Look for $0<\sum k_i$, $0\le k_i\le n_i$ integral, with $\sum k_iq_i=0$. This alone would exclude a singleton, even if the selected curves have no CI structure. For two marks it amounts to $q_1/q_2=-k_2/k_1$ with the indicated bounds. On a fixed irreducible family with labeled components and fixed weights, the condition is a finite union of closed hyperplane conditions. If it holds everywhere on that family, one fixed vector of weights works throughout. This is a concrete test. Here the sign pair already supplies the relation. The twenty contact parameters live along the curves and imply no such universal relation among the marks. A spectral mark $q=u/v$ also forgets the individual positions $(u,v)$.
3. **CI descent (option 1).** A nonzero-moment CI admitting a CI realization of a nonempty strictly smaller subcycle gives a well-founded induction on $\sum n_i=ab/4$. A proper factor of one generator immediately yields a smaller CI, with the other generator retained. In general [subcycle linkage](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/spectral_subcycle_linkage.md) gives pure linked pieces for chosen generic ideals. It does not preserve the CI property. The [fixed quartic](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_nonzero_first_moment.md) and [quintic mate results](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/quintic_mate_family.md) show that retaining either original generator, including any quintic representative, yields only multiples of the original weight ratio for entire translated intersections.
4. **Automatic ACM extraction by the sign intersection (option 3).** The sign action is available on every translate, and §3 supplies a residual base scheme whenever its hypotheses hold. The explicit family in §4 rules out the universal conclusion. A version quantifying over presentations or restricted to minimal cycles would need a further argument.

### The gap between recovery and realization

The reduced $Y$ has no quadric, so its degree eight precludes any CI presentation. A degree-eight CI would have type $(1,8)$ or $(2,4)$. Moreover, linking out $C_+$ in $Z$ gives a degree-sixteen curve of cycle $2[C_+]+2[C_-]$ and arithmetic genus
$$
p_a(C_+)+(4+5-4)(16-4)/2=30.
$$
A $(4,4)$ CI has genus $1+16(4+4-4)/2=33$. Thus even the correct weighted residual inside the original CI has the wrong genus. The smaller CI requires a change of scheme structure. For example the [quartic pencil classification](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/quartic_chow_pencils.md) gives
$$
F_{44}=xJ-yH,\qquad G_{44}=D-xH+yJ,\qquad
x^2G_{44}=(z^2+xy)F_{44}+H^2.
$$
On $x\ne0$ this gives the doubles at the generic points of both components. On $x=0$, $F_{44}=-z^2y^2$ and $G_{44}=y^4-z^2w^2$, so only the two endpoints are present. This proves properness and the cycle directly. The positive conclusion is the separate realization $2[C_+]+2[C_-]$.


## 6. The next geometric lemma to test

[Valjakas Djaljapayan, *Smooth rational quartics and set-theoretic complete intersections*, Theorem 1.1, preprint dated 16 December 2026](https://arxiv.org/pdf/2612.26121) proves that over an algebraically closed field of characteristic zero both positive degrees defining a smooth rational quartic set-theoretically must be at least five. Since $4\mid ab$, the first remaining product is $36$ from $(6,6)$. This is the reason to take the ruling calculation to sextics. The theorem does not decide that case.

**Existing reductions.** For a hypothetical singleton sextic pair with multiplicity nine, take $Q=V(q)$ to be the unique quadric of the curve. Divide the two restrictions to $Q$ by the equation of $C$ there. The two residual sections of type $(5,3)$ cut a finite scheme of length $30$ supported on $C$. A general member meets $C$ in degree $18$, and the fixed divisor of these restrictions to $C$ has degree at least $10$. These are different intersection numbers. No ten-point orbit is assumed. See the [sextic reduction](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_pair_reduction.md), [R-0130](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/singleton_sextic_residual_gcd_ten.md), and the [two cuts](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_residual_two_cuts.md). There is also a distinct, established use of ruling maps to exclude two translates on a common quadric in [R-0091](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/sextic_single_spectral_quadric.md).

Consider just the degree-ten case with a general pencil surface having only rational double points. The [ADE reduction](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_ade_reduction.md) gives three possible primitive triple orbits. Fix such a triple $T$. Its successive layers are $L=\mathcal O(-6),L^2$, and its first relation is $M=\mathcal O(-8)$, where integers on the curve denote degrees on $\mathbf P^1$. The class $\mu$ of $q$ in $L(2)$ is a nonzero binary quadratic. The [intrinsic contact calculation](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_triple_intrinsic_contact.md) provides the equation bundle
$$
0\longrightarrow\mathcal O(6)\longrightarrow
\mathcal E=(\mathcal I_T/\mathcal I_C\mathcal I_T)(6)
\longrightarrow\mathcal O(16)\longrightarrow0.
$$
The twist of this ambient ideal quotient by six adds $24$ to the line bundle degrees.

**What remains after fixing the doubled quadric.** Fix ordered sextic restrictions modulo $q^2$ that admit lifts $U,V$ through $T$. Require the length-thirty residual scheme, exact degree-ten fixed divisor, and the necessary local conditions in the [two-cut tests](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_residual_two_cuts.md) and [cubic and slice comparison](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_cubic_compatibility.md). These are tests on candidate data. Do not assume an actual singleton CI.

The first symbols of $U,V$ in $\mathcal O(16)$ are $\delta f,\delta g$. Here $\delta$ has degree eight and the two octics $f,g$ have no common zero. Indeed the fixed divisor on the quadric is the sum of the first-symbol gcd divisor and the divisor of $\mu$, of degree two. The octic pencil describes the moving contact on $C$. See [pencil ramification](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/carriers/sextic_pencil_ramification.md).

Take the determinant $\Omega_3$ of the images of $U,V$ in $\mathcal E$. It has degree $22$. In any local splitting the common factor $\delta$ in the first row divides it, giving a global form
$$
\mathcal B=\Omega_3/\delta\ \in H^0(\mathcal O(14)).
$$
At the generic point, write $\mathcal I_T=(y,s^3)$ and $\mathcal I_C=(y,s)$. Then the two rows record the linear coefficient of $y$ and the coefficient of $s^3$ after passage to the equation module. Eliminating $y$ with a nonzero first coefficient shows that $\Omega_3=0$ is precisely the condition for contact at least four there.

Two sextic lifts of the same restriction modulo $q^2$ differ by $q^2$ times a quadric. On $T$ the class of $q^2$ is generically nonzero in the last layer. Thus a difference vanishing on $T$ requires that quadric to vanish on $C$, so it is a scalar times $q$. Conversely $q^3$ vanishes on $T$. Consequently the whole remaining freedom is
$$
(U,V)\longmapsto (U+cq^3,V+dq^3),\qquad c,d\in k.
$$
The section of the kernel line given by $q^3$ is $\mu^3$. With one choice of determinant sign, $\mathcal B$ changes by $\mu^3(df-cg)$. Thus its class in
$$
H^0(\mathcal O(14))\big/\mu^3\langle f,g\rangle
$$
is independent of the lifts. A change of basis of the ordered pair rescales the determinant and preserves the vanishing test. The class vanishes exactly when a global lift through $T$ with contact at least four exists. In that event the correction is unique for the chosen ordered restrictions.

**Question for the next lemma.** Must this class be nonzero for every candidate passing the stated preliminary tests? Geometrically, if the degree-fourteen section vanishes on three times the quadric contact divisor, does the remaining octic necessarily miss the very pencil that moves the first contacts? Include the zero section as passing membership. Locally the pencil has no base points, so divisibility alone cannot decide this global requirement.

Universal nonvanishing would rule out this degree-ten primitive ADE case. A vanishing example would determine a unique pair of corrected equations for the given restrictions, still subject to properness, contact through degree eight and the complete support condition. Neither outcome would by itself settle the general characteristic-zero question. This proposed test uses no sign symmetry and requires no prescribed orbit of marked points.
