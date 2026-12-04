# Marked surface modifications: Milnor index and Cartier class

**Review candidate, extracted without changing the mathematical claims.** These calculations are reusable inputs to the [degree-nine sextic argument](sextic_degree_nine_gcd.md). The original source is the [translated-cycle frontier](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md). Work with isolated complex hypersurface germs. The existing [smoothing budget](milnor_negative_index_budget.md) and [ordinary point Cartier criterion](ordinary_point_cartier_picard_test.md) supply the background. No independent review is asserted.

## The negative index after one blowup of a reduced cubic cone

Let a normal hypersurface germ of multiplicity three have reduced
projectivized tangent cone \(D\), a plane cubic, with \(c\) irreducible
components. Its point blowup \(X\) is normal near the exceptional
Cartier divisor \(D\), since it is regular away from the finite
singular directions of \(D\). Let \(R_i\) be the residual singularities
of \(X\) on \(D\). Then
\[
           \mu_-(S)=7+c-b_1(D)+\sum_i\mu_-(R_i),
\]
where \(b_1(D)\) is the topological first Betti number of the reduced
projective cubic. This compares Milnor forms of actual isolated
hypersurface germs; it is not a supported smoothing.

Indeed \(\mathcal O_D(-D)=\mathcal O_D(1)\) and positive twists
of \(\mathcal O_D\) have \(H^1=0\) by duality, even if \(D\) is reducible
(the dualizing sheaf is trivial and a negative twist has no
sections on any component). Formal functions gives
\(h^1(X,\mathcal O_X)=h^1(D,\mathcal O_D)=1\) over the local base.
Resolve \(X\) and use the Leray sequence for this resolution:
\(p_g(S)=1+\sum p_g(R_i)\), since \(H^2(X,\mathcal O_X)=0\)
(the fibers of the map to the affine local surface are at most
one-dimensional). Ambient adjunction gives \(K_{X/S}=-D\).
On the resolution its pullback has square \(-3\) and is orthogonal
to all exceptional classes of the resolution of \(X\).
The remaining squared canonical terms are exactly the local
terms for \(R_i\). The exceptional component count gains \(c\),
one for each component of \(D\). If further point blowups are
used to get normal crossings of the total exceptional curve,
each raises the component count by one and lowers the squared
canonical term by one.

Finally the first Betti number of the resolved exceptional divisor
over \(S\) is \(b_1(D)+\sum b_1(\mathrm{link}(R_i))\).
One way to see the equality is to collapse each connected
exceptional fiber over a residual point: the quotient recovers
\(D\), and each fiber contributes its own \(H_1\).
On a normal-crossings model \(H_2\) is spanned by components,
so the collapse is surjective on \(H_2\) of the quotient and
does not kill a fiber \(H_1\) in the long exact sequence.
Resolving points where \(X\) is smooth adds only trees.
The \(H_1\) of the resolved exceptional curve computes \(b_1\)
of the link, by the negative-definite intersection matrix.
Substitute these identities into the
[Steenbrink formula](https://www.numdam.org/item/10.5802/wbln.14.pdf),
\(\mu_-=10p_g+Z_K^2+\#\mathrm{exc}-b_1(\mathrm{link})\).

The same formula applies when the full exceptional plane cubic is nonreduced, provided its point blowup is normal: use the full Cartier divisor in the conormal and canonical computations and count reduced components and the Betti number of the underlying space. For a possibly nonreduced plane cubic the vanishing of positive twists follows directly from the plane hypersurface sequence and duality. Normality ensures isolated residual singularities. This is not a formula for a nonnormal blowup.

## The combined Cartier class at a marked node

At a node of a reduced cubic tangent cone on a normal point blowup, let the residual model
be \(UV=t^n\) with \(n\ge2\). The strict smooth marked curve \(C'\)
is a graph over \(t\), of orders \(p,q>0\) in \(U,V\), with
\(p+q=n\). Denote the two exceptional axes by
\(D_U=(U,t)\), \(D_V=(V,t)\), and their coefficients in the pullback
of the genuine mate by \(a,b\). The actual marked Cartier condition
is not that \(9C'\) be Cartier. The marked numerical and class-group calculations below specialize to weight nine for the sextic application. In fact
\[
 \operatorname{div}(U-U|_{C'}(t))=C'+pD_U,\quad
 \operatorname{div}(U)=nD_U,\quad \operatorname{div}(t)=D_U+D_V .
\]
Thus the combined condition is
\(n\mid a-b-9p\). The rational intersections of \(C'\) with the axes
are \(p/n,q/n\), by restricting \(\operatorname{div}(U)\) and
\(\operatorname{div}(V)\) to \(C'\). At unmarked nodes the old
difference-divisibility and conductance \(1/n\) still hold.

After interchanging \(U,V\) if needed, take \(p\le q\), and write
\(j=(a-b-9p)/n\). The mate is a unit times
\((U-U|_{C'})^9 U^j t^b\), by the displayed divisors and normality;
the expression is in the fraction field and the divisor is
effective. The first-quotient generator downstairs pulls back as
\(z=t(U-U|_{C'})\), up to a choice of representative of its saturated
linear class. Indeed the \(U\) direction is the free one after
saturating the residual first relation, as the \(V\) coefficient
has smaller order \(p\). The coordinate changes to split the node
preserve \(t\); a residual germ function vanishing on \(C'\) has a
linear normal part along \(C'\) with coefficients in \(t\), giving
the claimed lift for this linear class. Higher-normal terms have no
effect on the quotient \(z^9/h\) restricted to \(C\) in the generic
transverse DVR. Hence
\[
                s=2+p,\qquad 2T=9-b-jp-s .
\]
Equations with \(p>q\) are read with the two axial labels reversed.
This computes the socle from the whole Cartier divisor rather than
an assumed Cartier multiple of the strict mark alone.

## Weighted gradient lower bound

For any choice of
positive integer weights \(w_i\), if \(\operatorname{wt}(F)\ge d\),
the isolated gradient algebra satisfies
\[
                 \mu\ \ge\ \frac{\prod_i(d-w_i)}{\prod_i w_i}
\]
when \(d>w_i\). To see this directly, make the finite flat
substitution \(x_i=X_i^{w_i}\) **in the three already-formed
partial derivatives**, so each acquires ordinary order at
least \(d-w_i\). The length of their quotient is multiplied
by \(\prod_i w_i\). The ordinary local intersection multiplicity
inequality gives the claimed bound.

Here the partial derivatives are those of an isolated hypersurface singularity; the finite flat monomial pullback multiplies local lengths, and the usual local intersection multiplicity bound applies to the pulled-back regular sequence. This is an estimate for the Milnor number, not directly the negative index. To use it for the latter requires a separate signature estimate.
