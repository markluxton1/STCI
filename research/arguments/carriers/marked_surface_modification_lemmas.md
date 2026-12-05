# Marked surface modifications: Milnor index and Cartier class

**Reviewed local lemmas (R-0125–R-0127).** The shared comparison and class calculations have been separated from their degree-nine applications; the extracted statements have been independently reviewed within their stated scopes. These calculations are reusable inputs to the [degree-nine sextic argument](sextic_degree_nine_gcd.md). The original source is the [translated-cycle frontier](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md). Work with isolated complex hypersurface germs. The existing [smoothing budget](milnor_negative_index_budget.md) and [ordinary point Cartier criterion](ordinary_point_cartier_picard_test.md) supply the background. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) for the local classification and comparison checks.

## Negative-index comparison on a partial resolution

This is the common calculation underlying the three modification
arguments in the frontier, not a new independent singularity classification.
The input is Steenbrink's signature formula, stated in Popescu-Pampu,
[*Complex singularities and contact topology*, Theorem 4.18](https://www.numdam.org/item/10.5802/wbln.14.pdf#page=44).

**Scope.** Let \(S\) be an isolated complex normal hypersurface surface
germ, and let \(\pi:X\to S\) be a proper normal Gorenstein modification
which is an isomorphism away from its distinguished point. Assume the
reduced exceptional fiber \(D_{\rm red}\) is a connected compact curve
with \(c\) irreducible components, and the finitely many residual
singularities \(R_i\) of \(X\) are isolated hypersurface singularities.
Work over a sufficiently small Stein representative of \(S\).
Write \(p=h^1(X,\mathcal O_X)\) and let \(K_{X/S}\) denote its Cartier
relative canonical divisor, supported over the point.

**Statement.** With the square calculated by numerical pullback,
\[
 \boxed{\mu_-(S)=10p+K_{X/S}^2+c-b_1(D_{\rm red})
                      +\sum_i\mu_-(R_i).} \tag{M}
\]
All Betti numbers are topological. The scheme multiplicities in an
exceptional Cartier divisor may affect \(p\) and the canonical square,
but not \(c\) or \(b_1(D_{\rm red})\).

**Proof.** Resolve \(X\) and use the Leray sequence over the local Stein
base: \(p_g(S)=p+\sum_i p_g(R_i)\), since \(H^2(X,\mathcal O_X)=0\)
(the fibers of \(\pi\) have dimension at most one).
On the resolution the relative canonical divisor is the pullback
of \(K_{X/S}\) plus the relative canonical terms of the resolutions
of the \(R_i\). The pullback is orthogonal to all those exceptional
components, so the squares add. Before extra blowups for normal
crossings, the number of exceptional components over \(S\) is
\(c\) plus the total of the component counts over the \(R_i\).
Each additional point blowup adds one component and subtracts one
from the canonical square, preserving their sum.

The first Betti number of the resolved exceptional curve over \(S\)
is \(b_1(D_{\rm red})+\sum_i b_1(\operatorname{link}R_i)\).
Collapse each connected exceptional fiber over \(R_i\); the quotient
recovers the underlying curve of \(X\). The map on second rational
homology is surjective since each component of \(D_{\rm red}\) has
a strict transform mapping onto it with degree one. The long exact
sequence for the collapse then identifies the first homology ranks
additively. Additional blowups at smooth points preserve this rank.
The first homology of the resolved exceptional curve computes the
rational first Betti number of the link by negative definiteness.
Apply Steenbrink's formula
\(\mu_-=10p_g+Z_K^2+\#\mathrm{exc}-b_1(\operatorname{link})\)
on both sides to obtain (M).

This comparison is not an assertion that local Milnor fibers on the
modification embed into a common smoothing of \(S\); no smoothing
compatible with the modification is assumed.

## The negative index after one blowup of a reduced cubic cone

Let a normal isolated hypersurface surface germ of multiplicity
three have projectivized tangent cone \(D\), a plane cubic.
Assume its point blowup is normal. This is automatic for a reduced
tangent cone, since the blowup is regular along its smooth directions
and is a hypersurface with only isolated residual singularities.

The full exceptional Cartier divisor is \(D\), even when it is
nonreduced. Its conormal bundle is \(\mathcal O_D(1)\).
The plane hypersurface sequence gives
\(H^1(D,\mathcal O_D(j))=0\) for all \(j>0\), and
\(h^1(D,\mathcal O_D)=1\). Formal functions, using the exceptional
ideal pulled back from the maximal ideal, therefore gives
\(h^1(X,\mathcal O_X)=1\). Ambient adjunction gives
\(K_{X/S}=-D\) with square \(-3\). Substitute in (M):
\[
 \mu_-(S)=7+c-b_1(D_{\rm red})+\sum_i\mu_-(R_i).
\]
Here \(c\) counts reduced components. This specializes to the original
reduced-cubic formula and includes nonreduced cubic cones with normal
blowup. It does not apply to a nonnormal blowup.

The [double-plane argument](sextic_degree_nine_double_planes.md)
uses (M) for its normalized plane blowup and its weighted Weierstrass
blowup. Those sections retain their separate computations of \(p\)
and the relative canonical square.

## Reduced reducible tangent cone with smooth point blowup

Suppose \(D=\sum_i D_i\) is reduced, with at least two components
of degrees \(d_i\), and the point blowup is smooth along \(D\).
Let \(r=\sum_i d_i\). Assume all the marked branches through
the old point meet \(D\) at the same smooth direction on \(D_j\).
Here there is a closed formula for every exceptional coefficient.
The intersections of distinct \(D_i,D_k\) equal \(d_i d_k\)
by plane Bézout: at their meeting the blown-up hypersurface
equation has nonzero derivative in the exceptional parameter,
so their intersections on it are computed in the two plane
coordinates. From \(D\cdot D_i=-d_i\) the diagonal is
\(D_i^2=-d_i(r+1-d_i)\). If \(M\) is the intersection matrix,
\[
 -M=(r+1)\operatorname{diag}(d_i)-(d_id_k)_{ik},
 \qquad
 (-M)^{-1}=\frac{\operatorname{diag}(1/d_i)+\mathbf 1\mathbf 1^t}{r+1}.
\]
Multiplying the two matrices verifies the inverse directly.
The strict weighted cycle meets only \(D_j\), with total \(m\).
A Cartier total cycle must therefore have exceptional coefficients
\[
        \beta_i=\frac{m}{r+1}\quad(i\ne j),\qquad
        \beta_j=\frac{m}{r+1}\left(1+\frac1{d_j}\right).
\]
In particular \(r+1\mid m\) and \(d_j\mid m/(r+1)\).
This condition differs from \(r\mid m\) for integral tangent
cone and is not a claim of sufficiency: restriction of the
pullback line bundle to the whole reducible exceptional curve
can still detect gluing.

## The combined Cartier class at a marked node

At a node of a reduced cubic tangent cone on a normal point blowup, let the residual model
be \(UV=t^n\) with \(n\ge2\). The strict smooth marked curve \(C'\)
is a graph over \(t\), of orders \(p,q>0\) in \(U,V\), with
\(p+q=n\). Denote the two exceptional axes by
\(D_U=(U,t)\), \(D_V=(V,t)\), and their coefficients in the pullback
of the genuine mate by \(a,b\). For any positive marked weight \(m\), the actual Cartier condition on the mixed divisor \(mC'+aD_U+bD_V\) concerns the full class, not the class of \(mC'\) alone. In fact
\[
 \operatorname{div}(U-U|_{C'}(t))=C'+pD_U,\quad
 \operatorname{div}(U)=nD_U,\quad \operatorname{div}(t)=D_U+D_V .
\]
Since \(D_U\) generates the local cyclic class group of order \(n\), the mixed divisor is Cartier if and only if
\[
 n\mid a-b-mp.
\]
This local class calculation is independent of the degree and the origin of the partial modification. The rational intersections of \(C'\) with the axes
are \(p/n,q/n\), by restricting \(\operatorname{div}(U)\) and
\(\operatorname{div}(V)\) to \(C'\). At unmarked nodes the old
difference-divisibility and conductance \(1/n\) still hold.

### Sextic application: the actual top-socle order

For the cubic-cone blowup and weight \(m=9\), after interchanging \(U,V\) if needed, take \(p\le q\), and write
\(j=(a-b-9p)/n\). The mate is a unit times
\((U-U|_{C'})^9 U^j t^b\), by the displayed divisors and normality;
the expression is in the fraction field and the divisor is
effective. To justify the normal generator, use coordinates \((t,x,y)\)
with the original mark \(x=y=0\) and the blowup coordinates
\(X=x/t,Y=y/t\). The parameter-preserving analytic coordinate
change to \(U,V\), followed by subtracting their values on the
mark, is invertible in the two normal directions over the
completed parameter ring. The old hypersurface equation is
\(t^3\) times the transformed one up to a unit, so its two
normal derivatives along the mark are \(t^2\) times the
transformed derivatives, up to an invertible change of basis
and a unit. In \(UV=t^n\) these derivatives have orders
\(q,p\). Removing the common factor, the coefficient of
\(d(V-V|_{C'})\) is a unit; hence \(U-U|_{C'}\) generates the
torsion-free first quotient, including when \(p=q\).
Write its linear normal part in the blowup coordinates as
\(\lambda(t)X+\mu(t)Y\). Choose \(z=\lambda(t)x+\mu(t)y\)
in the completed downstairs ambient ring. The pullback of
\(z\) equals \(t(U-U|_{C'})\) modulo the square of the strict
mark ideal, and its saturated linear class is a generator.
No nonlinear change of the blowup coordinates needs to
descend. Higher-normal terms do not affect the ratio in
the residue field of the generic transverse DVR; there
\(z^9/h\) has residue equal, up to a unit on the mark, to
\(t^{9-b}U^{-j}|_{C'}\). Hence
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
