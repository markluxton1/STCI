# Which residual cycles admit dualizing jets?

25 December 2026 · Research note for the rational quartic · Provisional arguments in arbitrary bidegree

A residual cycle has to support a particular generalized divisor. The contact order bounds how thick this divisor can be relative to the two cofactors. There is also an exact extension test on **one moving hypersurface**, with no unknown dualizing jet in it.

## 1. Setting and prior work

Work over an algebraically closed field of characteristic zero. Put $C=[s^4:s^3t:st^3:t^4]$ in $\mathbf P^3$, $S=\Bbbk[z,x,y,w]$, $a\le b$, $4m=ab$, $g=a+b$ and $W_m=V(\mathcal I_C^m)$. The critical space is
$$
T=H^1(W_m,\mathcal O_{W_m}(g-4))^\vee
  =(0:_{H^2_{I_C}(S)} I_C^m)_{-g}.
$$
Use one end at a time. Write $\alpha\in T$ for a nonzero limiting eigenclass, $X$ for its annihilator scheme, $\ell\le m$ for its generic length and $H$ for its least equation, of degree $e<a$. Write $D=V(H)$ and $c=g-e$.

* [Hartshorne, Generalized Divisors and Biliaison, §§1–3](https://arxiv.org/abs/math/0301162) supplies the divisor theory on $S_2$ schemes. Here a hypersurface is Gorenstein and the ideal of a pure curve on it is maximal Cohen–Macaulay. Elementary biliaison shifts the deficiency module. [Hartshorne–Polini](https://arxiv.org/abs/1907.05472) give the general local cohomology approach to STCI. The passage from sections off the support to multipliers is the ideal transform construction, as in [Brodmann–Sharp](https://www.cambridge.org/core/books/abs/local-cohomology/links-with-sheaf-cohomology/9EACDB7083634071B646C0A40CC41CBD).
* The pinned [rank argument](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/rank.tex) supplies the unique multiplier below. The [boundary argument](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/biliaison.tex) uses the sign involution obstruction to ACM for an invariant singleton in characteristic zero. It gives a nonempty, non-ACM residual at an actual torus end. The [first lifting failure](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/firstlift.md) detects a common component via a section of $\omega_Z(4)$ under its stated hypotheses. The [common quadric cancellation argument](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/common_quadric_higher_cancellation.md) treats higher cuts on the quadric.
* For the original support problem [Djaljapayan, Theorem 1.1](https://arxiv.org/abs/2612.26121) excludes a defining surface of degree at most four for a smooth rational quartic in characteristic zero. The degree of an actual generator and that of a common factor of a limit play different roles here.

The gap addressed here is the relation between the scalar contact order, the duration of lifting $H$, and the **whole** residual scheme. I did not find the power containment below in the sources checked. No claim of priority is intended.

## 2. Starting with a cycle

The multiplier of the rank argument and its reciprocal are generically invertible rational sections $\varphi,\psi=\varphi^{-1}$ on $D$ of twists $-c,c$, respectively. Use the total quotient sheaf, retaining nilpotents at generic points. In local frames,
$$
\mathcal I_{X/D}=(\mathcal O_D:\varphi),\qquad
\mathcal I_{Z/D}=\varphi\mathcal I_{X/D}=(\mathcal O_D:\psi),
\qquad \deg Z=4\ell-ec. \tag{1}
$$
Indeed the connecting class of $\varphi$ is $\alpha$. A local multiplier kills this class precisely when its product with $\varphi$ extends regularly. The reverse colon follows by inverting $\varphi$. Equivalently one can compute the annihilator locally in the dualized ideal sequence on $D$.

Thus for a proposed effective cycle $\Gamma$ one first needs a pure $Z$ of that cycle on $D$ and a rational $\psi$ of twist $c$ with **exact** denominator $\mathcal I_{Z/D}$. The image $\psi\mathcal I_{Z/D}$, with twists understood, must be the ideal of a pure $X$ supported on $C$ of length $\ell\le m$. These conditions recover the leading class by the same connecting map. Indeed the inverse denominator is then exactly $\mathcal I_{X/D}$, and $\mathcal I_C^m$ kills $\mathcal O_X$ by generic length and purity. Require the appropriate torus character for an eigenclass. The kernel sequence gives $K_j=HS_{j-e}$ for $j<c$, so no lower equation intervenes.

Away from $C$ the scheme $Z$ is Cartier on $D$, cut by $\varphi$. In particular each component $R\ne C$ of $\Gamma$ of multiplicity $z_R$ has to satisfy
$$
 z_R=\operatorname{length}\mathcal O_{D,\eta_R}/(\varphi)
 \ \ge\ \operatorname{mult}\mathcal O_{D,\eta_R}.
$$
This is the parameter ideal bound in a one-dimensional Cohen–Macaulay local ring. A simple external component must lie generically in the smooth locus. At $C$ use (1) directly.

## 3. What the contact order forces

Let $u$ be the local orbit parameter, and write $F(0)=HA,\ G(0)=HB$ for the two rows of degrees $a,b$. Allow a larger gcd. A jet through order $d$ is
$$
\beta=\alpha+u\beta_1+\cdots+u^d\beta_d\in T\otimes R_d,
\qquad R_d=\Bbbk[u]/(u^{d+1}),
$$
annihilated by both rows and with ordered residue scalar $\gamma u^d$ for $\gamma\ne0$. Section 4 identifies the scalar intrinsically. Let $k\ge1$ be **any** precision through which $H$ lifts against the jet, so a degree-$e$ row $H_u$ starting at $H$ satisfies $H_u\beta=0\bmod u^k$. Precision one is automatic. Dividing successively by $H_u$ gives
$$
 F=H_u A_u+u^k P,\qquad G=H_u B_u+u^k Q .
$$
Indeed each successive leading remainder before order $k$ kills $\alpha$, and both row degrees are less than $c$. The proof uses lifting against the class. A factorization of the equations by itself need not supply this hypothesis.

**Contact bound.** Put $J=(A,B)\mathcal O_D$, using ideal sheaves, and
$$
 \nu=\min\{i\ge0:J^i\mathcal O_Z=0\}
$$
with value infinity if the set is empty. Then
$$
 \boxed{\quad J^{\lfloor d/k\rfloor-1}\subseteq\mathcal I_{Z/D},
       \qquad d\ge(\nu+1)k.\quad} \tag{2}
$$
In particular $k\le d$. No smoothness, squarefreeness, coprimality or full-length assumption is needed for (2). The proof is in §5.

Purity makes $\nu$ the maximum of the nilpotence indices on the generic Artin rings of the components. Thus each component must be in $V(A,B)$. Where $D$ is regular at the generic curve point this is simply $z_R\le\lfloor d/k-1\rfloor\,\min(v_R(A),v_R(B))$. At a singular curve point the actual Artin ring matters. For example in the transverse plane the two schemes $(x^2,y^2)$ and $(y,x^4)$ both have length four. The ideal $(x^2,y^2)$ has indices one and two on them. Both are Cartier on the same transverse hypersurface $y^2-x^4=0$, cut there by the nonzerodivisors $x^2$ and $y$ respectively. This illustrates the index only.

**When the gcd is exactly $H$.** Then $Y=V(A,B)$ is a complete intersection. The cycle matching condition from the preceding two-end argument is
$$
 [Y]=[Z]+(m-\ell)[C]. \tag{3}
$$
If $\ell=m$ then $Y$ and $Z$ have equal degree. Index at most one would give $Z\subseteq Y$, hence equality by purity of $Y$. But $Y$ is ACM and the invariant singleton residual $Z$ is not. Consequently
$$
 \boxed{\ell=m,\ \gcd(A,B)=1\quad\Longrightarrow\quad d\ge3k}
$$
for the torus endpoints under discussion. Moreover (3) forces some repeated component along which the two generic schemes differ. If $D$ is smooth at the generic points of all components of $Z$, the ideals of $Y$ restricted to $D$ need not have the length of $Y$. One must separately check $Y\subset D$ before using uniqueness of divisors on smooth branches to infer equality. A reduced common cycle is already impossible by purity, regardless of the singularities of $D$. For $\ell<m$ the range $2k\le d<3k$ requires $Z\subseteq Y$, leaving cycle $(m-\ell)[C]$ in the difference.

## 4. Exact test on one moving surface

Fix the equation coefficients through order $d$. Put $U=\mathbf P^3\setminus C$, $\mathscr F=V(F)\subset\mathbf P^3_{R_d}$ and $\mathscr J=\mathcal I_C^m\mathcal O_{\mathscr F}$, meaning the image ideal. Let $p_0$ on $V(HA)\cap U$ be $A\widetilde\varphi$ for any local lift of $\varphi$ from $D\cap U$. Differences vanish modulo $HA$.

**Criterion.** A jet with initial class $\alpha$ and scalar $\gamma u^d$ exists exactly when there is
$$
 p\in H^0\big(\mathscr F,\mathcal H om(\mathscr J,\mathcal O_{\mathscr F}(-b))\big)
$$
such that
$$
  p\bmod u=p_0\quad\text{on }V(HA)\cap U,\qquad
  Gp=\gamma u^d\,\iota \quad\text{on }\mathscr F,\tag{4}
$$
where $\iota$ is the inclusion of $\mathscr J$. One can normalize $\gamma$ by scaling the initial line if its scale was free. Restriction in the first condition is only on $U$, avoiding any assumption about base change of a Hom sheaf. A prescribed lift $H_u$ through precision $k$ can also be imposed by requiring $H_u p$ on $\mathscr F\cap U_{R_{k-1}}$ to be zero, since $e-b<0$.

This is a linear image test on a projective scheme over an Artin ring. In particular one can restrict $p$ to the initial value first and then ask whether $\gamma u^d\iota-Gp$ is the image under $G$ of a section with zero initial value. The second check retains global gluing of the local solutions. If the data are homogeneous for the orbit action, take the required character summand of this test, since a torus is linearly reductive.

**Proof.** Identify $H^2_{I_C}(S)_{-g}$ with $H^1(U,\mathcal O(-g))$. The hypersurface sequence on $U_{R_d}$ gives an isomorphism
$$
 H^0(\mathscr F\cap U_{R_d},\mathcal O(-b))
 \xrightarrow{\ \partial_F\ }
 \ker\!\left(F:H^1(U,\mathcal O(-g))\otimes R_d
       \longrightarrow H^1(U,\mathcal O(-b))\otimes R_d\right)
$$
by Hartogs and $b>0$. The element over $\alpha$ at zero is $p_0$ by naturality. For a section $p$ on this open set, $\partial_F(p)$ is killed by $I_C^m$ precisely if every homogeneous generator $T'$ of that power makes $T'p$ extend to an ambient section of the corresponding twist. This follows by the same exact sequence in the shifted degrees. Equivalently $p$ defines the stated homomorphism. Indeed the extensions restricted to $\mathscr F$ respect all relations by uniqueness off $C$, since $\mathscr F$ is a hypersurface flat over $R_d$ with no associated point on $C$. Conversely every global section of a twist of $\mathcal O_{\mathscr F}$ lifts to projective space by $H^1(\mathcal O_{\mathbf P^3}(j))=0$ in every twist.

Finally $G\partial_F(p)=0$ if and only if $Gp$ on this open hypersurface comes from a constant in $R_d$. This constant is the ordered scalar. For example choose a Čech cocycle $b_{ij}$ for $\beta$ and primitives
$$
 p_j-p_i=F b_{ij},\qquad q_j-q_i=G b_{ij}.
$$
The sections $p_i,q_i$ have twists $-b,-a$. They give
$$
 Gp_i-Fq_i=s\in R_d .
$$
It agrees with $Gp$ modulo $F$. On a disjoint framed line, the connecting class of $p$ pairs with a polynomial by taking the top coefficient of its product with $p$ modulo the dehomogenized $f$, divided by the leading coefficient of $f$. Pairing with $x^{a-1}G$ gives the previous residue normalization after multiplying by that leading coefficient. This argument also works if the binary rows have a common factor at zero. Choose the sign of the connecting map consistently. This proves (4).

## 5. Proof of the power containment

Here the scalar identity controls successive divisions by the lifting precision. The construction produces actual homogeneous representatives of the products with $\psi$.

Use the primitives of §4 on affine opens of $U$. Suppress the open index. Write $v=(p,q)$ and $\Delta(R,S)=RG-SF$, so $\Delta(v)=\gamma u^d$. Modulo $u^k$ we have
$$
 v=l(A_u,B_u)
$$
locally, with $l\bmod(H,u)=\varphi$. Indeed choose a primitive $l$ for $H_u b_{ij}$ modulo $u^k$. The differences from the displayed equality glue in the negative twists $-b,-a$ and hence vanish. In particular $d\ge k$. Lift $l$ arbitrarily to higher orders locally. It is a unit at every generic point of $D$.

For clarity, extend all polynomial rows arbitrarily to power series before taking quotients. Identities involving $v$ are needed only through order $d$. Put $t=u^k$, $n=\lfloor d/k\rfloor$, $r=d-nk$. Use words in the two letters $A,B$, and write $w_u$ for their product with the moving cofactors, $w_0$ for the initial product. Start with
$$
 W_\emptyset=(A_u,B_u),\qquad L_\emptyset=A_u Q-B_u P,
 \qquad \Delta(W_\emptyset)=t L_\emptyset .
$$
A word $w$ of length $j-1$ will have $\Delta(W_w)=t^j L_w$. For $j<n$ we will prove that
$$
 L_w=H_u M_w+t N_w . \tag{5}
$$
Once (5) holds define
$$
\begin{aligned}
 W_{wA}&=A_u W_w+t^j(0,M_w), & L_{wA}&=A_u N_w-P M_w,\\
 W_{wB}&=B_u W_w-t^j(M_w,0), & L_{wB}&=B_u N_w-Q M_w .
\end{aligned}
$$
Applying $\Delta$ checks these formulas directly.

Here is the simultaneous induction proving (5). On each open there are local coefficients $l_v$ indexed by suffixes $v$ of $w$ (including the empty and full words), with $l_w=l$, such that
$$
 w_u(p,q)=\sum_{v\ {\rm suffix\ of}\ w}t^{j-1-|v|}l_v W_v+t^j(p',q').\tag{6}
$$
For the empty word this is the primitive identity above. Applying $\Delta$ and dividing by $t^j$ gives
$$
 \gamma u^{d-jk}w_u=\sum_{v\ {\rm suffix\ of}\ w}l_v L_v+Gp'-Fq'
       \pmod {u^{d+1-jk}} .\tag{7}
$$
For $j<n$ the left side is zero modulo $t$. All proper suffixes already satisfy (5). Reducing modulo $(H_u,t)$ leaves $l L_w=0$. Generic invertibility of $l$ gives (5) globally. In detail, the constant coefficient of $L_w$ vanishes at the generic points of the full hypersurface including its nilpotents, hence is divisible by $H$ by purity. Subtract that multiple of $H_u$ and repeat coefficient by coefficient through $u^{k-1}$. All quotients are homogeneous.

Substitute (5) back into (7) and cancel $H_u$ modulo $t$, which is legal since $H$ is nonzero in the ambient polynomial ring. This gives
$$
 A_u q'-B_u p'=\sum_v l_v M_v \pmod t .
$$
Multiplying (6) by $A_u$ and using the recursion leaves $t^j p' W_\emptyset$ modulo $t^{j+1}$ in addition to the terms with suffixes $vA$. Multiplication by $B_u$ leaves $t^j q' W_\emptyset$ and the terms with suffixes $vB$. This proves (6) at the next level. All reductions used at a nonterminal step are within the available precision.

At $j=n$ reduce (7) modulo $(H_u,u^{r+1})$. All proper suffixes disappear. Thus
$$
 l L_w=\gamma u^r w_u\pmod{(H_u,u^{r+1})}.
$$
The same successive division gives $L_w=H_u M_w+u^r R_w$ globally, with no division needed for $r=0$. Its last coefficient satisfies, as rational sections on $D$,
$$
 \boxed{\quad R_w(0)|_D=\gamma\,w_0\psi.\quad} \tag{8}
$$
The left side is regular. By (1), every product of $n-1$ cofactors belongs to $\mathcal I_{Z/D}$. This proves (2). The argument never divides by either cofactor. It includes the case where they vanish simultaneously on a component of $D$.

Equation (8) is stronger than the index test. For specified rows the same scalar must work for every product. For $k\le d<2k$ the empty word already makes $\psi$ regular. For $d=2k$ write $A_u Q-B_u P=H_u M+tN$. Then on $D$
$$
 \gamma A\psi=(A_u N-PM)_0,\qquad
 \gamma B\psi=(B_u N-QM)_0 .
$$
These are the first two required regular extensions. The formulas see the section as well as its divisor.

## 6. One check on the quartic endpoint of a sextic pair

This example is conditional on the provisional [conductor](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/conductor.md), [first lift](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/firstlift.md), [weight](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/weights.md) and [correction](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/corrections.md) inputs. Take
$$
 H=x^4-\lambda z^3w-\mu z^2xy,\qquad
 \lambda^9=1,\quad\lambda\ne1,\quad\mu=1-\lambda,
 \qquad [Z]=4L,\quad L=V(x,z).
$$
Use the weight-four case with $\rho=27$ and $\ell=m=9$. At the generic point of $L$ put $X'=xw^2/y^3,\ Z'=zw^3/y^4$. The transverse equation is
$$
 X'^4=Z'^2(\mu X'+\lambda Z').
$$
On the cusp branch $X'=v^2(\mu+\lambda v)$ and $Z'=v^3(\mu+\lambda v)$. Up to a unit from the residue field the descended multiplier is $Z'/(1-v)^9$ on this branch, with linear part $Z'$ in the transverse ring. Its coefficient of $X'^2$ is $9/\mu$ by comparing the coefficient of $v^4$. Hence modulo $\varphi$ one has
$$
 Z'=-(9/\mu)X'^2+O(X'^3).
$$
Substitution into the transverse equation gives the residual algebra $K[[X']]/(X'^4)$ over the function field $K$ of $L$. Thus the ideals $(z^2,x^2)$ and $(z^2,zx)$ act respectively as $(X'^2)$ and $(X'^3)$. Both have $\nu=2$. The second case needs the nonzero quadratic coefficient.

For the two candidate pencils of the preceding kernel note the critical weight is $-31$ and the initial weight sums are $10$ and $9$, respectively. Thus their scalar orders are $21$ and $22$ by the torus character of the ordered fraction. Both give $k\le7$ by (2). Combining with the repository's lower bound on the first failed lifting order, an actual such endpoint must satisfy
$$
                         5\le k_{\max}\le7 .
$$
Here $k_{\max}$ denotes the largest precision of lifting $H$ against the actual translating class, equivalently the order of its first unremovable error. This narrows the previously allowed ranges. It does not construct either pencil.

## 7. Returning to the two ends

For fixed leading generalized divisors and proposed contact orders, use (2) at each end to discard impossible choices. Test (5) and (8) if row coefficients are available. For the exact local question use (4). To search over rows, vary their coefficients in the corresponding degree and torus weight spaces. In substitution frames a row of initial weight $\delta$ has its $u^j$ coefficient in weight $\delta+j$ at zero, and the reverse rule at infinity. The same global rows must be used, up to the permissible changes of generators.

For completeness, the additional cycle requirement from *STCI-two-end-residual-gluing.md* is as follows. Write $r_i$ for the prescribed resultant order at end $i$, $d_i$ for the scalar order and $\tau_i=r_i-e_i d_i$. On a variable general framed line require the principal subresultant of index $e_i$ to have order $\tau_i$ at both ends, and at one end require its leading coefficient up to ground-field scalar to equal
$$
 H_i(p_\infty)^{g-2e_i}\,\mathrm{Ch}_{Z_i}\,\mathrm{Ch}_C^{m-\ell_i}.
$$
Here $p_\infty$ is the infinity vector of the line frame. When the gcd equals $H_i$ this reduces to (3). Extra gcd factors can require coefficients beyond the scalar jet. For displayed widths $p,q$ impose $r_0+r_\infty=bp+aq$, or use the corresponding transition exponents for adapted frames. The degree argument then gives the global Chow form from the one leading coefficient.

This separates three questions. The cycle needs a generalized divisor with the required denominator. Its thickness relative to the cofactors is bounded by contact. Extension of the particular section and compatibility of the two homogeneous rows remain essential. The tests do not give a classification by multiplicities alone or settle unrestricted existence.

