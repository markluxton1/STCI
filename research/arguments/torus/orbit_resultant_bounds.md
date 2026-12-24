# From extreme coefficients to a bound at any one orbit

Use the hypotheses of [orbit endpoint interpolation](orbit_endpoint_interpolation.md)
and \(M_1\ne0\). No padding is needed. Write \(\alpha,\gamma\) for the
least and greatest weights of \(F_a\), \(\lambda,\mu\) for those of
\(G_b\), and \(d=\gamma-\alpha,\ e=\mu-\lambda,\ D=d+e\).
Here is a version of the [concentration bound (10)](orbit_mark_forcing.md#how-much-can-one-mark-carry)
that uses only weight ranges, the extreme factors and local coefficient
containments. It can require another mark before determining the orbit
resultant or any generic multiplicities.

For a tested actual \(p\), take the two ambient gcds
\(H_0=\gcd(F_\alpha,G_\lambda)\), \(H_\infty=\gcd(F_\gamma,G_\mu)\).
Let \(c_\epsilon(p)\) be the maximum of
\(\operatorname{ord}_{C_p} A/\deg A\) over prime factors \(A\) of
\(H_\epsilon\), with zero for no factors. Here order is the order in
the ambient regular local ring at the generic point. Define
\[
 N_0=4ab-b\alpha-a\lambda,\qquad N_\infty=b\gamma+a\mu-4ab,\qquad
 L_p=\lfloor N_0 c_0(p)\rfloor+\lfloor N_\infty c_\infty(p)\rfloor-D.
\]
Then
\[
 0\le b_p^*=s_0(p)+s_\infty(p)-D\le L_p.                       \tag{12}
\]
One may replace either \(c_\epsilon(p)\) by \(1/2\), or by \(1/3\)
if the corresponding gcd lacks the factor \(xy-q_pzw\). Thus, for
instance, when both lack this factor,
\[
 b_p^*\le \lfloor (bd+ae)/3\rfloor-D .
\]
No assumption excluding quadric **initial** factors follows from the
absence of a quadric **generator**.

## Counting the two boundary divisors

Form the same orbit equations over \(\mathbf P^3\times\mathbf P^1\)
using \(F(z,rx,r^3y,r^4w)\) and \(G(z,rx,r^3y,r^4w)\), stripped and
homogenized. They cut properly, by properness over the punctured line
and the nonzero extremes. The components at each end are
\(A\times\{\epsilon\}\) for the indicated prime factors, with generic
intersection lengths \(m_{\epsilon,A}\). Here \(A\) also denotes its
surface. **Include coordinate factors.** Over the punctured line the
moving scheme has constant reduced support, since every component is
an orbit closure. Thus its closure has no points over a line disjoint
from all the \(C_p\).

The degree sums satisfy
\[
              \sum_A m_{\epsilon,A}\deg A=N_\epsilon.           \tag{13}
\]
Restrict the two moving forms to a general line \(\ell\) in
\(\mathbf P^3\) and take the binary resultant along that line.
On \(r\ne0\) the resultant never vanishes for any disjoint line.
As a Laurent polynomial in \(r\) it is therefore a monomial.
The exponent is constant on disjoint lines. Indeed use ordered line
frames, an irreducible open, and disjoint open sets where each possible
coefficient is nonzero. Evaluate on \(z=w=0\), a disjoint line.
The binary change \(x,y\mapsto rx,r^3y\) gives exponent \(4ab\),
and stripping subtracts \(b\alpha+a\lambda\). The total degree in
the parameter coordinates is \(bd+ae\). Hence the two orders are
\(N_0,N_\infty\). The order of the resultant on the general line
is the intersection length over the corresponding end, by the
square Sylvester presentation over a DVR. A general line meets the
surfaces transversely in their smooth opens, missing intersections
between different surfaces at the same end, and counts each with its
generic multiplicity. This proves (13). For generators adapted at
the given end this is the [intrinsic determinant index on the disjoint
line](chow_matched_equation_layers.md#a-binary-determinant-index-and-what-it-does-not-recover).
For other choices it is the valuation for the displayed rows.

On the coordinate torus, the change of parameter \(r\mapsto rx/z\)
identifies this construction with the two schemes \(W_\epsilon\) in
the paired plane times a free torus coordinate. A non-coordinate
factor is a weight eigenform and its generic order on \(C_p\) equals
the order of its Laurent equation at \(p\). The finite pushforward
of \(\mathcal O_{W_\epsilon}\) on the smooth surface \(T\) has fiber
dimension \(s_\epsilon(p)\). Its dimension is bounded above by
\[
                    \sum_A m_{\epsilon,A}\operatorname{ord}_{C_p} A .
\]
Indeed at \(p\) this module, if nonzero, has depth one by purity,
and hence a square free resolution of length one over the regular
local ring by the Auslander–Buchsbaum formula. Its determinant has
exactly the indicated orders at
height one. Its order at \(p\) is at least the corank at \(p\), by
splitting off unit entries. This proves (12) by (13) and (3).

For a prime factor other than the marked quadric, restrict it to
that quadric. A generic vanishing of order \(l\) forces the divisor
to contain \(lC_p\). On a smooth quadric the two bidegrees of \(C_p\)
are one and three, by the graph parametrization. Thus \(\deg A\ge3l\).
The quadric itself has ratio \(1/2\). This proves the stated replacements.

There is also an incidence constraint at each end. Put \(u=\deg H_\epsilon\).
Then
\[
             4\sum_{p:s_\epsilon(p)=0} n_p\le(a-u)(b-u).
\]
Off the gcd the two endpoint equations cut just the corresponding
flat fibers of \(X\). Dividing out the ambient gcd preserves those
local lengths and gives coprime forms. Apply Bézout, interpreting
a unit as giving the empty intersection. In particular **each** end
meets some actual orbit. Otherwise \(u=0\) and the extreme pair
itself realizes the entire translated cycle by degree exhaustion,
contrary to the eigenform argument. This recovers the singleton
extreme-gcd necessity of [Hellus–Hübl, Theorem 1.2](https://arxiv.org/pdf/1312.7661#page=4)
and gives a weighted version for multiple components.

## A second constraint on the same factors

The weights of these same ambient divisors obey
\[
 \sum_A m_{0,A}\operatorname{wt}(A)=3ab-\alpha\lambda,\qquad
 \sum_A m_{\infty,A}\operatorname{wt}(A)=\gamma\mu-3ab.
\]
To verify both gradings by ordinary intersections, take a base
\(\mathbf P^2\), \(L=\mathcal O(1)\), \(\chi=c_1(L)\). Replace the
two projective spaces by the bundles of **lines** in
\(\mathcal O\oplus L\oplus L^3\oplus L^4\) and
\(\mathcal O\oplus L^{-1}\) over this base and take their fiber
product. Write \(H,\xi\) for the first Chern classes of the duals
of the tautological lines. The four coordinate divisors have classes
\(H+w\chi\) for weights \(w=0,1,3,4\), and \(s,t\) have classes
\(\xi,\xi-\chi\). Thus the two orbit equations are sections of classes
\(aH+\alpha\chi+d\xi,\ bH+\lambda\chi+e\xi\). Trivializing \(L\)
gives the original construction, including all component lengths.

Each horizontal reduced component is pulled back from the first
bundle. Its class is \(4(H+\chi)(H+3\chi)\). Indeed its fiber
degree is four, and the class restricts to zero on the two missing
coordinate sections for \(x,y\), where \(H=-\chi,-3\chi\).
These determine all three coefficients by the
[projective bundle formula](https://stacks.math.columbia.edu/tag/02TX).
An endpoint factor has first-bundle class
\(\deg(A)H+\operatorname{wt}(A)\chi\) since it is an eigenform.
Restrict the equality of cycle classes to the zero section \(t=0\),
where \(\xi=0\). The contribution of its own endpoint divisor
uses the normal class \(-\chi\), so
\[
 (aH+\alpha\chi)(bH+\lambda\chi)
 =ab(H+\chi)(H+3\chi)
 -\chi\sum_A m_{0,A}\big(\deg(A)H+\operatorname{wt}(A)\chi\big).
\]
At infinity \(\xi=\chi\), giving \(\gamma,\mu\) on the left and
normal class \(+\chi\) on the right. The two comparisons give (13)
and the asserted weights, including all coordinate factors.

At \(z=1\) each coefficient monomial in \(U,V\) has total degree
at most \(\operatorname{wt}(A)/3\). Hence \(3\operatorname{ord}_{C_p}A
\le\operatorname{wt}(A)\). At \(w=1\) use the reversed weights.
Consequently in (12) one can also use
\[
 3s_0(p)\le3ab-\alpha\lambda,\qquad
 3s_\infty(p)\le3ab-(4a-\gamma)(4b-\mu).
\]
If \(h_\epsilon\) is the smaller of the two gaps from the
extreme coefficient to the next one at that end, then
\(m_{\epsilon,A}\ge h_\epsilon\operatorname{ord}_A H_\epsilon\).
Indeed reducing the local intersection at the generic factor modulo
the \(h_\epsilon\)-th power of the parameter leaves just the two
extremes there. The degrees and weights assigned to coordinate or
other unused factors cannot be spent again at the tested mark.

## Forcing a contribution outside a proposed list

Choose \(g_p,d_p\) as in (10). Write
\[
           K_p=d_p(1+\lfloor L_p/g_p\rfloor),\qquad
           N=\left\lceil(4(a+b)-7)/7\right\rceil .
\]
The coefficient ideal with \(g_p=1\) always gives an available choice.
Let \(v_p\) be the least order at \(p\) of any nonzero weight
coefficient of either equation. This is the order of their ideal over
\(k(r)\), since distinct powers of \(r\) cannot cancel identically.
By (10) and (12), the nilpotence index \(\rho_p\) of the maximal ideal
of the generic algebra is at most \(K_p\), and \(\sum_p\rho_p\ge N\).
Also
\[
       v_p^2\le n_p\le v_p(\rho_p-v_p+1)
                  \le v_p(K_p-v_p+1).
\]

Here is the length calculation, including when both rows are singular.
Write \(v=v_p,\ \rho=\rho_p\) and \(\mathfrak n\) for the maximal
ideal of the generic algebra. Work in two regular parameters over
\(k(r)\). Modulo the \((2v-1)\)-st power, each equation kills at
most \(\binom v2\) dimensions of multiples, leaving at least
\(\binom{2v}2-2\binom v2=v^2\). Conversely, with
\(h(j)=\operatorname{length}(A_p/\mathfrak n^j)\), perfect pairing
in the Artin CI gives
\[
 n_p\le h(l)+h(\rho-l),\qquad l=\lfloor\rho/2\rfloor ,
\]
since \(\mathfrak n^l\) annihilates \(\mathfrak n^{\rho-l}\).
The estimate \(h(j)\le\binom{j+1}2\) gives
\(n_p\le\lfloor(\rho+1)^2/4\rfloor\), hence \(\rho\ge2v-1\).
For \(j\ge v-1\) subtract the multiples of the initial form of the
order-\(v\) row to obtain \(h(j)\le vj-\binom v2\). Apply this
at both arguments to get the asserted upper bound. In particular
\(v=1\) implies \(n_p=\rho_p\), a conclusion here, with no generic
embedding-dimension assumption.

There is also a joint restriction on the singular rows. Write \(w\)
for the larger of their two orders, the smaller being \(v\). Modulo
the \((v+w-1)\)-st power the same count of multiples leaves at least
\(\binom{v+w}2-\binom v2-\binom w2=vw\) dimensions. Thus the upper
bound forces \(\rho\ge v+w-1\), and each remaining graded piece
through power \(\rho-1\) is nonzero. Consequently
\[
 n_p\ge\rho_p+(v_p-1)(w_p-1),\qquad
 \sum_p(v_p-1)(w_p-1)\le ab/4-N.
\]
Here the larger order is taken in any chosen generating pair.

One can impose both row orders at once using the nonzero moment.
Write \(f_p=\operatorname{ord}_{C_p}F,\ g_p=\operatorname{ord}_{C_p}G\)
in the original order, \(m=ab/4\), and \(l\) for the number of marks.
Then
\[
 \begin{aligned}
 l+\sum_p g_p(f_p-1)&\le m-\left\lceil(4b-7)/7\right\rceil,\\
 l+\sum_p f_p(g_p-1)&\le m-\left\lceil(4a-7)/7\right\rceil .
 \end{aligned}
\]
Indeed each nonzero weight component \(H\) of \(F\) has order at
least \(f_p\) at every mark by independence of powers of \(r\).
It [survives on some orbit](orbit_mark_forcing.md#why-small-eigenforms-survive).
Its index in (8) is at most \(\rho_p-f_p\), which is nonnegative
since \(\rho_p\ge f_p+g_p-1\). The proof of (7) thus gives
\(7\sum_p(\rho_p-f_p)\ge4b-7\). Subtract this index bound from
the sum of the length bounds
\(n_p\ge(\rho_p-f_p)+1+g_p(f_p-1)\).
Interchange rows for the other inequality. These restrictions
apply to every presentation, including when both rows are singular.

For any list \(S\) of actual marks, including a single one, it follows
that
\[
 \sum_{p\notin S} n_p \ge
 \max\left\{0,\ N-\sum_{p\in S}K_p,\
             ab/4-\sum_{p\in S} v_p(K_p-v_p+1)\right\}.        \tag{14}
\]
The bound is valid in every presentation. The strongest upper bounds
at different marks may be taken from different presentations because
the bounded quantities are intrinsic. If endpoint schemes are known,
replace \(L_p\) by \(b_p^*\), or use the smaller bound in (10).
In the [quartic–quintic example](orbit_endpoint_examples.md) the two
gcds are the cubics \(H,J\), both ratios equal \(1/3\) at \(p_+\),
and \(N_0=N_\infty=45\). Thus \(L_+=10\) and \(K_+=3\), forcing
at least two copies elsewhere **without** knowing the other mark or
computing the order of the mate on the first curve.

The global distinction is essential. This reasoning uses both
the degree of the entire horizontal cycle and the two actual
homogeneous source spaces. Neither (13) alone nor mere incidence on
a pair of auxiliary eigenforms bounds the nilpotent structure in this
way. The right side of (14) can still be zero numerically. The
unresolved question concerns simultaneous realization of such data.

The [simultaneous contact refinements](orbit_endpoint_budget_refinements.md) apply the same degree and weight rows to a specific quadric cut and a general tangent test line. These are Cartier intersections of the vertical cycle, not the attachment-fiber dimension. They give a conditional curvilinear cubic-forcing criterion and residual-support controls.

## Moving resultant and full cycle recovery

The [quotient exceptional cycle and moving resultant](moving_orbit_resultant.md) retain the endpoint divisor weights and recover each actual mark multiplicity by varying the affine quotient direction before elimination. The scalar resultant can have identical values and first rows at a selected mark for different entire translated cycles; the pole-corrected moving factorization sees the full paired Chow form. This does not supersede the endpoint scheme tests.
