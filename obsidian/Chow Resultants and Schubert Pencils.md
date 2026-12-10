# Chow Resultants and Schubert Pencils

## The universal-line certificate — P-033

Let $C\subset\mathbf P^3$ be integral of degree $\delta$ and let $F,G$ be forms of positive degrees $a,b$. On $\mathbb G=\operatorname{Gr}(2,4)$, let $\mathcal S$ be the tautological rank-two subbundle of point vectors. Restrict the Koszul complex to the universal line $\mathbf P(\mathcal S)$, twist by relative $\mathcal O(a+b-1)$, and push down to $\mathbb G$. The relative $\mathcal O(-1)$ term is acyclic. The remaining two terms give the square Sylvester map

$$
\operatorname{Sym}^{b-1}\mathcal S^\vee\oplus
\operatorname{Sym}^{a-1}\mathcal S^\vee
\xrightarrow{\ (h_1,h_2)\mapsto Fh_1+Gh_2\ }
\operatorname{Sym}^{a+b-1}\mathcal S^\vee.
$$

Its determinant is the binary resultant $R_{F,G}$, a section of $\mathcal O_{\mathbb G}(ab)$. It is nonzero precisely when $F,G$ are coprime. For a coprime pair the common zero scheme $Y$ is a pure curve. The universal incidence projection to $\mathbf P^3$ is flat, so the Koszul complex for $Y$ pulls back as a resolution. The Sylvester complex computes its derived pushforward after the twist. The determinant of this Chow complex is the Chow form of the fundamental cycle. Thus if $[Y]=\sum_i m_i[C_i]$, where $m_i$ are the generic lengths, then

$$
R_{F,G}=\lambda\prod_i\operatorname{Ch}_{C_i}^{m_i},\qquad \lambda\ne0.
$$

In particular, with $\delta\mid ab$,

$$
|Y|=C
\quad\Longleftrightarrow\quad
R_{F,G}=\lambda\operatorname{Ch}_C^{ab/\delta}
\quad\text{as sections on }\mathbb G.
$$

In coordinates, the equality is in the Plücker ring modulo its quadratic relation. The identity determines the support and generic multiplicity. It leaves the special-point nilpotent structure of $Y$ undetermined. This is the classical Chow-complex determinant specialized to a complete intersection.

## The Chow quartic of $C_0$

Write a line as the common zero of two covectors $\sum_i A_ix_i$ and $\sum_i B_ix_i$. The following formula uses their **dual** Plücker coordinates $p_{ij}=A_iB_j-A_jB_i$. For the monomial quartic $C_0=[s^4:s^3t:st^3:t^4]$, taking the binary resultant of the two covectors pulled back to $\mathbf P^1$ gives

$$
\begin{aligned}
\operatorname{Ch}_{C_0}={}&-p_{02}^3p_{23}+2p_{02}^2p_{13}^2
-4p_{02}p_{03}^2p_{13}-5p_{02}p_{03}p_{12}p_{13}\\
&-p_{02}p_{12}^2p_{13}+p_{03}^4+3p_{03}^3p_{12}
+3p_{03}^2p_{12}^2+p_{03}p_{12}^3-p_{01}p_{13}^3.
\end{aligned}
$$

The exact verifier compares this expression after substitution of the six minors with the full resultant of $A_0s^4+A_1s^3t+A_2st^3+A_3t^4$ and its $B$-analogue. A degree-$(4,5)$ pair must give the fifth power of this quartic, up to a nonzero scalar.

## A Schubert pencil exclusion — P-036

Consider all lines through $[0:0:1:0]$ in the plane $x_1=0$, parametrized by

$$
L_{[\beta:\gamma]}:\quad
[x_0:x_1:x_2:x_3]=[\gamma U:0:V:\beta U].
$$

The covectors $x_1$ and $\gamma x_3-\beta x_0$ give the nonzero dual coordinates $p_{01}=\beta$ and $p_{13}=\gamma$. The Chow restriction is $-\beta\gamma^3$, also the resultant of $s^3t$ and $\gamma t^4-\beta s^4$. Therefore a supported degree-$(4,5)$ pair requires

$$
\operatorname{Res}_{U,V}(F|_L,G|_L)=\mu\beta^5\gamma^{15},\qquad \mu\ne0.
$$

Write $I_d=(I_{C_0})_d$. The subspaces tested in P-036 are

| Space | Dimension | Restriction near $\beta=0$, with $\gamma=1$ |
| --- | ---: | --- |
| $J_4=I_4\cap(x_1,x_2x_3,x_3^2)_4$ | $13$ | $F\vert_L=\beta\widehat F$, with $V\mid\widehat F\vert_{\beta=0}$ |
| $J_5=I_5\cap(x_1,x_3^2,x_2^2x_3)_5$ | $28$ | $G\vert_L=\beta\widehat G$, with $V^2\mid\widehat G\vert_{\beta=0}$ |

The exact ranks are $18=\dim I_4$ and $35=\dim I_5$. In degree four the quotient by the displayed monomial ideal has six monomials and the image of $I_4$ is the span of the five other than $x_0^4$. In degree five the corresponding count is eight, with the sole missing monomial $x_0^5$. Each missing monomial is forced by the endpoint $[1:0:0:0]\in C_0$. Use the generators

$$
q=x_0x_3-x_1x_2,\quad
A=x_0^2x_2-x_1^3,\quad
B=x_0x_2^2-x_1^2x_3,\quad
D=x_2^3-x_1x_3^2.
$$

Representatives for the five image monomials are $x_0A,x_0B,x_0D,x_2D,x_0^2q$. For the seven image monomials in degree five use $x_0^2A,x_0^2B,x_0^2D,x_0x_2D,x_2^2D,x_0^3q,x_0^2x_2q$. This gives the dimensions $18-5=13$ and $35-7=28$.

On $L_{[0:1]}$ the reduced support $C_0$ meets the line at the single point $V=0$. If $F\in J_4$, then $F$ vanishes on the whole line there, so the support hypothesis forces $G|_{L_{[0:1]}}=cV^5$ for $c\ne0$. Scaling the quartic by $\beta$ contributes five orders to the resultant. The common $V$ factor of the specialized residual pair makes its Sylvester determinant vanish at least once more. For $G\in J_5$, the support hypothesis gives $F|_{L_{[0:1]}}=cV^4$. Scaling the quintic contributes four orders and the common $V^2$ factor gives specialized Sylvester corank at least two. A determinant over the local discrete valuation ring has order at least its special-fiber corank. Each case gives order at least six, contradicting the required order five.

The reversal $x_i\mapsto x_{3-i}$ also excludes $I_4\cap(x_2,x_0x_1,x_0^2)_4$ and $I_5\cap(x_2,x_0^2,x_0x_1^2)_5$. In particular, $x_1A+\kappa q^2$ and $x_2D+\kappa q^2$ are excluded against every quintic mate, without the regular-ratio hypothesis of P-026. The spaces $I_4\cap(x_1,x_3^2)_4$ and $I_5\cap(x_1,x_3^2)_5$ of dimensions $10$ and $25$ are already contained in $J_4$ and $J_5$. A simpler simultaneous exclusion occurs when $F\in I_4\cap(x_1,x_3)_4$ and $G\in I_5\cap(x_1,x_3)_5$, of dimensions $14$ and $30$. The common line $V(x_1,x_3)$ makes the pencil resultant identically zero.

## A pair that passes one pencil

The source’s explicit pair in $I_{C_0}$ is

$$
\begin{aligned}
F={}&x_0^3x_2-x_0^3x_3+x_0^2x_1x_2-x_0x_1^3
      -x_1^2x_3^2+x_1x_2^3,\\
G={}&x_0^4x_2-x_0^4x_3+x_0^3x_1x_2-x_0^2x_1^3
      -x_1x_2^2x_3^2-x_1x_2x_3^3+x_2^5+x_2^4x_3 .
\end{aligned}
$$

The displayed pencil produces $-2\beta^5\gamma^{15}$ in characteristic zero. Its reversal has a common binary factor $U$ and zero resultant. The quartic is absolutely irreducible in characteristic zero. It is primitive as a quadratic in $x_3$, and its discriminant has odd degree three in $x_2$ over $\overline{k}(x_0,x_1)$. Thus even an irreducible quartic passing this pencil can fail the global identity.

P-040 excluded degree $(4,5)$ by [a separate multiple-structure argument](Quasiprimitive%20Multiplicity%20Five%20on%20the%20Rational%20Quartic.md). The later [quartic-carrier theorem](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md) excludes every quartic carrier of this embedding in characteristic zero. P-036 retains its role as an exact pencil test with a counterexample to its converse. In the companion Pages’ cross-ratio discussion, restricted Chow identities likewise hold on larger classes of cycles. A further relation with actual pairs would be needed to turn those identities into a CI obstruction. See [From Actual Equations to Chow Cycles](From%20Actual%20Equations%20to%20Chow%20Cycles.md) for the later transfer comparisons.

## Sources

- § “Argument and evidence in the record” for the Sylvester map, the determinant criterion and the 10-term formula, with the verifier cited there as `research/computations/verify_chow_form.py`. Research record, P-033, lines 2948–3043.
  `Extraction continuation/Math Automation - Research record - P-033 the global Chow-resultant certificate.md`
- § “Argument and evidence in the record” for the dimensions, orders and reversal, with verifier `computations/verify_chow_pencil_45.py`. Research record, P-036, lines 3119–3277.
  `Extraction continuation/Math Automation - Research record - P-036 an unconditional Chow-pencil exclusion at (4,5).md`
- § “Chow-resultant identity and pencil diagnostics.” Research report, §§3.8–3.11, 4–8 · [Eisenbud–Schreyer, Theorems 0.1 and 1.2](https://arxiv.org/abs/math/0111040).
  `Extraction continuation/Math Automation - Research report on global and singular-support encodings.md`
- § “Chow Forms and Cross-Ratio Geometry,” especially source blocks 68–76 for the earlier restriction identities and the missing implication. Additional degree-$(4,5)$ outcome in P-040.
  `STCI-context/Pages - STCI crossover source passages.md`
  `Extraction continuation/Math Automation - Research record - P-040 no degree-(4,5) presentation of C0 in characteristic zero.md`
