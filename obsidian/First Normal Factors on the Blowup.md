# First Normal Factors on the Blowup

**P-006.** Let $C\subset\mathbb P^3_k$ be a smooth integral curve of degree $d$ and genus $g$ over an algebraically closed field, and suppose $V(F,G)_{\mathrm{red}}=C$ for forms of degrees $a,b$. If

$$
4+\frac{2g-2}{d}<2\sqrt d,
$$

their first normal forms have a nonconstant common factor over $k(C)$. The strict transforms therefore share a curve dominating $C$ on the first exceptional surface. There is no characteristic restriction on the argument.

## Strict transforms and the transverse length

Put $J=\mathcal I_C$. The graded pieces $J^j/J^{j+1}\simeq\operatorname{Sym}^j N_C^*$ are locally free, so a lower normal class that vanishes at the generic point vanishes everywhere. For the generic $J$-orders $r,s$ this gives global initial forms

$$
 f_r\in H^0(C,\operatorname{Sym}^r N_C^*\otimes\mathcal O_C(a)),\qquad
 g_s\in H^0(C,\operatorname{Sym}^s N_C^*\otimes\mathcal O_C(b)).
$$

Here $\mathcal O_C(a)$ and $\mathcal O_C(b)$ are hyperplane twists. On a blowup chart with normal coordinates $u,v=u\eta$, the strict transforms are given by dividing the pullbacks of $F,G$ by $u^r,u^s$. Their restrictions to $u=0$ are $f_r(1,\eta),g_s(1,\eta)$. With $\mathbb P(N_C)$ parametrizing normal lines, these are the binary equations on $E=\mathbb P(N_C)$. A common root over the generic point gives a horizontal component, possibly a multisection. A fiber over a closed point can also lie in the common locus when both normal forms specialize to zero there. Such a vertical fiber records simultaneous increases in normal order and contributes no common factor over $k(C)$.

Complete at $p\in C$ and write $J=(u,v)$ in $k[\![t,u,v]\!]$, with $t$ a parameter on $C$. The ideal $(F,G)$ has radical $(u,v)$ and height two. Its quotient is finite over $k[\![t]\!]$ because some power of $(u,v)$ is contained in $(F,G)$. The equations form a regular sequence, so the quotient is one-dimensional Cohen–Macaulay, with $(u,v)$ as its only associated prime. Thus $t$ is a nonzerodivisor. The quotient is finite free over the DVR $k[\![t]\!]$ and every transverse fiber has the generic length. This argument uses the actual ideal of the intersection and allows singular carriers.

## Resultant and the numerical bound

Assume the two binary forms are relatively prime over $k(C)$. The generic plane intersection length is then $rs$. At each closed point, the plane intersection multiplicity is at least the product of the special orders, which are at least $r,s$. Equality in the plane multiplicity bound requires relatively prime first forms. Since the transverse length stays $rs$, the orders stay $r,s$ and the binary resultant vanishes nowhere. Its line bundle and the Bézout identity give

$$
\begin{gathered}
 \operatorname{Res}(f_r,g_s)\in H^0\!\left(C,(\det N_C^*)^{rs}\otimes\mathcal O_C(a)^s\otimes\mathcal O_C(b)^r\right),\\
 ab=drs,\qquad d(as+br)=(4d+2g-2)rs.
\end{gathered}
$$

The resultant has determinant weight $rs$ and coefficient weights $s,r$. The normal degree $4d+2g-2$ follows from adjunction. Setting $x=a/r$ and $y=b/s$ yields $xy=d$ and $x+y=4+(2g-2)/d$. The arithmetic–geometric mean inequality contradicts the strict inequality in P-006. This applies to every smooth rational curve of degree at least three. For a rational quartic the two sides are $7/2$ and $4$. An elliptic quartic reaches equality and its transverse $(2,2)$ complete intersection realizes $x=y=2$.

When $r=s=1$, the common factor forces proportional first symbols. When the leading normal orders are larger, it only forces a common factor of positive degree. The first blowup gives a necessary condition, and the [positive-characteristic pairs](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md) satisfy it. Further contact depends on the actual normal transitions described in [Primitive Triples and Quadratic Normal Transitions](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md). For order-one carriers, [Quartic and Quintic Jets and Pole Divisors](Quartic%20and%20Quintic%20Jets%20and%20Pole%20Divisors.md) tracks the vertical fibers separately.

## Sources

- Flatness, resultant and horizontal persistence, `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md` (P-006, lines 291–384).
- Plane intersection multiplicity and its equality criterion, Fulton, *Algebraic Curves*, §3.3, property (5). [Text](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/fulton-curves.pdf#page=45)
- Associated graded and exceptional divisor conventions. [Stacks Project, normal cone](https://stacks.math.columbia.edu/tag/062Z) · [Exceptional divisor](https://stacks.math.columbia.edu/tag/0FUT)
- The related iteration in Jaffe starts with a curve blowup and uses additional hypotheses for its degree list. `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md` (Jaffe). [Jaffe, §§9–10 and 13](https://arxiv.org/abs/alg-geom/9410008)
