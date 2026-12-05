# Negative-index budgets on singular projective hypersurfaces

Reviewed Milnor budget and degree-nine bound (R-0121, R-0122, R-0124), reconstructed from the
[frontier smoothing-budget proof](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md#negative-directions-survive-arbitrary-bad-fixed-points).
This extends the established ADE rank test without assuming a crepant
resolution of the whole carrier. The local singularity estimates below
are consequences of published results, not new singularity classifications.

## Global bound

Let \(S\subset\mathbf P^3\) be a normal degree-\(b\) hypersurface over
\(\mathbf C\). Denote by \(\mu_-(P)\) the negative index of the real
intersection form on \(H_2\) of the local Milnor fiber at a singularity \(P\).
Then
\[
 \sum_{P\in\operatorname{Sing}S}\mu_-(P)\le
 B_b=b(b^2-4b+6)-3-2\binom{b-1}{3}.
\]
Use binomial zero when \(b<4\). More generally, the local sum of negative
indices is bounded by the negative index of any simultaneous smooth
projective fiber containing the disjoint local Milnor neighborhoods.

Indeed choose disjoint Milnor balls around all singularities and a
general embedded smoothing \(F+\epsilon G\), with \(G(P)\ne0\) at each
singular point. Locally \(F/G\) has an isolated hypersurface singularity
with the same zero germ, so its nearby fiber in a Milnor neighborhood
represents the local Milnor fiber. The general global fiber is smooth
by Bertini and openness. Local negative-definite subspaces map to the
global middle homology preserving intersection numbers; their supports
are disjoint, so the cross pairings vanish. The sum of these maps is
injective on their direct sum: a nonzero vector there has strictly
negative square, whereas a vector mapping to zero has square zero.
This argument does not assert injectivity on the radicals of the
local intersection forms.

For the smooth global surface, the negative index is \(h^{1,1}-1\)
by Hodge--Riemann. The tangent bundle Chern class formula gives
\(e=b(b^2-4b+6)\), the Lefschetz hyperplane theorem gives \(b_1=b_3=0\),
and adjunction gives \(p_g=\binom{b-1}{3}\).
Thus \(h^{1,1}-1=e-3-2p_g=B_b\).
The inequality can be used for algebraic configurations over
algebraically closed characteristic-zero fields by descending their
finite equation and marked-singularity data to a finitely generated
field and embedding it in \(\mathbf C\). In the applications below
the required local types and algebraic divisor data are preserved
under that passage.

## Every non-Du-Val hypersurface singularity costs at least six

For a complex isolated hypersurface surface singularity write
\(p_g\) for the local geometric genus, \(r\ge1\) for the number of
exceptional components on the minimal resolution, and
\(\sigma=\mu_+-\mu_-\). A rational Gorenstein surface singularity is
Du Val. At a non-Du-Val point \(p_g\ge1\).

If \(p_g\ge2\), apply Makoto Enokizono,
[*Durfee-type inequality for complete intersection surface singularities*,
Theorem 3.1](https://arxiv.org/abs/1805.04999):
for embedding dimension \(n\), the signature is at most
\(-8p_g/(3n-5)-r\), with equality only at rational double points.
Here \(n=3\), so \(\sigma<-2p_g-r\le-5\).
Since \(\mu_+\ge0\), integrality gives \(\mu_-\ge6\).

If \(p_g=1\), Laufer's minimally elliptic theorem identifies the
fundamental cycle \(Z\) with the anticanonical cycle on the minimal
resolution. Its grade \(d=-Z^2\) satisfies \(d\le3\), because the
embedding dimension is \(\max(d,3)\); see Wolfgang Ebeling,
[*The Milnor lattices of the elliptic hypersurface singularities*,
section 1, pp. 4--5](https://archive.mpim-bonn.mpg.de/id/eprint/1796/1/preprint_1985_13.pdf#page=5).
The Laufer and Steenbrink formulas in Patrick Popescu-Pampu,
[*Complex singularities and contact topology*, Theorems 3.42 and
4.18--4.22](https://www.numdam.org/item/10.5802/wbln.14.pdf)
give
\[
 \mu_-=10-d+r-b_1(\mathrm{link}),\qquad
 b_1(\mathrm{link})=\mu_0\le2p_g=2.
\]
The combination \(Z^2+r\) is unchanged by further point blowups,
so the formula applies on the minimal resolution even when it is
not a strict normal crossings resolution. Consequently \(\mu_-\ge6\).
The ordinary triple point has \(d=3,r=1,b_1(\mathrm{link})=2\)
and attains six.

## Application to moving normal-symbol zeros

The established
[first-symbol movement theorem](normal_carrier_divisor_geometry.md#the-global-moving-root-theorem-the-larger-normal-carrier-has-index-m)
gives a normal general degree-\(b\) replacement for a proper
sole-support pair \((a,b)\), \(a\le b\), in the generically curvilinear
sector of length \(m=ab/4>1\). At the simple moving first-symbol
zeros, the marked singularities are \(A_{m-1}\). The present
smoothing bound charges \(m-1\) for each of them regardless of
the fixed singularity types. It does not require that the smoothing
preserve the CI cycle or the marked curve.

Assume additionally that the occupied quadric \(q\) has generic normal
order one. Write \(\Theta\) for the zero divisor of its first class in
the conormal quotient \(L=\mathcal O(-\ell)\), so \(\deg\Theta=8-\ell\).
Let \(B_1\) be the first-symbol gcd and \(E\) the gcd on the curve of the
reduced residual restrictions on the quadric. The
[quadric-cut account](sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric)
gives \(E=B_1+\Theta\): restricting the first symbols to the
normal inside the quadric has precisely the additional common zeros
of the quadric class. More explicitly, in the rank-two conormal bundle the two equation symbols are sections of the same saturated kernel line of the quotient to \(L\). Their determinants with the quadric symbol therefore factor into their respective scalar coefficients times the projection of the quadric symbol to \(L\). The determinant is, up to a unit in local frames, the first symbol of the restriction to the quadric. Taking the gcd gives the asserted divisor identity, with no reducedness assumption on \(B_1\). The degree-\(b\) residual restriction has
degree \(4b-6\) on the curve. The general row multiplier system
is basepoint free after removal of this gcd. Thus the number of
simple moving zeros is
\[
 \alpha=4b-6-\deg E=4b-14+\ell-\deg B_1.
\]
This gives
\[
 (m-1)(4b-6-\deg E)\le B_b
\]
without an ADE assumption at the fixed points. Every additional
non-Du-Val point requires at least six of the remaining negative
directions. For general degrees the argument retains the order-one
and curvilinearity hypotheses.

## The sextic singleton: the degree-eight gcd is impossible

The [all-pair sextic reduction](sextic_pair_reduction.md)
establishes the curvilinearity, quadric order one, normal general
pencil carrier, and divisor profile in characteristic zero.
Here \(m=9\), \(B_6=85\) and \(\alpha=18-\deg E\).
The moving points alone force \(\deg E\ge8\).

If \(\deg E=8\), ten moving \(A_8\)'s consume 80 of 85 negative
directions. A non-Du-Val fixed point costs at least six, so the
general carrier is globally ADE. The established
[ADE surviving row](sextic_ade_reduction.md#the-rank-budget-and-the-surviving-row)
then gives \(\ell=6,D_2=0,\deg T=7\), where \(D_8=2T\)
is the top saturated multiplication divisor.
But \(\deg B_1=\deg E-(8-\ell)=6\).
In every allowed local row with \(D_2=0\), the coefficient of
\(T\) is at most the first-symbol order; at moving points
\(T=0\). Thus \(\deg T\le\deg B_1=6\), contradiction.

Hence every characteristic-zero singleton \((6,6)\) pair must
have \(\deg E\ge9\). A degree-nine gcd spends 72 negative
directions on nine moving points and leaves 13 at fixed points;
degree ten spends 64 and leaves 21. The [degree-nine exclusion (R-0130)](sextic_degree_nine_gcd.md) separates the global implication of three local inequalities from the cubic-cone and double-plane analyses needed to establish them. The stronger bound follows from the reviewed local classifications, not from the smoothing argument alone.

## Scope of reuse

The negative-index budget is independent of the specific rational
quartic. The marked moving-point count uses the already proved
actual first-symbol geometry; the sextic application also needs
the saturated filtration and ADE classification. The budget does
not identify the Cartier class at a non-Du-Val point and cannot
replace actual local divisor or conductor tests.
