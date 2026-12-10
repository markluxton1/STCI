# The seven multiplicity-six types

A characteristic-zero $(4,6)$ pair supported on $C_0$ would give a quasiprimitive multiple curve of multiplicity six. P-042 obtains seven necessary numerical types from its filtration, all with horizontal degree zero or one. These are the outcomes of the archived filtration test. The later repository theorem [Quartic carriers for the monomial quartic in characteristic zero](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md) excludes the degree pair for $C_0$ and its projective equivalents.

## The six layers

Let $X=V(F_4,G_6)$ have sole reduced support $C_0$ over an algebraically closed field of characteristic zero. It is a complete intersection of degree $24$ and hence has generic transverse length six. The quartic has normal order one and can serve as one parameter in the completed transverse regular local ring. Modulo that parameter the sextic is a unit times the sixth power of the remaining parameter. This is the generically primitive model, which gives quasiprimitivity.

The Bănică–Forster filtration uses the Cohen–Macaulay parts of the successive neighborhoods on $C_0$. Its pieces are line bundles $E_i=L^i(D_i)$, $0\le i\le5$, with $D_0=D_1=0$. Multiplication gives the effective-divisor inequalities $D_i+D_j\le D_{i+j}$. For a quasiprimitive lci on a smooth reduced curve, Boratyński's duality gives perfect pairings $E_i\otimes E_{5-i}\to E_5$. At $i=1,2$ these give $D_4=D_5=D_2+D_3$. Since $2D_2\le D_4$, the result is
$$
\mathcal O_{C_0},\quad L,\quad L^2(D_2),\quad L^3(D_3),\quad
L^4(D_2+D_3),\quad L^5(D_2+D_3),\qquad 0\le D_2\le D_3.
$$
The inequalities are coefficientwise on effective divisors.

## Euler characteristic and the primitive triple

Set $l=\deg L$ and $d_i=\deg D_i$. Additivity on $C_0\simeq\mathbb P^1$ gives
$$
\chi(\mathcal O_X)=6+15l+3(d_2+d_3).
$$
Adjunction for a $(4,6)$ complete intersection gives $p_a(X)=1+24(4+6-4)/2=73$, hence $\chi(\mathcal O_X)=-72$. Therefore
$$
5l+d_2+d_3=-26.
$$
The first conormal piece is a quotient $\mathcal O_{\mathbb P^1}(-7)^2\twoheadrightarrow L$, so $l\ge-7$. Effectivity gives $l\le-6$. With $d_2\le d_3$ this gives eight numerical solutions. The solution $(l,d_2,d_3)=(-7,0,9)$ would give a canonical multiplicity-three member with layers $\mathcal O_{C_0},L,L^2$, hence a primitive triple with $L=\mathcal O(-7)$. P-010 excludes this by the quadratic normal transition in [Primitive Triples and Quadratic Normal Transitions](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md).

| $l$ | $(d_2,d_3)$ allowed by the filtration test and P-010 | Horizontal degree $e$ |
| --- | --- | --- |
| $-7$ | $(1,8),(2,7),(3,6),(4,5)$ | $0$ |
| $-6$ | $(0,4),(1,3),(2,2)$ | $1$ |

The two sections defining the conormal quotient have degree $e=l+7$ and no common zero. Hence $e$ is the degree of the primitive horizontal factor on the exceptional surface.

## The associated pole-length bounds

Applied to [Mixed quartic and thick sextic carriers](Mixed%20quartic%20and%20thick%20sextic%20carriers.md), the horizontal bound leaves the regular-ratio values $e=0,1$. The exact regular first-normal models for $e=2,3$ fail this lci requirement. In the nonregular branch the pole data are restricted as follows.

| $e$ | Pole degree $p$ | Common vertical degree $c$ | Residual zero degree |
| --- | --- | --- | --- |
| $0$ | $1\le p\le8$ | $9-p$ | $p+8$ |
| $1$ | $1\le p\le7$ | $8-p$ | $p+8$ |

The seven filtration types and fifteen nonregular pole strata capture necessary conditions at different levels. The archived classification leaves their compatibility unresolved. See [Quasiprimitive Multiplicity Five on the Rational Quartic](Quasiprimitive%20Multiplicity%20Five%20on%20the%20Rational%20Quartic.md) for the analogous filtration in degree $(4,5)$.

## Sources

- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-042 lines 3730–3806, with P-010 and P-031 as inputs.
- `Extraction continuation/Math Automation - Research report on thick sextics and multiplicity six.md`, “Necessary data for the mixed $(4,6)$ pair”. `_sources/Extraction continuation/Math Automation/RESEARCH_REPORT.md`, §§3.4 and 3.7.
- `_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, “Bănică–Forster” and “Boratyński and Manolache.” [Bănică–Forster](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) · [Boratyński](https://doi.org/10.1090/S0002-9939-1992-1120504-1) · [Manolache](https://arxiv.org/abs/0706.2204)
- `research/results/quartic_carrier_exclusion.md`, R-0001 at the pinned repository revision. [Complete quartic-carrier exclusion](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_carrier_exclusion.md)
