# The thick sextic space and its first normal image

Degree six is the first degree of a surface singular along a smooth rational quartic that need not contain its unique quadric. The sextic space has dimension $23$ and its order-two normal image has dimension $22$. In characteristic zero, two such sextics always have extra support if they both avoid the quadric factor.

## Symbolic square in degree six

Let $C\subset\mathbb P^3$ be a smooth nondegenerate rational quartic, $Q=(q=0)$ its unique smooth quadric, and $h$ a section cutting out $C$ on $Q$. Choose the rulings so that $C\sim(1,3)$. Write $\mathcal I_C^{(j)}$ for the symbolic power sheaf and $I_C(a)=H^0(\mathcal I_C(a))$ for the forms of degree $a$. A form singular along $C$ belongs to the saturated symbolic square. On $Q$ a degree-$a$ form of normal order at least $\mu$ has residual class $(a-\mu,a-3\mu)$ after division by $h^\mu$. If its restriction is nonzero, effectivity gives $a\ge 3\mu$. See [Geometry and low-degree carriers of a rational quartic](Geometry%20and%20low-degree%20carriers%20of%20a%20rational%20quartic.md).

Reduction on $Q$ gives the exact sequence
$$
0\longrightarrow\mathcal I_C(4)
\xrightarrow{\cdot q}\mathcal I_C^{(2)}(6)
\longrightarrow\mathcal O_Q(4,0)\longrightarrow 0.
$$
The last map divides the restriction by $h^2$. The quadric restriction sequence for quartics gives $h^0(\mathcal I_C(4))=10+8=18$ and $H^1(\mathcal I_C(4))=0$, using $\mathcal O_Q(3,1)$. Thus
$$
h^0(\mathcal I_C^{(2)}(6))=23,\qquad
H^0(\mathcal I_C^{(2)}(6))/qI_C(4)\simeq H^0(\mathcal O_Q(4,0)).
$$
The residual $R$ in $F|_Q=h^2R$ is a binary quartic whose roots select ruling lines with their multiplicities. Order three in degree six forces divisibility by $q$, since the putative residual has class $(3,-3)$. Division by $q$ puts the quartic quotient in the symbolic square, so a second division by $q$ leaves an element of $I_C(2)=kq$. Therefore $H^0(\mathcal I_C^{(3)}(6))=kq^3$.

For $C_0=[s^4:s^3t:st^3:t^4]$, use the equations $q,A,B,D$ from [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md). The five residual classes have representatives $A^2,AB,B^2,BD,D^2$, with $AD-B^2=-x_1x_2q^2$. The archived exact calculation verifies equality of the saturated symbolic square and the ordinary homogeneous square for $C_0$. In characteristic zero it also certifies that the following sextic is integral with reduced singular locus exactly $C_0$.
$$
F_*=A^2+B^2+D^2+q^2(x_0^2+x_1^2+x_2^2+x_3^2).
$$

## The actual normal image

In characteristic zero the balanced splitting is $N_C\simeq\mathcal O(7)^2$ on $\mathbb P^1$. The order-two map
$$
H^0(\mathcal I_C^{(2)}(6))\longrightarrow
H^0(C,\operatorname{Sym}^2N_C^*\otimes\mathcal O_C(6))
\simeq H^0(\mathcal O_{\mathbb P^1}(10))^3
$$
has kernel $kq^3$. Its image $W$ is the span of products of the seven-dimensional first normal image of cubics through $C$.

For $C_0$ on $x_0=1$, put $z=x_1$, $a=x_2-z^3$, $b=x_3-z^4$, $\xi=b-\tfrac32za$ and $\eta=a$. The first normal form of the quadric is $q_1=\xi+\tfrac12z\eta$. For a quadratic $\alpha\xi^2+\beta\xi\eta+\gamma\eta^2$ in this balanced frame, subscripts denote powers of $z$. The eleven independent equations for $W$ are
$$
\begin{aligned}
-\alpha_9+2\beta_{10}&=0, &-\beta_0+2\gamma_1&=0,\\
\alpha_0-2\beta_1+4\gamma_2&=0, &-3\alpha_1+2\beta_2+4\gamma_3&=0,\\
\alpha_2-2\beta_3+4\gamma_4&=0, &\alpha_3-2\beta_4+4\gamma_5&=0,\\
-\alpha_4+4\gamma_6&=0, &\alpha_5-2\beta_6+4\gamma_7&=0,\\
\alpha_6-2\beta_7+4\gamma_8&=0, &-\alpha_7-2\beta_8+12\gamma_9&=0,\\
\alpha_8-2\beta_9+4\gamma_{10}&=0.
\end{aligned}
$$
The archive gives exact pairs $(p,r),(u,v)$ for $(p\xi+r\eta)(u\xi+v\eta)$, homogenized to degrees $d$ and $10-d$. Each pair is free of a common base factor.

| $d$ | $(p,r)$ | $(u,v)$ |
| --- | --- | --- |
| $0$ | $(1,0)$ | $(-z^{10}-2,-z)$ |
| $1$ | $(1,z)$ | $(2+6z+2z^8,z+z^2+z^9)$ |
| $2$ | $(1,z^2)$ | $(2+4z+24z^7,z+2z^2+z^5+2z^6+4z^7+12z^8)$ |
| $3$ | $(1,z^3)$ | $(8-2z+8z^3+24z^5+8z^6,4z-3z^2+4z^6+4z^7)$ |
| $4$ | $(1,z^4)$ | $(4+2z+12z^4+4z^5,2z+3z^2+2z^5+2z^6)$ |
| $5$ | $(z^5,1)$ | $(-z^5,1)$ |

Hence every split bidegree $(d,1)+(10-d,1)$ occurs in the actual image. Integral ambient sextics can also have split normal divisors. Two exact examples are $(A+x_3q)(A-x_3q)+q^3$ and $(A+x_3q)(2A+D)+q^3$. The second has smooth first strict transform at all intersections of the two normal sections. The mate equations impose the further restrictions in [Split sextic residual roots and torsion](Split%20sextic%20residual%20roots%20and%20torsion.md).

## Two thick sextics

Suppose characteristic zero and that two sextics $F,G$ of normal order two, neither divisible by $q$, cut out just $C$. Their complete intersection has degree $36$, so the generic transverse length along $C$ is nine. Coprime quadratic initial forms in the transverse regular local ring would give length four. Thus their order-two divisors on the exceptional surface $E\simeq\mathbb P^1\times\mathbb P^1$ share a horizontal component $T$ of class $(a,e)$ with $a\ge 0$ and $e=1$ or $2$.

The quadric direction is the section $S_q$ of class $(1,1)$, since the inclusion $\mathcal O(6)=N_{C/Q}\hookrightarrow N_C=\mathcal O(7)^2$ is given by two independent linear forms after twisting. The quadratic normal restrictions on $S_q$ record the residual quartics of $F,G$. If $T=S_q$, both restrictions vanish identically, forcing both equations to be divisible by $q$. Otherwise $T\cdot S_q=a+e>0$ gives a common residual root and therefore a common ruling line outside $C$. Both cases contradict the hypotheses. Vertical content leaves the horizontal argument intact. See [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md).

The characteristic-two bundle of $C_0$ gives $E\simeq\mathbb F_2$. Its negative section is disjoint from $S_q$. The archive exhibits shared quadratic factors on that section with coprime residual quartics and extra ambient support, showing where the balanced-bundle proof stops.

## Sources

- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-017 lines 1419–1495, P-018 lines 1496–1560, and P-022 lines 1877–1971.
- `Extraction continuation/Math Automation - Research report on thick sextics and multiplicity six.md`, “Thick degree six and the split frontier”. `_sources/Extraction continuation/Math Automation/RESEARCH_REPORT.md`, §3.6 and §6.
- `_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, “Eisenbud–Van de Ven.” [Eisenbud–Van de Ven, Theorem 4 and Proposition 6](https://eisenbud.github.io/papers/pdfs/1981-001.pdf)
