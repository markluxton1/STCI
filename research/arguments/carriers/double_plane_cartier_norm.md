# Double-plane Cartier norm tests

**Reviewed norm lemma (R-0128), extracted from the frontier proof.** This local argument is independent of the sextic degree and concerns actual Cartier multiples on a normal double-plane hypersurface germ. The [degree-nine double-plane analysis](sextic_degree_nine_double_planes.md) and [odd-Cartier negative-index budget](odd_cartier_double_plane_budget.md) use it. The norm lemma is accepted in its stated scope; the separate odd-Cartier negative-index estimates remain deferred.

## A local double-plane Cartier test

Over \(\mathbf C\), write a completed normal rank-one-Hessian germ as
\(x^2=g(t,y)\), with squarefree \(g\), via the splitting lemma.
The projection of a smooth marked curve is immersive: its tangent
lies in \(x=0\). Straighten its projected equation to \(y=0\);
on the curve write \(x=a(t)\). If \(a=0\), the projected branch
is in the discriminant and \(y\) cuts \(2C\). At a singular point
\(C\) is not Cartier by embedding dimension, so its index is
exactly two. Otherwise \(y=0\) has two distinguished, different
lifts generically. If \(h=P+xQ\) cuts \(mC\), its norm is, after
rescaling \(h\) by the square root of a base unit,
\[
                      P^2-gQ^2=y^m .
\]
Consequently, for odd \(m\), **every normalized discriminant
branch meets the projected marked curve with even order**.
Reduce along that branch and compare orders in \(P^2=y^m\).
This is stronger than parity of the total order, which already
holds because \(g(t,0)=a(t)^2\).

For \(m=2k\), eligible signs on each discriminant branch are
\(P/y^k=\pm1\). If the signs agree, then the mark already admits
\(kC\) as Cartier. In fact \(P\pm y^k\) are coprime in the base:
a common prime would divide \(y\), but \(y\nmid P\) because the
divisor includes only one lift of \(y=0\). Thus the factorization
\((P-y^k)(P+y^k)=gQ^2\), with all of squarefree \(g\) in one
factor, gives \(P\pm y^k=2R^2,2gS^2\), in a suitable order
(absorbing units and possible signs). Then \(P=R^2+gS^2\) and
\(Q=\pm2RS\), so \(h\) is a square. The argument applies
automatically if \(g\) is irreducible. In particular a
nonramified mark at a rank-one point with irreducible
discriminant cannot be the source of an even local Cartier index
on the normal quintic. These statements about indices pass
from completion to the original local ring by faithful flatness
on the corresponding rank-one reflexive module.

The branchwise odd-index obstruction extends to a weighted
arrangement: each discriminant branch must see an even
\(\sum_i n_i I_i\), where \(I_i\) is the order of the projected
branch's equation on its normalization and projected coincident
branches are counted with their pushed-forward weights. This
formula assumes no projected support component lies in the
discriminant; the norm has precisely those projected weights.
For the two equal odd balanced weights, only discriminant
branches seeing *different* parities can obstruct. A smooth
discriminant branch transverse to the shared tangent sees both
orders one and provides no obstruction. Thus this test does not
recover centered trace or rule out the balanced pair in general.

## Actual socle ratio in the norm equation

For the remaining rank-one double plane in the singleton,
the norm also directly expresses the top socle. After
straightening \(C\) to \(y=0,\ x=a(t)\), write a normalized
mate \(h=P+xQ\) with norm \(y^9\).
Let \(A=\operatorname{ord}_t(a)\), \(B=\operatorname{ord}_t(g_y(t,0))\)
and \(L=\operatorname{ord}_t(Q(t,0))\), allowing \(B=\infty\).
The first symbol is \(s=\min(A,B)\). On the generic smooth
transverse germ, \(y^9/h=h^\iota\), whose value on the marked
curve is \(-2aQ\). If \(B<A\), the quotient of the \(x-a\)
first class by the \(y\) first class is \(g_y/(2a)\);
otherwise \(y\) itself generates the saturated quotient.
The power–socle identity therefore gives
\[
                 2T=A+L+9\min(0,B-A)-s.
\]
This is an exact reformulation of the marked invariant in a
rank-two norm equation; it is not yet a bound on \(L\).
The branchwise parity condition alone does not bound \(T\).
