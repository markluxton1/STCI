# Computing the pole bound from the actual branches

This calculation connects the Plücker test with [the proposed potential theorem](hyperplane-potential.md). The branch calculation is independent of that theorem. It does not by itself assert that any of the necessary data are realized by homogeneous equations.

Let \(F_a,G_b\) cut out the fixed quartic set-theoretically in characteristic zero. Let \(R\) be the last nonzero power of the maximal ideal of the generic transverse Artin algebra. Extend the generic residue field as necessary. Suppose the first carrier is formally a union of \(p\) distinct smooth transverse-plane branches, with not necessarily distinct tangents. After a generic coordinate choice the completed equation can be written, up to a unit, as
\[
 F=\prod_{i=1}^p(z-f_i(u)),\qquad f_i\in uK[[u]].
\]
Put
\[
 m_i=\operatorname{ord}_u G(u,f_i(u)),\qquad
 h_{ij}=\operatorname{ord}_u(f_i-f_j),\qquad
 S_i=\sum_{j\ne i}h_{ij}.
\]
Here \(\sum m_i=ab/4\) by the intersection formula, or by the determinant of multiplication by \(G\) in the free algebra modulo \(F\). The following estimates involve no global normalization condition.
\[
 \boxed{\ \max_i m_i+p-2\le R\le\max_i(m_i+S_i)-1.\ }          \tag{1}
\]
For the upper bound take any series of order at least \(k=\max(m_i+S_i)\). Its evaluations divided by those of \(G\) have valuations at least \(S_i\). The Lagrange interpolation polynomial in \(z\) then has coefficients in \(K[[u]]\), since the denominator at branch \(i\) has valuation \(S_i\). Subtracting \(G\) times this polynomial leaves a series divisible by every distinct branch factor, hence by \(F\). For the lower bound take
\[
 u^{m_i-1}\prod_{j\ne i}(z-f_j(u)).
\]
If divisible by \(G\) modulo \(F\), the quotient vanishes on all other branches and therefore is divisible by all their factors. Its evaluation at \(i\) would have valuation at least \(S_i\), whereas direct division gives \(S_i-1\). This proves (1). It also works for one branch.

If the order-\(p\) initial form of \(F\) is squarefree, all these hypotheses hold and \(h_{ij}=1\). Indeed choose a transverse axis missing its roots and substitute \(z=uw\). After division by \(u^p\), the distinct roots lift by the implicit function theorem, and the product has the required order. Consequently
\[
 R=\max_i m_i+p-2.                                                 \tag{2}
\]
If the initial form is irreducible over \(k(C)\), conjugacy gives \(m_i=ab/(4p)\). The same applies to a full integral cut of type \((d,p)\) under [R-0153](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/integral_exceptional_cut.md). With strict length \(n=ab/(4p)-p\), equation (2) becomes \(R=n+2p-2\).

For a line-ruled first carrier of degree \(4r\), use the incidence sheets in [the interpolation proof](../scrolls/ruled-thick.md). Then \(p=r\), \(m_i=b\), and \(S_i\le5+2(r-2)=2r+1\) by the Plücker contact estimate as \(r\ge2\). In particular
\[
 b+r-2\le R\le b+2r.                                               \tag{3}
\]
The same graph-height argument used for the contact bound proves that the \(r\) factors account for the whole equation. Each is a formal factor and their product has order \(r\), which is the multiplicity of the carrier. This applies also when several first directions coincide. The stronger mate-order and vertical conclusions of the other notes are unnecessary here.

## Consequences for a construction by the marked-plane potential

Conditional on the identification and exact pole order of the proposed theorem, the critical degree is \(\sigma=a+b-4\) and the odd order at a general double root is \(2(\sigma-R)+1\). Thus (2) gives the exact odd order
\[
 2\big(a+b-p-2-\max_i m_i\big)+1 .
\]
With irreducible initial form and \(3p\le a\le4p\), this is positive since \(ab/(4p)\le b\) and \(a-p-2\ge0\). Every such candidate therefore has a **regular** trace-free potential. With a line-ruled first carrier, (3) gives odd order at least \(4r-7\), also positive. With distinct ruling directions the exact order is \(6r-3\).

This confines a search, in these unbounded sectors, to the projective space of regular trace-free sections with the indicated linear vanishing conditions. In the setup of the proposed theorem, the full regular space has dimension \(3\binom{\sigma+2}{3}\) for \(\sigma\ge1\), by the incidence divisor sequence. For a fixed integral \(F\), first impose the linear annihilation condition \(F(\partial_h)U=0\). For each surviving nonzero \(U\), test injectivity of
\[
 S_b/F S_{b-a}\longrightarrow k(\widehat Z),\qquad
 [G]\longmapsto G(\partial_h)U,
\]
where negative graded pieces vanish and \(\widehat Z\) denotes the incidence with affine hyperplane coordinates. Only a finite-dimensional span of functions occurs. A nonzero kernel class is automatically coprime to \(F\) by irreducibility, and thus gives actual equations by the proposed theorem. Conversely a sole-support pair supplies a nonzero such class. The search can equivalently use maximal minors as equations in \(U\). The reduction is not a proof of a rank drop on any particular carrier. For the known line scrolls one can also exclude candidates of mate order \(<r\) or without a common vertical component by the separate tests.
