# Prescribing transverse traces in the exceptional tower

Over an algebraically closed field of characteristic zero take \(e=3v+2\), \(v\ge2\). Use \(X=\operatorname{Bl}_C\mathbf P^3\),
\(H\) the hyperplane pullback, \(E\) the exceptional product, \(Q'=2H-E\),
\(E|_E=(7,-1)\) and \(M=4eH-eE\). On \(Q'\) the curve \(C\) is the graph
\(y=x^3\) of type \((3,1)\). Write \(U\) for \(2e\) reduced marks on \(C\),
and \(Y_j\) for compatible curvilinear jets of length \(j\) transverse to
\(C\) at each mark. We construct two different splitting types even for
proper ambient pairs through \(J=1+\lfloor e/7\rfloor\) layers.
This does not prescribe the entire base scheme on \(Q'\).

## Fixed lifts and varying extensions

The [next-trace theorem](../../results/marked_tower_interpolation.md#fixed-lift-proof)
requires \(\mathcal O_D(e,-e)=1\). For \(e<7i\le2e\) it fixes the
**embedded** \(D_i\) and assumes an unmarked extension exists. After
the indicated rescaling, differences of next traces are the evaluations
of binary forms of degree \(2e-6i\) on \(U\). Codimension \(6i-1\)
belongs to one affine translate. If the earlier lifts vary, neither
the domain admitting extension nor the set of offsets modulo that
difference space is determined. One cannot assign the same codimension
to their union.

The [separate finite realization](../equations/exceptional_tower_degree.md#realizing-a-given-finite-tower)
starts with a **given** tower on \(nE\), \(1\le n\le v+1\), for a smooth
integral \(D\) transverse to the diagonal. It allows both forms to be
chosen afresh. It supplies no tower, family of choices or fixed residual.
At the other extreme [R-0153](../../results/integral_exceptional_cut.md)
requires an integral whole scheme cut for a sole pair with both orders
at least two. In type \((4e,4e)\) the requisite depth is \(3e\) and the
result gives \(\mathcal O_D(-4e,4e)=1\), insufficient for the next-trace
hypothesis. See the [spectral-root framework](../../frameworks/spectral-roots/index.md#available-mathematics-and-controls)
for the distinct provisional terminal obstruction.

## An explicit rational witness

Set \(h=e-1=3v+1\) and

\[
R(y)=\frac{h-v+v y^h}{h y^v}.
\]

This has degree \(h\). The condition \((R(y),y)\in C\) is, with \(t=y^h\),

\[
(h-v+vt)^3-h^3t=0.
\]

It has the root 1 and discriminant \(v^3(3v+1)^6(9v+4)\ne0\). All roots are nonzero. Thus the graph meets \(C\) transversely at \(3h\) distinct finite points. We omit the intersection at infinity. Take the \(h\) points over \(t=1\) as the first group and any \(e+1\) of the remaining points as the second. Their union is \(U\). The derivative \(R'(y)\) vanishes at every mark of the first group.

Use the graph tangents everywhere in one configuration. In the other
keep them at the first \(h\) marks and choose transverse tangents different
from the graph at all remaining marks. Each configuration extends to
any finite length on the smooth quadric.

A curve of type \((1,l)\) through either tangent scheme meets the graph
with multiplicity at least \(2h+e+1=3e-1\) unless it contains the graph.
For \(l<2e\) the intersection number \(l+h\) is smaller. Hence the graph
is forced. In the second configuration the remaining \(l-h\le e\)
fibers cannot provide the \(e+1\) missing tangent conditions at distinct
ruling images. In the first configuration the graph itself suffices.
By the [splitting test](ruling_tangent_tests.md) the minimal indices
are therefore \(e-1\) and \(2e\) respectively.

## The same torsion-compatible direction curve

Identify \(E\) with \(\mathbf P^1_x\times\mathbf P^1_z\) so \(S_Q\) is the diagonal. Partition the \(2e\) distinct \(x\)-values into two sets of size \(e\) with squarefree binary forms \(P,T\) as equations. Take

\[
D:\quad P(x)T(z)-\lambda T(x)P(z)=0
\]

for general \(\lambda\ne0,1\). Its restriction to the diagonal cuts \(U\). The pencil has only simple base points, at the two grids of matching roots, with independent local linear parts. Bertini and connectedness give smoothness and integrality. The two maps \(P/T\) agree up to scaling on \(D\), so \(\mathcal O_D(e,-e)\) is trivial, stronger than the required \(4e\) relation.

For the grid criterion see [Artebani–Laface–Pirola, Proposition 2.4](https://arxiv.org/abs/1502.00298).

## Prescribing the early traces

Let \(D\) be any smooth \((e,e)\) divisor meeting the diagonal in \(U\).
Write \(D_j\subset jE\) for an effective Cartier lift with \(D_1=D\).
We require \(D_j\cap Q'=Y_j\).

Let \(J=1+\lfloor e/7\rfloor\). One may prescribe the traces \(Y_j\) through \(J\). Indeed for the extension from \(j\) to \(j+1\), \(1\le j<J\), the line bundle defining the Cartier divisor extends since \(H^2(E,\mathcal O(-7j,j))=0\). A defining section lifts by \(H^1(E,\mathcal O(e-7j,e+j))=0\). On \(Q'\) the difference from the requested next trace is one scalar at each mark, since the traces are transverse curvilinear jets. To prescribe them we allow the extending line bundle to vary.

The differences of local equation lifts modulo units form the sheaf \(B_j=\mathcal O_D(e-7j,e+j)\), by changing a local equation by \(t^j\) times a function modulo its reduction. Global sections act on embedded lifts by these changes, since agreement modulo the reduced equation is precisely agreement up to units at this order. The exact sequence restricting \(B_j\) to \(U\) is onto on sections since by adjunction

\[
H^1(B_j(-U))^*=H^0(\mathcal O_D(7j-1,-j-1))=0.
\]

For the last equality restrict from \(E\). There are no ambient sections and \(H^1(E,\mathcal O(7j-1-e,-j-1-e))=0\) since both entries are negative. This supplies the required correction, preserving earlier traces.

## Realizing both surfaces

On \(JC\subset Q'\) the ideal of \(Y_J\) is invertible by transversality.
Twist by \(L=(e,3e)\). Its layers on \(C\) have degrees \(8e-6j\) for
\(0\le j<J\), so two coprime degree-\(8e\) multipliers lift to sections
generating it. Lift those sections to \(Q'\) using
\(L-JC=(e-3J,3e-J)\), globally generated with vanishing first cohomology.
Changing the second lift by a multiple of the equation of \(JC\) avoids
every component of the first, which does not contain \(C\). Denote the
two residuals by \(A,B\). Their intersection on \(JC\) is exactly \(Y_J\).

On \(E\) multiply the equation of \(D\) by the same two multipliers.
The resulting sections agree with \(A,B\) on the diagonal after choosing
compatible frames. Lift these sections on \(Q'\cup E\) by
\(H^1(X,M-E-Q')=H^1(\mathbf P^3,I_C^e(4e-2))=0\) from the
[quadric flag](../equations/global_equation_jets.md).
The resulting equations are proper since their residuals on \(Q'\) are
coprime and neither contains the quadric.

Finally correct each global surface at step \(j\). Its error on \(D_{j+1}\) lies in \(\mathcal O_D(9e-7j,e+j)\) and vanishes on \(U\) by the prescribed quadric trace. Divide by the quadric direction, leaving \(\mathcal O_D(9e-7j-1,e+j-1)\). This lifts to \(E\) by \(H^1(\mathcal O_E(8e-7j-1,j-1))=0\). Add \(Q\) times a form of degree \(4e-2\) and order at least \(e+j-1\) realizing the [required symbol](../normal-geometry/diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations). This is possible since \(4e-2\ge3(e+j-1)+2\). It fixes the entire residual on \(Q'\) and all previous layers. The two multipliers on \(E\) have no common zero, so Nakayama inside \(jE\) gives equality of their common scheme with \(D_j\) at every achieved level.

## Why the terminal step remains open

A tempting construction at length \(3e\) uses \(e-1\) lines \(x=x_j\)
and the graph \(y=f(x)\) of degree \(3e\). Their union has class
\((4e-1,1)\), not \((e,3e)\). Reversing the graph restores the class but
then each line meets the graph in length \(3e\). One scalar per line
cannot justify gluing prescribed sections across those intersections.
Neither splitting outcome has thereby been proved for terminal pencils.
The two examples have the same marks and \(D\), but different first jets.
They do not compare prolongations over a fixed earlier lift.
