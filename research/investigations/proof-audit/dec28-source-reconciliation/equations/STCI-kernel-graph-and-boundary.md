# The kernel graph and the common-factor boundary

Research note • 25 December 2026 • Provisional deductions, with proofs

Work over an algebraically closed field of characteristic zero. Fix the smooth rational quartic $C=[s^4:s^3t:st^3:t^4]$ in $\mathbf P^3$ and its quadric $Q$. Write $S=k[z,x,y,w]$, $N_j=\dim S_j$ (zero for negative indices), $a\le b$, $4\mid ab$, $m=ab/4$, $g=a+b$. Use the sheaf power neighborhood $W_m=V(\mathcal I_C^m)$ and
$$
T=H^0(\omega_{W_m}(4-g))=H^1(\mathcal O_{W_m}(g-4))^\vee,\qquad
K_j(\alpha)=\{P\in S_j:P\alpha=0\}.
$$
All closure and component claims below use reduced spaces unless scheme structure is specified. The deductions in §§3–6 do not assume existence of an STCI, except when testing a hypothetical arc or orbit.

**Main point.** For a genuine boundary arc, the special pair has a gcd of degree $h$. Its limiting dualizing class has a minimal equation of degree $e$. On a general line $h$ counts all positive elementary-divisor exponents, and $e$ counts those attaining the maximum. The leading principal subresultant at index $e$ records a specific residual curve cycle. This gives a test of compatibility of the two limits.

## 1. Verification of the rank criterion

The [one-rank proof](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/rank.tex) checks out. Here is the part of the argument needed below. The annihilator defines a pure curve $X$ since its structure sheaf embeds into a twist of a dualizing sheaf of a Cohen–Macaulay curve. The graded kernel ideal is saturated. Pick a least equation $H$ of degree $e<g$, and put $D_H=V(H)$, $c=g-e$. Dualizing the ideal sequence on this Gorenstein hypersurface lifts $\alpha$ uniquely to
$$
\varphi:\mathcal I_{X/D_H}\longrightarrow\mathcal O_{D_H}(-c).
$$
Indeed $H^0,H^1$ of the target vanish. At the generic point of a prime factor $P$ of $H$, a nonunit multiplier would lie in $(P)$, so $(H/P)\varphi$ would be zero at every generic point of $D_H$. Purity then forces $(H/P)\alpha=0$. This proves generic invertibility even for repeated factors. The source embeds in the pure surface ring, so the map is injective. Its image, untwisted, is the ideal of a pure curve $Z$ or the unit ideal, by depth at closed points. Consequently
$$
\deg X=ec+\deg Z,\qquad
0\to HS_{j-e}\to K_j\to H^0(\mathcal I_{Z/D_H}(j-c))\to0. \tag{1}
$$
The last surjection uses $H^1(\mathcal O_{\mathbf P^3}(j-e))=0$.

For $a=b=n$, if $e<n$, (1) gives **$K_j=HS_{j-e}$ for every $j<2n-e$**. Thus $K_e=kH$ and $\dim K_n=N_{n-e}\ge4$. If $e=n$, dimension two is equivalent to $Z=\varnothing$, and the resulting principal ideal on $D_H$ lifts to a regular mate of degree $n$. If $e>n$ there is no kernel. Conversely the CI is contained in $W_m$ by generic length and purity, and adjunction and connectedness supply a unique line. In particular
$$
U=D\setminus B,\qquad D=\{\dim K_n\ge2\},\qquad B=\{K_{n-1}\ne0\}.
$$
There is no dimension three. With the minors retained, the complement is the exact-rank scheme. For equal degrees the kernel bundle supplies a relative regular pair, and relative Koszul duality identifies its critical section with the given line fiberwise and locally over the base. This describes CIs **contained in $W_m$**. A Chow fiber on nonreduced test bases requires separate attention, as explained in [families.tex](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/families.tex).

For unequal degrees use $D_{a,b}=\{\dim K_b\ge N_{b-a}+1\}$ and $B_{a,b}=\{K_{a-1}\ne0\}$. When $a\le e\le b$, the bound from (1) is $N_{b-e}+N_{e-a}\le N_{b-a}+1$, strictly smaller away from the endpoints by strict convexity. Equality forces $Z=\varnothing$ and then $e=a$ by minimality. When $e<a$, the multiples alone exceed the threshold and exhaust $K_b$. Thus the same open description holds. A limiting unequal-degree pair should be chosen in the projective bundle of degree-$b$ mates modulo the multiples of the first equation. In particular its special mate is nonzero modulo those multiples.

## 2. Three different closures to keep separate

Use equal degrees in this section. Write $\mu$ for the universal degree-$n$ multiplication matrix. On $\mathbf P T$ use
$$
\mathcal I_{\bar U}=\sqrt{\mathcal I_D:\mathcal I_B^\infty}.
$$
For the scheme-theoretic closure of the exact-rank scheme, omit the radical. Inside $D\times\mathrm{Gr}(2,S_n)$ impose $\mu(\alpha)V=0$ on the tautological plane $V$. Saturate this incidence by the pullback of $\mathcal I_B$ and reduce to obtain $\Gamma$. It is the graph closure, equivalently the Nash transformation of $\operatorname{coker}(\mu^\vee)$ on $\bar U$ with its rank-two quotient convention. The unsaturated incidence over a point of $B$ has fiber $\mathrm{Gr}(2,HS_{n-e})$. The actual fiber is contained in that Grassmannian. Equality requires a lifting argument.

On the Grassmannian alone let $\mathcal R(V)$ denote the vector of coefficients of the line resultant in Plücker coordinates of the variable line. Its base locus is exactly the common-factor locus, since a general line avoids a proper intersection. Impose proportionality to $\mathrm{Ch}_C^m$ by wedge equations, then saturate by the ideal of all coefficients of $\mathcal R$ and reduce. This gives the image of $\Gamma$ by projectivity and the set-theoretic Chow criterion on proper pairs. Taking a fiber after closing the graph of the *varying* Chow map can introduce limits with moving support. That operation alone does not compute this fixed-support closure.

On $\Gamma$, lying over $B$ is equivalent to having a common factor. Indeed (1) supplies one direction, and every interior pencil is proper. Write $F_0=HA,\ G_0=HB'$ and $h=\deg\gcd(F_0,G_0)$. Then $e\le h<n$. The zero set of every prime factor of $H$ contains $C$ by generic invertibility of any other factor on $X$ and purity. Extra factors of the gcd need not be assigned this property by the argument.

## 3. Extraneous components occur in every even degree at least six

Let $\ell$ be the generic length of $X$ on $C$. On $\bar U$ one has $\ell\le m$. Indeed at the generic point this length is the rank of multiplication by the class from the fixed Artin neighborhood into its dualizing module, with a coefficient field chosen. The rank bound is closed. Equivalently take a flat limit and use that the limiting equations in every degree kill the limiting class.

Here is a family violating that bound. Write $C_s=sC$ on $Q\simeq\mathbf P^1\times\mathbf P^1$, of class $(s,3s)$, and $Y=V(\mathcal I_C^m+(Q^2))$. Locally the ideal of $C$ has parameters $Q,v$, giving
$$
0\to\mathcal O_{C_{m-1}}(-2)\xrightarrow{Q}\mathcal O_Y\to\mathcal O_{C_m}\to0 .
$$
Twist by $k_0=2n-4$. Since $m\ge k_0+1$ for $n\ge6$, all sections on $C_m$ lift from the ambient space by the quadric sequence and Künneth. Thus the first term injects on $H^1$. For $s\ge k_0$,
$$
h^1(\mathcal O_{C_s}(k_0-2))=(s-k_0+1)(3s-k_0+1).
$$
This grows strictly from $s=m-2$ to $m-1$ (the value at $k_0-1$ is zero). Hence there is a dual class on $C_{m-1}$ nonzero on the kernel of restriction in cohomology to $C_{m-2}$. It has full generic cyclic length $m-1$, since a shorter pure subscheme of $C_{m-1}$ is contained in $C_{m-2}$. Lift the class by the preceding injection, then include it by duality in $T$. The resulting $\alpha$ has $Q^2\alpha=0$ and $Q\alpha$ of length $m-1$.

On the cyclic module of $\alpha$, $Q$ is square-zero, so its image lies in its kernel. Therefore $\ell\ge2(m-1)>m$. These points belong to $B$ and lie outside $\bar U$. Every irreducible component of $D$ passing through such a point lies entirely in $B$, since otherwise its open part would be dense. In particular, nonemptiness of $D$ gives no evidence of existence even in arbitrarily high degrees.

## 4. The two contact orders on a genuine arc

Take an arc over a DVR with uniformizer $t$, generically in the CI locus and specializing to the boundary. Choose primitive lifts $F_t,G_t,\alpha_t$ in local frames, adapted as in §1. Via local cohomology on the generic fiber write
$$
\alpha_t=\delta_t[1/(F_tG_t)],\qquad d=\operatorname{ord}_t\delta_t.
$$
The bracket denotes the ordered Čech fraction. For a general line $L$ disjoint from $C$, let $r$ be the order of the binary resultant. It is the same for every disjoint line since the generic resultant is a scalar times $\mathrm{Ch}_C^m$. Both orders are unchanged by unit choices of frames.

**Claim.** On a general line, exactly $h$ Smith exponents of the Sylvester matrix are positive. Their largest value is $d$, and exactly $e$ attain it. In particular
$$
\boxed{ed+(h-e)\ \le\ r\ \le\ hd-(h-e).} \tag{2}
$$
If $h=e$ then $r=ed$. If $h>e$ then $d\ge2$ and $ed<r<hd$.

**Restriction to lines.** A class in $H^2_{I_C}(S)_{-g}$ restricts to $H^1(L,\mathcal O_L(-g))$ by the complement description of local cohomology. On an affine cone one restricts first to the punctured two-plane over $L$ and takes graded degree $-g$. This works over the DVR for the fixed module $T$. Pair with binary forms of degree $g-2$ by Serre duality. Choose affine coordinate $x$ on $L$ and a general point at infinity. For a fraction $P/[F,G]$ the resulting functional on dehomogenized polynomials is, up to a fixed sign,
$$
p\longmapsto f_\infty^{-1}[x^{a-1}]\big(pP/G\bmod F\big), \qquad f_\infty=F(\infty).
\tag{3}
$$
Here and below the notation $P/[F,G]$ means $P$ times the ordered fraction. Formula (3) follows by taking the sum of residues at the roots of $F$, or by replacing $pP/G$ by its remainder there and extracting the coefficient at infinity. It works with repeated roots.

For the special class choose an auxiliary equation $J\in I_X$ of sufficiently high degree $q$ coprime to $H$. The multiplier in (1) gives $P=\varphi(J)$ modulo $H$, lifted in degree $q-c$. Then $\alpha_0=P/[H,J]$ up to a scalar. Indeed on $D_H$ the multiplier is $P/J$, and its connecting class is represented by this fraction. Equivalently use the Koszul identification for the regular pair $(H,J)$ in the rank proof. Minimality gives $\gcd(H,P)=1$, and the image ideal in (1) yields
$$
[V(H,P)]-[V(H,J)]=[Z]-[X]. \tag{4}
$$
For example, quotient $\mathcal I_{X/D_H}$ by $(J)$ and use its isomorphism, with twist, to $\mathcal I_{Z/D_H}/(P)$. This proves (4) even on a nonreduced $D_H$.

For clarity, when $V(H,J)$ has extra components, the fraction is first a class supported on that complete intersection. The inclusion of supports carries the class on $C$ to this representative. Restrict on the common open of lines missing $V(H,J)$.

**Smith calculation.** Put $E=R[x]/(F_t)$, with $R$ the DVR and $f_\infty$ a unit, and let $M$ be multiplication by $G_t$ on $E$. Division by $F_t$ eliminates the other block of the Sylvester map by invertible operations. Thus $M$ has the same positive exponents, whose sum is $r$. Reduction modulo $t$ gives corank $h$, since a general line avoids the proper intersection of the coprime quotients by the full gcd.

Let $M_a(\alpha)$ denote the $a\times a$ moment matrix $(\alpha_L(x^{i+j}))_{0\le i,j<a}$, homogenizing the arguments to degree $g-2$. By (3), $M_a(\alpha_t)$ is $\delta_t M^{-1}$ multiplied on the left by an invertible matrix over $R$. The latter is the perfect top-coefficient pairing on $E$ divided by $f_\infty$ (anti-triangular with unit antidiagonal). The special matrix has rank exactly $e$ by (3) for $P/[H,J]$, since $P/J$ is a unit modulo $H|_L$ and polynomials through degree $e-1$ span its quotient. Thus all exponents are at most $d$ and precisely $e$ attain $d$. This proves (2). In particular $H|_L$ generates the annihilator of the image of the reduced operator $\delta_t M^{-1}\bmod t$ on $k[x]/(F_0)$. This identifies the factor itself, including multiplicities.

## 5. What the residual cycle must be

Write $\mathrm{psc}_e$ for the principal subresultant coefficient of index $e$ on a framed line. For general $L$ and infinity point $p_\infty$ on it, the identity below holds up to a single nonzero scalar independent of the frame and line.
$$
\boxed{
\operatorname{ord}_t\mathrm{psc}_e(F_t,G_t)=r-ed,\qquad
[t^{r-ed}]\mathrm{psc}_e(F_t,G_t)
\mathrel{\sim} H(p_\infty)^{g-2e}\,
\mathrm{Ch}_Z(L)\,\mathrm{Ch}_C(L)^{m-\ell}.
} \tag{5}
$$
Evaluate all binary forms in the same frame, including the vector representing infinity. Here $\sim$ denotes equality up to that scalar. The Chow forms are evaluated on the corresponding exterior product. The residual cycle has degree $(a-e)(b-e)$ by (1).

**Proof.** For $j\le a$, write $M_j$ for the top-left $j$-square moment block. The elementary determinant identity is
$$
\mathrm{psc}_j(F_t,G_t)=\pm\operatorname{Res}(F_t,G_t)\,
\delta_t^{-j}\det M_j(\alpha_t).
$$
Indeed the truncated Sylvester map multiplies polynomials of degrees $<b-j,<a-j$ by $F_t,G_t$ respectively and retains output powers $j$ through $g-j-1$. Eliminate the first block by division. Its determinant contributes $f_\infty^{b-j}$, and what remains is the minor of $M$ in rows $j,\ldots,a-1$ and columns $0,\ldots,a-j-1$. Jacobi's complementary minor identity for $M^{-1}$, followed by the top-coefficient pairing in (3), gives the formula. This argument includes $j=a$ with the empty determinant convention. As a small check, the determinant formula up to sign was verified at every index for degrees $(3,3),(3,5),(4,6)$ with $F=3(x-1)^2(x+2)^{a-2}$ and $G=5x^b+7x+1$.

At $j=e$, (3) for the special class gives
$$
\det M_e(\alpha_0)\mathrel{\sim} H(p_\infty)^{-e}\operatorname{Norm}_{k[x]/H}(P/J)
=H(p_\infty)^{g-2e}\frac{\operatorname{Res}(H,P)}{\operatorname{Res}(H,J)}
$$
up to the same freedom of scalar. The exponent follows from $\deg J-\deg P=c$. Apply (4) to the ratio of Chow forms and use $[X]=\ell[C]$. This proves (5).

**When $h=e$**, the coefficient in (5) is already the special principal subresultant. Substituting $F_0=HA,\ G_0=HB'$ in the truncated Sylvester determinant factors out $H(p_\infty)^{g-2e}$ by triangular multiplication. Thus
$$
\boxed{[V(A,B')]=[Z]+(m-\ell)[C].} \tag{6}
$$
In particular, if $\ell=m$, the cofactor CI must realize precisely the cycle of the biliaison residual. This asserts equality of cycles, even if the schemes have different Rao modules. If $\ell<m$, the cofactors have to supply the lost length on $C$ as well. For $h>e$ the cofactor intersection has a surface component. In this case (5) gives the required leading coefficient after a positive order of cancellation. Replacing it by (6) would be invalid.

## 6. What a log structure adds

Return to $a=b=n$. On the reduced graph set $\mathcal A=\mathcal O_{\mathbf P T}(1)$ and $\mathcal P=\mathcal O_{\mathrm{Gr}}(1)$, pulled back. Choose any fixed disjoint framed line $L$. Three sections describe the boundary.

* $R_L=\operatorname{Res}_L(F,G)$ of $\mathcal P^n$.
* $D_L=\det M_n(\alpha)$ of $\mathcal A^n$.
* $\delta$ of $\mathcal A\otimes\mathcal P$, the adjunction scalar of §4.

For regular extension of the third section, apply $\alpha_L$ to the binary Jacobian of $F,G$ and divide by $n^2$, fixing the residue sign. Euler's formula and (3) give the claimed scalar on the dense open (the sum of local multiplicities is $n$ for $F|_L$). In particular it is independent of the frame with the duality convention induced by the frame. The determinant identity at $j=n$ gives, after choosing signs,
$$
R_LD_L=\delta^n,\qquad
\operatorname{div}R_L+\operatorname{div}D_L=n\operatorname{div}\delta. \tag{7}
$$
All three zero sets have exactly the boundary as support. For $D_L$ this follows from the general-line rank calculation and closedness of rank drop as $L$ varies among disjoint lines. For $R_L$ it follows from the common factor and the fixed Chow cycle. These are effective Cartier divisors on the reduced graph, since no component lies entirely in the boundary. The divisor of $\delta$ is ample by the product embedding. In fact $D_L$ cuts out $B$ set-theoretically already on $D$, so $U$ is affine. The latter is also known from the equation-side Chow description.

Use the divisorial log structure of the open immersion on the normalization, or record the three local equations with (7) modulo units. No log smoothness is asserted. The order relation $r+\operatorname{ord}D_L=nd$ alone does little. Its refinement by ranks, (2), and the leading coefficient (5) restrict actual arcs. If $e$ and $h$ are fixed generically on a boundary divisor, (2) applies to its valuation. On the normalization of an integral complete curve meeting the interior, sums of $r$ and $d$ are $n\deg\mathcal P$ and $\deg\mathcal A+\deg\mathcal P$. Thus the ratio of these two numbers is a $d$-weighted average of the local $r/d$.

**An orbit test.** Use weights $(0,1,3,4)$ on the variables, act by substitution, and take the minimum-weight end. Let $w$ be the least Plücker weight and $-\lambda$ the least weight in the critical local cohomology class. Put $u=4n-w$ and $v=\lambda-4n$. On the invariant disjoint line $z=w_{\rm coord}=0$ the binary resultant has weight $4n^2$. Normalizing the two equations subtracts $nw$ from that weight. The Čech fraction transforms contragrediently under a basis change of the equations. Hence
$$
r=nu,\qquad d=\lambda-w=u+v,\qquad
e(u+v)+(h-e)\le nu\le h(u+v)-(h-e). \tag{8}
$$
For $h=e$ this forces $(n-e)u=ev$. At the other end reverse coordinates. The sign-invariant ACM obstruction in [motion.tex](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/motion.tex) ensures neither end can remain in $U$ for a singleton in characteristic zero. Its trace identity has nonzero right hand side for a singleton and zero left hand side under the half-turn. Thus existence forces two genuine boundary arcs obeying these tests.


**Small illustration, conditional on the branch's sextic inputs.** In the quartic case of [weights.md](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/weights.md) and [corrections.md](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/corrections.md), $n=6$, $H$ has degree and weight four, $\ell=9$, the projection functional has label $\rho=27$, and the pencil contains $z^2H$. The local cohomology weight is $-\rho-4$ because extracting the $x^{-1}y^{-1}$ coefficient adds four to the weight. Thus $v=7$. If the other quadratic cofactor has weight $j$, $w=8+j$. The lower inequality $6u\ge4(u+7)$ forces $u\ge14$, hence $j\le2$. Independence leaves only

| Special pencil divided by $H$ | $h$ | $r$ | $d$ | Positive exponents on a general line |
|---|---:|---:|---:|---|
| $\langle z^2,zx\rangle$ | 5 | 90 | 22 | $22,22,22,22,2$ |
| $\langle z^2,x^2\rangle$ | 4 | 84 | 21 | $21,21,21,21$ |

For example $\langle z^2,zy\rangle$ passes the shared-line condition in [firstlift.md](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/firstlift.md) but fails (8). Neither remaining pencil is asserted to lift. In the first row (5) fixes a coefficient at order two, in the second row (6) requires $4[V(z,x)]$. The sextic classification inputs are used only for this illustration.

## 7. Overlap and limits of the conclusions

* The fixed-support rank test, the relative qualification, and the stronger torus-fixed biliaison argument are already in the pinned branch, including [biliaison.tex](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/biliaison.tex). The [first lift](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/firstlift.md) studies lifting $H$ itself. Its Smith matrix differs from the line Sylvester matrix here.
* Main already contains [apolar recognition](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_apolar_realization.md), [affineness of equal-degree Chow fibers](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_source_parameter_geometry.md), [adapted generators and determinant indices](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_matched_equation_layers.md), the [local common-quadric blowup](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/common_quadric_resultant_blowup.md) and the [signed higher cut](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/common_quadric_higher_cancellation.md). The last two give finer information about that center. Formula (6) makes the signed correction $[X]-[Z]$ for a genuine arc with full gcd $H$.
* [Hartshorne, §3](https://arxiv.org/abs/math/0301162) supplies generalized divisor and biliaison theory. [Hartshorne–Polini](https://arxiv.org/abs/1907.05472) treat coregular sequences in local cohomology. [Yasuda, §1.4](https://doi.org/10.1112/S0010437X0700276X) gives the module Nash transformation for a reduced Noetherian base and a sheaf generically locally free of constant rank. [Eisenbud–Schreyer](https://arxiv.org/abs/math/0111040) identify Chow determinants for sheaves with the Chow form of their cycle. [Noferini–Williams](https://arxiv.org/abs/1908.07331) study companion-ring Smith forms over elementary divisor domains with monic modulus. [Caruso, p. 9](https://xavier.caruso.ovh/papers/publis/euclide.pdf) describes truncated Sylvester determinants. [Abramovich's lectures](https://www.math.brown.edu/dabramov/LOGGEOM/lectures-satellite-handout.pdf) give the divisorial log construction. None of these inputs by itself decides nonemptiness of this fixed-support locus.
* For the smooth rational quartic over an algebraically closed field of characteristic zero, [Djaljapayan, Theorem 1.1](https://arxiv.org/abs/2612.26121) excludes a degree at most four. A [separate computer-assisted manuscript, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1) reports exclusion through five. No part here depends on the latter verification.
* The double-quadric example, the identification of the top Smith multiplicity with $e$, and the leading residual-cycle formula are deductions in this note. I found no exact counterpart in the sources checked. No priority claim is intended.

**Remaining question.** For a candidate boundary point, (5) prescribes a polynomial in the variable line, including its order in the deformation parameter. The missing condition is simultaneous liftability of that polynomial by one global family with all resultant coefficients proportional to the fixed Chow form at every order. The log equations, cycles and inequalities give necessary tests. They do not classify the graph fibers or decide unrestricted STCI existence.

