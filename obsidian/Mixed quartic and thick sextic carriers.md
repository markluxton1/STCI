# Mixed quartic and thick sextic carriers

The archived $(4,6)$ reduction distinguishes a regular first-normal quotient, which permits a thick sextic representative, from a quotient with poles. The pinned STCI repository excludes every degree-four carrier for $C_0$ in characteristic zero. See [Quartic carriers for the monomial quartic in characteristic zero](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md). The jet and divisor arguments below give the necessary data obtained before that exclusion.

## The regular quotient and the order-two sextic

In characteristic zero, consider a putative pair $(F_4,G_6)$ supported on a smooth rational quartic $C$. The quartic has generic normal order one. If the sextic also has order one, the first normal forms must be proportional over $k(C)$, giving $f_1=hL$ and $g_1=kL$ with $L$ a primitive horizontal section in the exceptional surface $E$. The quotient $k/h$ is a rational section of $\mathcal O_C(2)=\mathcal O_{\mathbb P^1}(8)$. A regular quotient extends to an ambient quadric, so subtracting that multiple of $F$ gives a sextic of order two and preserves the ideal. An already order-two sextic belongs to the same reduction. See [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md).

The completed local example
$$
F=tu+v^6,\qquad G=u,\qquad (F,G)=(u,v^6)
$$
has constant transverse length six over $k\llbracket t\rrbracket$ and first-normal quotient $1/t$. Thus the subtraction requires regularity. Replacing $t$ by $t^\alpha$ in $F$ gives poles of arbitrary order in local models of the same length.

For orders $(1,2)$ the first normal divisors on $E$ have classes $(9,1)$ and $(10,2)$. Write the shared horizontal section as $L\sim(e,1)$. The quartic's first normal divisor has vertical part of degree $9-e$. The quadric-direction section $S_q$ has class $(1,1)$. On $Q$, the residual classes of $F$ after removing $C$ and of $G$ after removing $2C$ are $(3,1)$ and $(4,0)$. They both contain the scheme $L\cap S_q$ of length $e+1$. In a sole-support pair their proper intersection has length four, so $e\le3$. A common residual component would be a ruling line outside $C$.

For $C_0$, the quartic's first-normal image has rank 17 and the sextic's order-two image has rank 22. Exact first-normal incidences exist for $e=0,1,2,3$, even with both forms avoiding the quadric factor and with no shared residual ruling. One example uses the equations $q,A,B,D$ of [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md).
$$
\begin{aligned}
F={}&A(x_0+x_1+x_2+x_3)+B(x_2+x_3)+Dx_2\\
 &+q(x_1x_3+x_2^2+2x_3^2)+2q^2,\qquad G=A^2+4q^3.
\end{aligned}
$$
Its normal forms are $H_9a$ and $a^2$ for a degree-nine base form $H_9$ and the balanced normal coordinate $a=x_2-z^3$ on $x_0=1$. Its generic transverse length is three, leaving residual degree twelve. For length six the cubic, quartic and quintic coefficients of the transverse sextic after formal elimination by $F$ must vanish, and the sextic coefficient must be nonzero. The stronger hypothetical lci restriction gives $e=0$ or $1$ as shown in [The seven multiplicity-six types](The%20seven%20multiplicity-six%20types.md).

## Pole divisors of two order-one forms

For $C_0$, if both first forms are nonzero, they have bidegrees $(9,1)$ and $(17,1)$. With $L\sim(e,1)$ their coefficients $h,k$ have degrees $m=9-e$ and $m+8$. Let $H=(h)_0$ and $K=(k)_0$. Their common divisor $A$ determines the remaining pole and zero divisors $P,Z$.
$$
A=H\wedge K,\qquad H=A+P,\qquad K=A+Z,\qquad P\wedge Z=0.
$$
For $c=\deg A$ and $p=\deg P$, one has $c+p=m$ and $\deg Z=p+8$. The quotient $k/h$ has divisor $Z-P$ and is regular exactly when $p=0$.

Generator changes by quadrics realize every multiple $hH^0(\mathcal O(8))$. For fixed $h$, the classes of $k$ form
$$
H^0(\mathcal O(m+8))/hH^0(\mathcal O(8))
\simeq H^0(\mathcal O_H(m+8)),
$$
a space of dimension $m$. On an affine chart with infinity outside $H$, the class is the polynomial remainder $r$ of degree less than $m$ and $c=\deg\gcd(h,r)$. This describes the principal part, with $A$ recording precisely the common vertical vanishing. The corresponding quintic quotient has an additional restriction coordinate, as in [Quartic and Quintic Jets and Pole Divisors](Quartic%20and%20Quintic%20Jets%20and%20Pole%20Divisors.md).

Jaffe's characteristic-zero theorem for surfaces with no common singular point omits $(4,6)$ when the support has degree four and genus zero. In a sole-support pair any common singular point lies on $C_0$. Since $L$ is primitive, it occurs exactly where $h,k$ both vanish, so $c\ge1$. The first-normal nonregular bounds are
$$
0\le e\le7,\qquad 1\le p\le8-e,\qquad c=9-e-p,\qquad \deg Z=p+8.
$$
These give 36 preliminary numerical strata. The multiplicity-six filtration lowers $e$ to $0$ or $1$, retaining 15. At a common singular point a length-six transverse fiber allows orders $(2,2),(2,3),(3,2)$. Local flatness still allows arbitrarily high pole orders, as the $t^\alpha$ example shows.

## Excess intersection on the quadric

For two order-one forms, let $R_4,R_6$ be their residual curves on $Q$ after removing $C_0$. The restrictions to $C_0$ are $D_0+H$ and $D_0+K$ with $D_0=L\cap S_q$. Their common part $D_0+A$ has degree $10-p$. The residual classes are $(3,1)$ and $(5,3)$, with proper intersection length fourteen. Locally the common restriction contributes at most the full intersection multiplicity. Hence the excess above $D_0+A$ sums to $4+p$. This is the exact tangency constraint of P-031. The older record leaves the match between these pole strata and the filtration types, and the higher-order equations in this representation, as separate questions.

## Sources

- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-021 lines 1743–1876, P-031 lines 2615–2776, and P-042 lines 3730–3806.
- `Extraction continuation/Math Automation - Research report on thick sextics and multiplicity six.md`, “Necessary data for the mixed $(4,6)$ pair”. `_sources/Extraction continuation/Math Automation/RESEARCH_REPORT.md`, §3.7, §4 and §6.
- `_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, “Jaffe.” [Jaffe, characteristic-zero disjoint-singular-locus bound](https://arxiv.org/abs/alg-geom/9410008)
- `research/results/quartic_carrier_exclusion.md`, R-0001 at the pinned repository revision. [Complete quartic-carrier exclusion](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_carrier_exclusion.md)
