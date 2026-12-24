# A rank obstruction with simple common vertical fibers

Exploratory argument for independent verification, 24 December 2026. The notation and proof of the topological rank bound \(R(x,e)\) are in [strict_rank.md](strict_rank.md). In particular we work in characteristic zero on the actual blowup of the fixed rational quartic.

## Statement

Let two degree-\(a\) homogeneous forms define the quartic set-theoretically, and let \(e\ge2\) be the minimum of their actual normal orders. Suppose \(a\le4e\). Assume the **full generic ordinary normal initial ideal** is a binary complete intersection of forms of degrees \((e,e+n)\). The forms are coprime and \(e(e+n)=a^2/4\). The first form gives a horizontal Cartier divisor \(D\) of bidegree \((d,e)\) on \(E\), after removing vertical content. On the exceptional product, the actual two equations divided by the common order \(e\) give that first form times the two binary multipliers \(P,Q\). A multiplier is allowed to be identically zero.

The following two conditions together are impossible.

1. The common zero divisor of \(P,Q\) is reduced, possibly empty.
2. The horizontal divisor \(D\) is reduced and over each common zero it has \(e\) distinct points.

In the presence of at least one common zero, distinctness in that single fiber already forces the total divisor to be reduced. The allowed horizontal divisor may be reducible, have singularities elsewhere, have constant components or be constant. With no common zeros the result of [strict_rank.md](strict_rank.md) already applies in all degrees, with reducedness provided by its arguments. Thus in the interval under consideration a generic normal CI requires either some multiplier defect of multiplicity at least two or a common multiplier zero at a nonsimple horizontal fiber. This is a restriction on actual global equations.

## The base curve and the general member

Use the two **common-order transforms** \(F/t^e,G/t^e\). They lie in \(|S|\) with \(S=aH-eE\), and at least one is strict. Their complete intersection \(W\) is proper, even if one contains \(E\). Indeed there is no other common surface off \(E\) by the original hypothesis. At the generic point of \(C\), lift the two initial generators to the actual ideal. They generate by Krull intersection, and are related to the displayed pair by an invertible matrix. On dividing both by \(t^e\), they give the ideal of a first equation and \(t^n\) times a unit at each root. This is because the later form is coprime to the first. Thus the horizontal cycle is \(n[D]\). In fact the argument below works whenever the common-order exceptional restrictions are the equation of a reduced horizontal divisor times binary multipliers and the horizontal cycle has this uniform multiplicity.

Put
\[
 A=4a-7e,\quad u=7a^2/4+7e^2-8ae,\quad
 n=a^2/(4e)-e,\quad K= a^2-7ae/2+4e^2.
\]
The two multipliers have degree \(A-d\). Write \(\delta\) for the degree of their reduced common divisor. Its fibers \(V_p\) occur in the cycle with positive coefficients \(w_p\). We have
\[
 [W]=n[D]+\sum_p w_p[V_p],\qquad v:=\sum_p w_p=u-nd.
\]
These formulas follow by intersecting \(S^2\) with \(H,E\) as in R-0077. In particular \(u\ge0\). The quadric restriction on the two original forms gives \(a\ge3e\), hence \(a\ge(16+\sqrt{60})e/7\) by \(u\ge0\).

On a general member \(S_0\) of this actual pencil the cut by \(E\) is
\[
 E|_{S_0}=D+\sum_p V_p+\sum_i U_i
\]
where the \(U_i\) are \(A-d-\delta\) distinct additional fibers meeting \(D\) simply. Indeed, after common-factor division, the system is basepoint free. A general divisor of positive degree is simple by separability in characteristic zero and avoids the specified finite set of singular, branch and fixed values. A residual system of degree zero contributes no moving fibers. The general surface is smooth outside \(W\) by Bertini, and generically regular along every component of the base locus since its cut on \(E\) is reduced. It is therefore normal by the hypersurface criterion, and integral by connectedness as in [strict_rank.md](strict_rank.md).

## What happens at a vertical fiber

Write \(V\) for any one of the fibers above and set \(w=w_p\) on a common fiber, \(w=0\) on a moving fiber. In a neighborhood of \(V\) on the normal surface \(S_0\), the Cartier divisors have Weil expressions
\[
 E|_{S_0}=D+V,\qquad W=nD+wV .
\]
The degree of \(W-wE\) on \(V\) is \(e+w\), because \(S\cdot V=e\), \(E\cdot V=-1\).

At each of the \(e\) attachment points, the local surface is analytically
\[
 xy+t^j=0,\qquad D=(x,t),\quad V=(y,t)
\]
for some \(j\ge1\). Indeed the cut at \(t=0\) is a transverse product. The analytic implicit function theorem gives the critical section in the two plane coordinates as \(t\) varies. Translation and the Morse lemma with parameter reduce the equation to \(xy+f(t)\), preserving the exceptional parameter. The term \(f\) is nonzero by normality and its leading unit can be absorbed in a parameter. The two branches are labeled by exchanging \(x,y\) if necessary. For \(j=1\) this is a smooth point. Otherwise the negative rank is \(j-1\).

The Cartier divisor \((n-w)D=W-wE\) has local degree on \(V\)
\[
 k_i=(n-w)/j_i\in\mathbf Z.
\]
Indeed \(j_iD\) is the divisor of \(x\) on the normal germ and \(x|_V\) has a simple zero. Multiplying the claimed restriction by \(j_i\) proves the assertion also for a possibly negative \(n-w\). Summing over the \(e\) points gives
\[
 \sum_{i=1}^e k_i=e+w.
\]
In particular \(n>w\) and all \(k_i\) are positive integers. For a moving fiber every \(k_i=1\), so the total local negative rank is \(e(n-1)\). For a common fiber, use
\[
 1/k\ \ge\ 1-(k-1)/2\qquad(k\in\mathbf Z_{>0}).
\]
This inequality would be false for real \(1<k<2\). It gives
\[
 \sum_i(j_i-1)=(n-w)\sum_i 1/k_i-e
 \ \ge\ (n-w)(e-w/2)-e.
\]
The surface may have other singularities. Retaining only these isolated attachment singularities, the Milnor-ball argument and (1) of [strict_rank.md](strict_rank.md) now yield
\[
 \begin{aligned}
 R(a,e)&\ge e(A-d)(n-1)-ev-\tfrac12\sum_p w_p(n-w_p)\\
 &= aK-e(A-d)-\tfrac12\sum_p w_p(n-w_p). \tag{5}
 \end{aligned}
\]
The cancellation in the last line uses \(en(A-d)=aK+ev\). The calculation shows why discarding all singularities on fixed vertical fibers would lose much of the information coming from the horizontal contact.

## Numerical contradiction

Use \(G(a,e)=aK-eA-R(a,e)\) from the companion note. Equation (5) requires
\[
 G(a,e)+ed\le\tfrac12\sum_p w_p(n-w_p).
\]
Cauchy and \(\delta\le A\) bound this right hand side by \(v(n-v/A)/2\), with the empty sum understood as zero. Because
\[
 3u-eA=\tfrac74(3a-4e)(a-4e)\le0,\qquad
 0\le v\le u,\qquad n\ge16e/9
\]
(the last uses \(a\ge10e/3\)), this is at most \(L(a)=u(n-u/A)/2\). For real \(a\) in the allowed interval with \(u\ge0\), its derivative satisfies
\[
 L'(a)\ge \tfrac12 u'(n-2u/A)\ge55e^2/27.
\]
Indeed \(u'=7a/2-8e\ge11e/3\), and the omitted terms are nonnegative. Also
\[
 \partial_aG=(a-3e)(a-4e)+4a-8e-19/3\le8e-19/3.
\]
For \(e\ge3\) the lower bound on \(L'\) exceeds the upper bound on \(\partial_a G\). Consequently
\[
 G(a,e)-L(a)\ge G(4e,e)-L(4e)=6e^2-15e+2>0,
\]
which is impossible.

For \(e=2\), the allowed degree is \(a=8\), since \(a\) is even. Thus \(n=6,u=12,G=28\). No common fiber can have \(w=1\), since it would give two positive integers \(k_i\) summing to three and each dividing five. Hence the loss term is at most \(2\sum w_p\le24\), another contradiction.

## Limits and comparisons

The lowest two-degree relation is used here in its full generic CI sense. The conclusion does not cover every tangent cone of two displayed equations. A higher common multiplicity on a vertical fiber makes its equation in \(E|_{S_0}\) nonreduced. A singular or ramified horizontal fiber makes the local plane cut fail the transverse product hypothesis. In either case one cannot assert the local \(A_{j-1}\) calculation. The separate [vertical-layer estimate R-0159](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/vertical_layer_multiplicity_bound.md) allows arbitrary common symbol multiplicity, but does not supply this rank calculation. The ordinary product and Milnor methods have the same sources as the companion note.
