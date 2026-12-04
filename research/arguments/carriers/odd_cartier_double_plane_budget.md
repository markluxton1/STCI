# Negative-index bounds for odd-Cartier marks on double planes

**Candidate for independent review.** This supplies a smaller local target
for the degree-nine sextic gcd argument. It combines classical link
topology, the discriminant norm, and published surface-singularity
inequalities, without classifying tangent cones.

## Inputs and scope

Work over the complex numbers with a normal isolated hypersurface germ
\[
 S:\ x^2=g(t,y)
\]
of multiplicity two and squarefree discriminant \(g\). Assume a smooth
marked curve \(C\) has an actual odd Cartier multiple \(mC\).
At a singular point the mark projects immersively to the plane
because its tangent lies in the kernel plane of the square in the
rank-one Hessian case. The argument is for non-Du-Val points, which
necessarily have that Hessian rank. Straighten its projection to
\(y=0\). It cannot be a ramification component, since then its
Cartier index would be exactly two.

The [discriminant norm test](sextic_degree_nine_double_planes.md#a-local-double-plane-cartier-test)
gives even intersection order with each irreducible discriminant branch.
Write \(r\) for the number of these branches, \(e\) for the number
of components of the minimal exceptional resolution, \(p_g\) for
local geometric genus, and \(b_1\) for the first Betti number
of the surface link. Do not confuse the two component counts.

## A branch-topological constraint

The surface link is the double branched cover of the discriminant
link. For a connected Seifert surface, with Seifert matrix \(V\),
its first integral homology is presented by \(V+V^t\).
See W. B. R. Lickorish,
[*An Introduction to Knot Theory*, Theorem 9.1](https://doi.org/10.1007/978-1-4612-0691-0);
equivalently the classical link-nullity description in
[the Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Knots_and_links%2C_quadratic_forms_of).
Modulo two the matrix equals \(V-V^t\), the intersection form
of the connected Seifert surface. Its radical has dimension \(r-1\)
(the boundary classes with their one sum relation). Thus
\[
 b_1\le\dim_{\mathbf F_2} H_1(\operatorname{link}S;\mathbf F_2)=r-1.
 \tag{O1}
\]
The estimate uses rank over the rationals for \(b_1\), not equality
between the rational and mod-two Betti numbers.

The norm parity imposes more than a count of discriminant branches.
Every smooth branch must be tangent to the projected mark, since
a transverse smooth branch would have intersection order one.
Consequently every pair of distinct discriminant branches has
intersection multiplicity at least two: for two smooth branches
this is common tangency, and otherwise it is the product-of-
multiplicities lower bound. The plane-curve Milnor addition formula
and the suspension identity \(\mu(S)=\mu(g)\) give
\[
 \mu=\sum_i\mu(g_i)+2\sum_{i<j}I(g_i,g_j)-r+1
      \ \ge\ (r-1)(2r-1).
 \tag{O2}
\]
These two bounds apply regardless of the particular odd Cartier
multiple, including marks whose contact orders are large.

## Eight negative directions are necessary

Suppose \(S\) is not Du Val. The Steenbrink relations are
\(\mu=\mu_-+2p_g\) and \(\mu_+=2p_g-b_1\).
[Enokizono, Theorem 3.1](https://arxiv.org/abs/1805.04999)
gives \(\mu_--\mu_+>2p_g+e\) for a non-Du-Val
hypersurface surface singularity. In particular
\[
 \mu_->4p_g+e-b_1,\qquad \mu_->2p_g+e .
 \tag{O3}
\]
Assume for contradiction \(\mu_-\le7\).
Since the surface is Gorenstein and not Du Val, \(p_g\ge1\).
By the second strict inequality, \(p_g\le2\).

If \(p_g=2\), the first inequality forces \(b_1\ge e+2\ge3\).
By O1 there must be at least four discriminant branches.
By O2 their Milnor number is at least 21, contrary to
\(\mu=\mu_-+4\le11\).

If \(p_g=1\), apply Laufer's minimally elliptic theorem:
the fundamental cycle \(Z_f\) equals the anticanonical cycle
and \(\operatorname{mult}S=\max(2,-Z_f^2)\).
See [Laufer's results, Theorems 2.7 and 2.8 in this account](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2017/0024/0002/maa-2017-0024-0002-a009.pdf).
In particular \(d=-Z_f^2\le2\).
The [Steenbrink formula](milnor_negative_index_budget.md#every-non-du-val-hypersurface-singularity-costs-at-least-six)
gives
\[
 \mu_-=10-d+e-b_1\ge7,
\]
since \(e\ge1\) and \(b_1\le2p_g=2\).
Equality requires \(d=2,e=1,b_1=2\).
Write \(E\) for the single reduced exceptional component.
A general hyperplane cuts the smooth strict mark once over the
singularity. Its exceptional coefficient and the intersection of
the strict mark with \(E\) are positive integers, so each is one.
The fundamental cycle has coefficient at most that of the
exceptional hyperplane cycle (the latter is anti-nef); hence
\(Z_f=E\), and \(E^2=-2\).
The actual Cartier multiple \(mC\) pulls back with exceptional
coefficient \(m/2\) by orthogonality. This is not integral for
odd \(m\), a contradiction.

Thus
\[
 \boxed{\mu_-\ge8}
 \tag{O4}
\]
for every non-Du-Val double-plane point with a smooth odd-Cartier mark.

## Consequences within the thirteen-direction budget

Assume \(\mu_-\le13\) and \(m\) is odd. The multiplicity bound in the
[degree-nine gcd reduction](sextic_degree_nine_gcd.md#why-multiplicity-at-most-three-suffices)
uses O3 and \(\mu=\mu_-+2p_g\) to give \(\mu\le23\).
Then O2 excludes five or more discriminant branches.
If \(r=4\), O2 gives \(\mu\ge21\) and hence \(p_g\ge4\);
O1 gives \(b_1\le3\), so O3 implies \(\mu_->16+1-3=14\),
impossible. Therefore \(r\le3\), \(b_1\le2\), and O3 gives
\(\mu_-\ge4p_g\), hence \(p_g\le3\).
This is independent of the sequence of blowups of the discriminant.

For the singleton sextic degree-nine gcd row, one non-Du-Val
double-plane point consumes at least eight of the thirteen fixed
negative directions. It is the **only** non-Du-Val fixed point:
another would consume at least six by the general bound.
The remaining fixed ADE rank is at most five.
Inspect the established
[marked ADE table](sextic_ade_reduction.md#marked-local-models-and-exact-defects):
only \(A_2\) with \(s=T=1\) and \(A_5\) with \(s=T=2\)
can occur under this rank cap, since the actual marked index
divides nine. Thus the ADE fixed remainder has sums \(s=T=j\le2\).

The global fixed budgets now force the unique non-Du-Val point to have
\[
 s=\ell+1-j,\qquad T=4\ell-17-j.
\]
In particular the precise necessary rows are
\[
\begin{array}{c|c|c|c}
 \ell&s&T&s-T\\ \hline
 5&6-j&3-j&3\\
 6&7-j&7-j&0\\
 7&8-j&11-j&-3
\end{array}
 \qquad 0\le j\le2.
\]
Every such point must have \(s\ge4\).
In the notation of the [different comparison](marked_different_and_socle.md),
its different is
\[
 \delta=\frac{2s}{3}+\frac{2(6-\ell)}{3},
\]
by substituting \(s-T=18-3\ell\) into
\(2T=8s-9\delta\).

This reduces the necessary double-plane review to the high-symbol
sector: it would suffice to establish \(s\le4\) and exclude
\((s,T)=(4,1)\) there (the latter is the only row left if \(s=4\)).
In particular there is no need to check all three local inequalities
for double-plane points of symbol order two or three in this global
application. Those local questions can still have independent value.

## Boundary

O1 and O2 are consequences of standard results and the prior norm
parity. O4 and the new high-symbol reduction are candidate
applications for independent review. They do not bound the
first-symbol order by themselves, exclude all multiplicity-three
points, or establish the degree-nine gcd exclusion. The previous
local analysis is retained.
