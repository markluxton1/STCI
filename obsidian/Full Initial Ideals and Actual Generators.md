# Full Initial Ideals and Actual Generators

A pair of surfaces gives two actual equations, but their first normal symbols may have a common factor. One must then allow all cancellations between multiples of the equations before taking initials. Even `(x,x+y²)=(x,y²)` illustrates the first distinction. The second distinction is subtler. A genuinely new generator of the full initial ideal can come from a combination whose coefficients both vanish on the support curve. Its class disappears in the actual two-equation module.

## Two equation modules

Work locally in the ambient space with a marked curve ideal $I$, a pair ideal $J=(f,g)\subset I$, and $B=R/I$. Set
$$
S=\operatorname{gr}_I R,\quad
H=\operatorname{in}_I(J),\quad
T=\operatorname{in}_I(IJ),\quad A=S/H.
$$
Both initial ideals are full. The new normal equations, modulo positive-degree multiples of earlier ones, form $Q=H/S_+H$. The module of actual equations along the curve is $D=J/IJ$, with
$$
F^nD=((J\cap I^n)+IJ)/IJ,\qquad
\operatorname{gr}_F D=H/T.
$$
The surjection $Q\twoheadrightarrow\operatorname{gr}_F D$ has kernel $T/(S_+H)$. For an actual regular pair, $D$ is free of rank two over $B$. The kernel measures information lost when comparing minimal normal equations with the filtered pair. It is different from the tangent-cone ideal itself and from the cokernel measuring how residual support attaches to a marked primary component. See [Linkage and Specialization of Actual Ideals](Linkage%20and%20Specialization%20of%20Actual%20Ideals.md).

## The normal Koszul complex records the cancellations

The sequence $0\to H\to S\to A\to0$ gives $Q\simeq\operatorname{Tor}^S_1(A,B)$. When $I=(x,y)$ is a regular sequence, put $K=I/J$ in $M=R/J$ and give each normal Koszul generator weight one. The filtration $F^n\mathscr K_i=(K^{n-i})^{\binom 2i}$ on the Koszul complex of $(x,y)$ over $M$ has
$$
E_1^{i,n}=\operatorname{Tor}^S_i(A,B)_n
\quad\Longrightarrow\quad
\operatorname{gr}_F^n\operatorname{Tor}^R_i(M,B).
$$
Use this in the finite nilpotent or the complete Noetherian setting of R-0065. In degree one, an initial cycle with representatives $(a,b)$ contributes the symbol of $xa+yb$. Correcting the representatives to make $xa+yb\in J$ gives the image in the actual equation module. Incoming differentials from homological degree two increase normal degree. Their images give successive subquotients of the kernel of $Q\to\operatorname{gr}_FD$. In particular it vanishes in degrees one and two, through degree $e+1$ if $J\subset I^e$, and below degree four in the planar primary CI over a transverse field. The filtration retains how late a cancellation becomes visible.

## Two local controls

- Over a characteristic-zero field, $f=x^2+y^3$, $g=xy+x^3+y^3$ cut out a length-five transverse algebra, with basis $1,x,y,y^2,y^3$. The combination $xg-yf$ has initial symbol $-Y^4$. Thus $H=(X^2,XY,Y^4)$ and $Q_4=kY^4$, whereas $F^3D=0$. Adjoining a curve parameter gives an actual sole-support local CI with nonzero **generic** defect.
- In the characteristic-zero relative family over $k[\![t]\!]$, take $a=t^r$, $f=ax+x^2+y^m$ and $g=ay+xy+y^m+x^{m+1}$, with $r\ge1$, $m\ge2$. The symbol of $xg-yf$ is $q=XY^m-Y^{m+1}$. Here $H=(aX,aY,q)$ and $T=(aX^2,aXY,aY^2,q)$. The defect is $k[\![t]\!]/(t^r)$ in degree $m+1$. The pair has a length-one marked generic factor and an additional factor of length $m+1$ off the mark. For $m=2$ the actual closed initials are a regular quadratic pair and its defect is zero, even though the relative defect tensors to a nonzero class at $t=0$. This example separates specializing a full initial ideal from taking the initial ideal of the actual special equations.

## When the normal layers stay flat

For a smooth curve in a smooth threefold and an actual lci thickening with sole reduced support, R-0093 starts with a full generic initial algebra that is a binary CI of degrees $2\le r\le s$. If the transverse special ideal has exact order $r$ at every point, all ordinary normal layers are locally free, commute with transverse specialization, and have binary CI fibers of those degrees. One sufficient condition is a first kernel consisting of actual relations that forms a subbundle of the degree-$r$ conormal power. Its rank is one for $r<s$ and two for $r=s$. The proof bounds each planar special Hilbert function by the generic CI envelope and uses equality of total length to force equality in every layer.

The projective R-0022 proof for $r<s$ instead pairs saturated complementary layers using the socle, constructs the second relation in a quotient, and obtains a nonzero resultant in a degree-zero line bundle. Its lack of zeros forces the same ordinary flatness. See [Socle Layers and Euler Characteristic](Socle%20Layers%20and%20Euler%20Characteristic.md) for the complementary-layer pairings. [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md) records the divisor visible at first order, and [Primitive Triples and Quadratic Normal Transitions](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md) records a lift obstruction that can persist after choosing a direction.

## Sources

- Checkpoint · `Third Pass - Normal filtrations and invariant limits.md`.
- Checkpoint · `Roadmap - Formal and embedded comparison examples.md`.
- STCI R-0030 and R-0065, the comparison and its filtered Koszul proof. [R-0030](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/local_filtration_comparison_defect.md) · [R-0065](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/normal_koszul_comparison_defect.md)
- The field and relative cancellation examples. [Field example](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/initial_equation_cancellation_counterexample.md) · [Relative family](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/punctual_comparison_defect_family.md)
- The normal-flatness hypotheses and both proof routes. [R-0093](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/local_exact_order_normal_flatness.md) · [R-0022](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/saturated_first_relation_normal_flatness.md)
