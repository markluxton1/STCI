# The monomial quartic and its normal bundle

The fixed curve is $C_0=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_k$. The graph and conormal computation below work over any field, with all line bundle degrees measured on $\mathbf P^1_k$. The standard quadric model is classical. The characteristic-dependent calculation is archive-proved as P-009 and appears as R-0020 in the current project.

## Coordinates and ideal

The Segre map $([r:w],[s:t])\mapsto[rs:rt:ws:wt]$ puts $C_0$ on $Q=(q=0)$ as the graph $[r:w]=[s^3:t^3]$. On $x_0\ne0$ the affine coordinates are $(x_1,x_2,x_3)/x_0=(u,u^3,u^4)$ with $u=t/s$. On $x_3\ne0$ the reversed coordinates are $(x_2,x_1,x_0)/x_3=(v,v^3,v^4)$ with $v=s/t$. Together these charts display its smoothness directly.

$$
\begin{aligned}
q&=x_0x_3-x_1x_2,& A&=x_1^3-x_0^2x_2,\\
B&=x_1^2x_3-x_0x_2^2,& D&=x_2^3-x_1x_3^2.
\end{aligned}
$$

The restrictions of $A,B,D$ to $Q$ are $r^2,rw,-w^2$ times $rt^3-ws^3$, so $I_{C_0}=(q,A,B,D)$ by [Geometry and low-degree carriers of a rational quartic](Geometry%20and%20low-degree%20carriers%20of%20a%20rational%20quartic.md#three-equations-and-the-quadric-obstruction). Other archive notes use different signs or letters for the same cubics.

## The two-chart conormal calculation

On $x_0\ne0$, put $(y,z,w)=(x_1,x_2,x_3)/x_0$ and $a=z-y^3,\ b=w-y^4$. On $x_3\ne0$, put $(X,Y,Z)=(x_0,x_1,x_2)/x_3$ and $\alpha=Y-Z^3,\ \beta=X-Z^4$. With $u=y|_{C_0}$, substitute $(X,Y,Z)=(1,y,z)/w$ into $\alpha,\beta$ and reduce modulo $(a,b)^2$. This gives

$$
\binom{\alpha}{\beta}=
\begin{pmatrix}
-3u^{-6} & 2u^{-7}\\
-4u^{-7} & 3u^{-8}
\end{pmatrix}
\binom{a}{b},
\qquad \det=-u^{-14}.
$$

The quadric conormal $q_s=b-ua$ transforms as $q_t=u^{-8}q_s$. With quotient frames $r_s=a$ and $r_t=-\alpha$, the remaining transition is $r_t=u^{-6}r_s-2u^{-7}q_s$. Accordingly the class of

$$
0\longrightarrow\mathcal O(-8)
\longrightarrow N^*_{C_0/\mathbf P^3}
\longrightarrow\mathcal O(-6)\longrightarrow0
$$

is represented by $-2u^{-1}$ in $H^1(\mathbf P^1,\mathcal O(-2))$. When $2=0$ the sequence splits, with the quadric conormal as the $\mathcal O(-8)$ summand. Otherwise the class is nonzero. The unique nonsplit middle bundle up to isomorphism is $\mathcal O(-7)^{\oplus2}$, as in the Euler sequence on $\mathbf P^1$ twisted by $\mathcal O(-6)$. Dualizing gives

$$
N_{C_0/\mathbf P^3}\simeq
\begin{cases}
\mathcal O(7)^{\oplus2} & \operatorname{char}k\ne2,\\
\mathcal O(6)\oplus\mathcal O(8) & \operatorname{char}k=2.
\end{cases}
$$

For the **whole** characteristic-zero family, Eisenbud–Van de Ven, Proposition 6, gives $\mathcal O(2d-1)^{\oplus2}$ for a smooth rational degree-$d>3$ curve on a smooth quadric. Its application at $d=4$ uses P-002. The two-chart calculation gives the sharper characteristic statement specifically for the fixed embedding.

## The primitive triple in characteristic three

For the $(3,4)$ pair of [Explicit positive-characteristic pairs for the monomial quartic](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md), the local ideals are $(a,b^3)$ on the first chart and $(\beta,\alpha^3)$ on the second. These equations exhibit a primitive triple everywhere. The nilradical quotient line has degree $-7$ by the transition of $\alpha$ modulo $a$ in characteristic three. The associated graded sheaf is

$$
\mathcal O_{C_0}\oplus\mathcal O_{C_0}(-7)\oplus\mathcal O_{C_0}(-14).
$$

It gives $\chi=-18$ and arithmetic genus $19$, as required for a $(3,4)$ complete intersection. In characteristic zero, the normal bundle remains balanced, so the characteristic-three existence result uses more than its splitting type.

## Sources

- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-008 at lines 480–564 for the ideal and P-009 at lines 565–632 for the conormal class and primitive triple. The archive records an exact symbolic check of the transitions.
- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, lines 230–245. Eisenbud and Van de Ven, *On the normal bundles of smooth rational space curves*, *Math. Ann.* 256 (1981), 453–463, Proposition 6. [Author PDF](https://eisenbud.github.io/papers/pdfs/1981-001.pdf)
- STCI repository at commit e35c79833eae0bc40fcfb452c5f44910fec4ccc8. The fixed conormal statement and proof are recorded in [R-0020](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_conormal_characteristic_jump.md) and [the two-chart argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/quartic_specialization_and_symbols.md).
