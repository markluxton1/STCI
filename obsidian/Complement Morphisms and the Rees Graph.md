# Complement Morphisms and the Rees Graph

## Two generating sections — P-029

For an integral curve $C\subset\mathbf P^3_k$, put $U=\mathbf P^3_k\setminus C$. The following conditions are equivalent.

1. Two positive-degree homogeneous forms define $C$ set-theoretically.
2. There is a nonconstant $k$-morphism $U\to\mathbf P^1_k$.
3. For some $d>0$, two global sections generate $\mathcal O_U(d)$.

Given a defining pair of degrees $a,b$, raise the forms to powers of respective exponents $d/a,d/b$ for a common multiple $d$. The support stays the same, and the map $[F:G]$ of the equalized pair is defined on $U$. Constancy would make the two forms proportional, which would put a hypersurface in their common support.

In the other direction, there are no boundary divisors, so regularity and restriction of Weil divisors give

$$
\operatorname{Pic}(U)=\operatorname{Cl}(U)
\simeq\operatorname{Cl}(\mathbf P^3)\simeq\mathbf Z,\qquad
H^0(U,\mathcal O_U(d))=H^0(\mathbf P^3,\mathcal O(d)).
$$

The section isomorphism is extension across codimension two on the normal ambient space. Pullback of $\mathcal O_{\mathbf P^1}(1)$ gives some $\mathcal O_U(d)$. Its coordinate sections generate it. Negative $d$ gives no sections and $d=0$ gives only constants, so a nonconstant map requires $d>0$. Conversely a generating pair with $d>0$ defines a nonconstant map since its pullback line bundle is nontrivial.

Extend the sections to degree-$d$ forms $F,G$ on $\mathbf P^3$. Their common zero set is contained in $C$. A common factor would put its surface inside $C$, so the forms are a regular sequence of height two. The projective intersection is nonempty and pure one-dimensional, so its reduced support is the integral curve $C$. This argument proves an existence equivalence. For the stable class of the Koszul relation and its limited degree information, see [K-Theory and Gorenstein Thickenings](K-Theory%20and%20Gorenstein%20Thickenings.md).

## The graph and its base support

For the equal-degree pair write $\mathcal J=(F,G)\mathcal O_{\mathbf P^3}$ for its base ideal sheaf. The graph closure of the rational map $[F:G]$ is

$$
\operatorname{Bl}_{\mathcal J}\mathbf P^3
=\operatorname{Proj}_{\mathbf P^3}\!\left(\bigoplus_{n\ge0}\mathcal J^n\right).
$$

Where the common line bundle is trivial, write $f,g$ for the local equations. At the base scheme these form a regular sequence. Its Koszul syzygy generates the kernel of $R[u,v]\to R[(f,g)T]$, with $u\mapsto fT$ and $v\mapsto gT$. Thus the Rees algebra is $R[u,v]/(ug-vf)$, and the symmetric and Rees algebras agree by linear type. These presentations glue because both forms have degree $d$. With coordinates $[u:v]$ on $\mathbf P^1$ this exhibits the graph closure in $\mathbf P^3\times\mathbf P^1$ by the single equation $uG-vF=0$. A common hypersurface factor would give an extraneous piece of this equation over that hypersurface.

The support check applies to pairs of unequal degrees through the Rees blowup of the ideal sheaf. For a coprime pair of positive degrees, let $W$ normalize the blowup $B$ and consider prime divisors $E$ of $W$ for which $\operatorname{ord}_E(\mathcal J)>0$. Then

$$
\sqrt{(F,G)^{\mathrm{sat}}}=I_C
\quad\Longleftrightarrow\quad
\{\text{centers of these }E\text{ on }\mathbf P^3\}=\{C\},
$$

where saturation is by the irrelevant ideal. The center scheme $Y=V(\mathcal J)$ is a pure codimension-two regular embedding. Reduce the local Rees presentation modulo $\mathcal J$ to get $(R/(f,g))[u,v]$, the local associated graded algebra. This identifies the exceptional Cartier divisor $E_Y$ with the projective line bundle $\mathbf P_Y(\mathcal J/\mathcal J^2)$ over the possibly nonreduced center. Every prime divisor upstairs over $E_Y$ maps onto a surface component of $(E_Y)_{\mathrm{red}}$ because normalization is finite and preserves dimension. The fiber over any closed point of $Y$ has dimension one, so there is no divisorial Rees valuation centered only at a point. Each curve component has a surface component over it before normalization and a prime divisor over that surface after normalization. This proves the support check. The corresponding fixed-carrier criterion is in [Cartier Compression and Conductor Descent](Cartier%20Compression%20and%20Conductor%20Descent.md).

If $Y$ has sole reduced support $C$ and generic length $m=ab/\deg C$, the projective bundle has exceptional cycle $m[(E_Y)_{\mathrm{red}}]$. For the finite normalization $\rho:W\to B$, write $\rho^*E_Y=\sum_i a_iD_i$ and $f_i=[k(D_i):k((E_Y)_{\mathrm{red}})]$. Pushforward of this Cartier-divisor cycle gives

$$
\sum_i a_i f_i=m.
$$

The field degrees include inseparability. Every one of these valuations is visible on the generic transverse parameter ideal at $C$. The finite covers themselves can retain special-point information. The separate blowup of the reduced $C$ has strict transforms of the chosen surfaces, whose intersection can have vertical fibers even for a pair with sole support. See [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md).

## Sources

- § “Argument and evidence in the record” for section extension, the regular-sequence argument, and the graph. Research record, P-029, lines 2516–2576.
  `Extraction continuation/Math Automation - Research record - P-029 complement morphisms and two-generated positive line bundles.md`
- Final paragraph for the normalized blowup and exceptional-prime centers. Research record, P-032, lines 2777–2947.
  `Extraction continuation/Math Automation - Research record - P-032 normalization and conductor criterion for singular support.md`
- § “Complements, local cohomology and unstable generation.” Research report, §§3.8–3.11, 4–8.
  `Extraction continuation/Math Automation - Research report on global and singular-support encodings.md`
- §§2–3 for the precise prime-divisor and multiplicity arguments. [Full-ideal Rees data and vertical degeneration controls](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/normal-geometry/rees_and_vertical_controls.md#full-lci-ideals-exceptional-divisors-coefficient-budget-and-segre-class).
- Standard inputs on extension and Rees algebras. [Stacks Project, Weil divisors on normal schemes, Tag 0EBK](https://stacks.math.columbia.edu/tag/0EBK) · [Swanson–Huneke, Corollary 5.5.6](https://www.math.purdue.edu/~iswanso/book/SwansonHunekeCUP06.pdf#page=120).
