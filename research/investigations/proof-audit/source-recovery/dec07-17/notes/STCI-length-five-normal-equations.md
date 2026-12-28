# Normal equations along a length-five multiple curve

**Local result.** Let $B=k[[t]]$, $R=B[[x,y]]$, $I=(x,y)$ and $J=(f,g)\subset I$ be a regular-sequence ideal with $\sqrt J=I$. Suppose $M=R/J$ is finite free of rank five over $B$ and the generic transverse algebra is $k((t))[z]/(z^5)$. Then the relative equation-comparison defect $\Delta$ vanishes in every normal degree, for every choice of closed fiber. The field $k$ can have any characteristic.

The motivating closed fiber is $(x^2+y^3,xy)$. Its normal cone has a minimal equation $Y^4$. In the actual slice, $y^4=y(x^2+y^3)-x(xy)$ has both coefficients in the ideal of the marked point. This gives a nonzero comparison defect on the slice. The theorem says that every family in the stated scope has zero relative defect, even when it has this slice. The transverse specialization can create the defect.

## Established inputs

Write $K=IM$, $S=\operatorname{gr}_I R=B[X,Y]$, $S_+=(X,Y)$, $H=\operatorname{in}_I J$ and $A=S/H=\operatorname{gr}_K M$. All initial ideals here include the symbols of **all** elements of the ideal. The minimal normal equations form $Q=H/S_+H$. The actual equation module $D=J/IJ$ is free of rank two. Filter it by the highest normal order that a representative can attain. The comparison is
$$
0\longrightarrow\Delta\longrightarrow Q\longrightarrow
\operatorname{gr}_F D\longrightarrow0,\qquad
\Delta=\operatorname{in}_I(IJ)/S_+H.
$$
A class in $\Delta$ is a minimal equation on the normal cone represented by a combination of $f$ and $g$ whose coefficients vanish on the marked curve. In the repo, R-0064 computes one rank-five family with $\Delta=0$ and the nonzero slice defect above. The framework asks about all other families with the same generic and special algebras. [R-0030, comparison](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/research/results/local_filtration_comparison_defect.md) · [R-0064, actual family](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/research/results/supported_length_five_defect_specialization.md) · [Length-five question](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/research/frameworks/formal-normal-geometry/open_normal_geometry.md#supported-length-five-degeneration)

Bănică and Forster obtain the Cohen–Macaulay filtration of a multiple curve by removing embedded points from its intersections with the infinitesimal neighborhoods of its smooth support. Manolache records the shape of its five graded layers for a quasiprimitive lci structure, including the effective divisor where multiplication between the layers degenerates. The comparison above uses the ordinary powers before this removal and tracks the equation module. The effective divisor in the classical description and $\Delta$ measure different phenomena. [Bănică–Forster, §3.1](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf) · [Manolache, p. 7](https://arxiv.org/pdf/math/0312514#page=7)

In the family of R-0064 the actual equations are $x^2-txy+y^3$ and $xy+ty^2-t^2x$. Its relative $Q$ has torsion $B/(t^2)$ in degree two and $B/(t)$ in degrees three and four. All of this torsion survives in $\operatorname{gr}_F D$. The kernel $\Delta$ detects only the classes lost in passing between these modules.

## Why lengths through five have zero relative defect

**Low normal degrees.** More generally, suppose the generic transverse length is $\ell\ge 3$ and the generic defect is zero. The full generic initial ideal is then a homogeneous binary complete intersection. Indeed its number of generators is two by R-0030, and it has finite colength. If its generator degrees are $d,e$, then $de=\ell$ and its socle is concentrated in degree $d+e-2\ge2$.

The socle used below consists of the elements killed by both $X$ and $Y$. For the normal Koszul spectral sequence, an incoming differential that can kill a class of $Q_n$ on page $r$ has source in homological degree two and normal weight $n-r$. The first page at that source is the degree $n-r-2$ socle of $A$, in a chosen normal frame. All the losses in $Q$ occur this way. To rule out losses through degree four it suffices to rule out socle in degrees zero and one. [R-0065, normal Koszul comparison](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/research/results/normal_koszul_comparison_defect.md)

Both socle pieces vanish generically, so any surviving class would be $B$-torsion. The degree-zero piece sits in $B$. For degree one, if $H_1=0$, then $A_1$ is free. Otherwise the generic conormal rank is one. Smith normal form over the DVR and changes of generators give $H_1=aBX$, with $a\ne0$, and actual generators $f,g$ of $J$ with linear symbols $aX,0$. If $a$ is a unit, $A_1$ is again free. For a nonunit $a$ let $g_2$ denote the degree-two part of $g$, allowing zero. An expression $Uf+Vg$ can begin in degree two only if $U\in I$. Hence
$$
H_2=aX S_1+B g_2.
$$
A nonzero torsion socle class in $A_1$ would have the form $cX$ with $c\ne0$ modulo $a$. Its two products $cX^2,cXY$ would both lie in the cyclic span of $g_2$ over $B/(a)$. They span two independent copies of the nonzero ideal $(\bar c)$ in distinct monomial coordinates. Every submodule of a cyclic module over this principal ideal ring is cyclic. This contradiction proves
$$
\Delta_n=0\qquad (n\le4).
$$

**The last normal degree.** Suppose now that the sole-supported generic algebra is curvilinear of any length $\ell\ge2$. Its maximal ideal has $\ell$th power zero. Flatness of $M$ over $B$ implies $K^\ell=0$ in the whole family. The top ordinary layer $A_{\ell-1}=K^{\ell-1}$ is therefore a submodule of $M$ and is torsion-free. This is where sole support and flatness of the actual family enter. Intermediate layers may have torsion.

Geometrically, this is the same top power that sits in the socle line of a projective sole-supported complete intersection in the vault's Euler characteristic argument. Here its torsion-freeness determines the kernel one degree before the final equation. [Socle layers and Euler characteristic](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/obsidian/Socle%20Layers%20and%20Euler%20Characteristic.md)

Choose $X$ as a primitive generator of the saturated generic linear relation in $S_1$, and complete it to a basis $X,Y$. At the generic point the graded ideal is $(X,Y^\ell)$. The actual $H_{\ell-1}$ is saturated in $S_{\ell-1}$ because its quotient is torsion-free. Since $X S_{\ell-2}$ is already saturated and has the same generic fiber,
$$
H_{\ell-1}=XS_{\ell-2},\qquad
Q_\ell=S_\ell/S_1H_{\ell-1}=S_\ell/XS_{\ell-1}\simeq B.
$$
Thus the last possible generator $Y^\ell$ spans a free line. Its generically zero submodule $\Delta_\ell$ vanishes. Every generator of higher degree is redundant because $H_\ell=S_\ell$.

For $\ell=5$ the low-degree and top-degree arguments cover every degree. More generally, any finite flat sole-supported pair in this DVR model with $\Delta_\eta=0$ and $\ell\le5$ has $\Delta=0$. For $\ell\le4$ one uses $K^\ell=0$ and the low-degree bound, with the universal vanishing in degrees one and two for $\ell\le2$. For $\ell=5$ the two generic generator degrees multiply to five, so they are $1,5$ and the top-degree argument applies. This conclusion uses flatness of $M$ and allows jumps in its ordinary normal layers.

## How cancellation pages measure the deformation

Let $u$ be the parameter for deformation to the normal cone, distinct from the curve parameter $t$. The following comparison works along a smooth codimension-two marked curve, locally with ideal $I=(x,y)$. Use the finite nilpotent or complete Noetherian hypotheses of R-0065 when taking its abutment. Write
$$
\mathcal P=R[u,I/u],\quad
\widetilde J=J R[u,u^{-1}]\cap\mathcal P,\quad
\mathcal A=\mathcal P/\widetilde J,\quad L=(x/u,y/u).
$$
The deformed equation module restricted to the marked zero section is $\mathcal N=\widetilde J/L\widetilde J$. The repo identifies its $u$-power torsion $\mathcal E$ and proves $\mathcal E/u\mathcal E=\Delta$. Multiplication by $u$ lowers normal weight by one. [Extended Rees comparison, §§2–3 and 7](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/research/arguments/normal-geometry/rees_equation_persistence.md#delta-as-the-specialization-of-equation-module-torsion)

Let $C_{r,n}$ be the kernel of $Q_n\to E_{r+1}^{1,n}$, the equations lost by the end of page $r$. The intrinsic comparison is
$$
C_{r,n}
=\operatorname{im}\!\left[(0:_{\mathcal E}u^r)_n\longrightarrow\Delta_n\right],
\qquad
\Delta_n/C_{r,n}\ \simeq\ (u^r\mathcal E/u^{r+1}\mathcal E)_{n-r}.
$$
In particular the first page on which a defect class dies is the least $r$ for which it has a local lift killed by $u^r$. The formula identifies successive quotients as sheaves on the curve, including their punctual torsion.

To prove it, give each generator of $W=K_{\mathcal A}(x/u,y/u)$ normal weight one. Its weight-$n$ part is the shifted filtration $F^n K_M(x,y)$ used in R-0065. Multiplication by $u$ is the inclusion of one filtration step into the preceding step. The short exact sequence given by $u$ and reduction modulo $u$ therefore produces precisely the normal Koszul exact couple.

The ambient Koszul complex on $x/u,y/u$ resolves $B[u]=\mathcal P/L$. Modulo $u$ this is the regular sequence $X,Y$ in $S$, and away from $u=0$ it is the original regular pair $x,y$ up to units. Its finite positive homology thus vanishes by the long exact sequence and Nakayama at primes containing $u$. It follows that $H_1(W)=\operatorname{Tor}_1^{\mathcal P}(\mathcal A,B[u])=\mathcal N$, since $\widetilde J\subset L$, and $H_0(W)=B[u]$. The latter is $u$-torsion-free, so reduction in degree one is the surjection $\mathcal N\to\mathcal N/u\mathcal N=Q$.

In any exact couple in an abelian category, the boundaries accumulated through page $r$ are the reductions of the kernel of the $r$th power of the structure map. Apply this with structure map $u$. Since $\mathcal E\cap u\mathcal N=u\mathcal E$, the first formula follows. Multiplying by $u^r$ gives the second. The derived tensor product and the reduction map are intrinsic, so the local identifications agree on overlapping normal frames. [Stacks Project, Lemma 12.21.4](https://stacks.math.columbia.edu/tag/011T)

## A check with residual support

In R-0068 put $a=t^s$, $s\ge1$, $m\ge2$, in characteristic zero. The full initial ideal is $(aX,aY,Y^m(X-Y))$ and the sole defect generator $q$ has weight $m+1$ and coefficient module $B/(a)$. On the marked axis the generic transverse length is one. The actual family also has residual support. [R-0068, equations and fibers](https://github.com/markluxton1/STCI/blob/cbe9e1806773fae984a0b86dd9fde13c950940fa/research/results/punctual_comparison_defect_family.md)

| Computation | Source weight | Target weight | Cancellation |
| --- | ---: | ---: | --- |
| Relative family | $2$ | $m+1$ | $d_{m-1}$ |
| Actual closed slice for $m\ge3$ | $3$ | $m+1$ | $d_{m-2}$ |
| Actual closed slice for $m=2$ | — | — | Its initial quadrics are a regular sequence. |

In the relative cone the degree-zero socle is $aB$. The positive degrees agree with those of $(B/a)[X,Y]/(Y^m(X-Y))$, which is free over $(B/a)[X]$ by monicity in $Y$ up to sign. Thus $X$ kills no positive-degree class, leaving only the weight-two Koszul source. On the actual closed slice for $m\ge3$, the initial ideal is $(X^2,XY,Y^{m+1})$. Its socle generators $X,Y^m$ give weights $3,m+2$, of which only $3$ can reach $m+1$.

Consequently $\mathcal E$ for the relative family is $B[u]/(t^s,u^{m-1})$ with generator of weight $m+1$. Indeed a homogeneous lift of $q$ generates by nilpotence of $u$, and the page formula gives one copy of $B/(t^s)$ in each of its $m-1$ successive weights. The thickness $s$ at the point of the curve and the cancellation page $m-1$ vary independently. For $m\ge3$, the relative and sliced defects both have a generator after reduction to $k$, even though the slice loses it one page earlier.

## Remaining question

A genuinely punctual relative defect with sole support and $\Delta_\eta=0$ would require generic transverse length at least six in the finite flat DVR model. At length six a generic graded CI of degrees $(2,3)$ has last nonzero normal degree three, so flatness gives $K^4=0$ and the low-degree proof covers it. In the curvilinear case the top-degree proof also covers degree six. The only remaining possibility at length six is a first-page differential from normal weight four to weight five, supplied by a degree-two class of $A$ killed by $X,Y$. Existence of an actual pair giving a nonzero such differential is open here. The characteristic-zero projective STCI question for the fixed rational quartic remains open.
