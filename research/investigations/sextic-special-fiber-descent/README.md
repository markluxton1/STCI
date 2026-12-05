# Special sextic fibers: conductor bounds and limits of the pencil argument

Provisional continuation of the sextic frontier, after [the degree-nine gcd exclusion](../../arguments/carriers/sextic_degree_nine_gcd.md). These are working proof routes, not accepted Result entries. The branch does not close the characteristic-zero singleton problem and does not resume genus-by-genus research.

## Scope and proof dependencies

In the gcd-degree-ten sector with globally Du Val general member, the working profiles have eight moving primitive \(A_8\) points and a fixed type-two \(A_8\), together with six fixed \(A_2\)'s (rank 84), or four fixed \(A_2\)'s and one \(A_5\) (rank 85). The reduced symbol map on the mark has degree eight. For a nonnormal special sextic with normalized sectional genus \(g\), write \(B\) for the conductor divisor on the normalization. The actual sole supported mate gives \(9C\sim 6H\); using \(K=2H-B\) gives
\[
 B\cdot C=(40-4g)/3 .
\]
This uses generic regularity along \(C\), and the normalized marked lift, not arbitrary lifts over a nonnormal support. See the existing [pencil](../../arguments/carriers/sextic_pencil_ramification.md) and [normalization adjunction](../../arguments/carriers/normalization_sectional_genus_adjunction.md) routes.

## Conductor bound from a reduced comparison slice

If \(R\) is a reduced Gorenstein surface and its finite normalization \(R'\) is maximal Cohen–Macaulay over \(R\), let \(x\) be a nonzerodivisor that cuts a reduced curve and along whose generic points normalization is an isomorphism. In the exact sequence for multiplication by \(x\) on \(R\), applying \(\operatorname{Hom}_R(R',-)\) gives surjectivity to \(\operatorname{Hom}_{R/x}(R'/xR',R/x)\) since \(\operatorname{Ext}^1_R(R',R)=0\). The intermediate ring \(R'/xR'\) is Cohen–Macaulay of dimension one and generically reduced, hence reduced; it lies between the reduced curve ring and its full normalization. Evaluating at \(1\) shows that the full curve conductor is contained in the image of the surface conductor. A full curve conductor element with exact conductor orders on each branch lifts. Its divisor upstairs contains the surface conductor, so the intersection with the lifted marked curves is bounded by the sum of the full curve conductor orders. This does not assume that normalizing commutes with cutting.

At a clean point write \(H=uA(t,u,v)+v^m\), mate \(u\), and let \(e=\operatorname{ord}_t A(t,0,0)\). Compare to \(u q=v^m,\ q=-A\), then use the degree-\(m\) cover \(u=x^m,\ v=xy,\ q=y^m\), étale off its vertex. The cover has reduced slice \(x=0\) given by \(y^m+t^e=0\) up to a unit. Its branch conductor exponents sum to \((m-1)(e-1)+\gcd(m,e)-1\). The projection formula for the lift of the mark divides this by \(m\): the cyclic comparison is étale along the generic marked curve, and the upstairs conductor is the pullback in codimension one. This bounds \((B\cdot C)_p\).

For the fixed \(A_2/A_5\) chart put \(d=1,2\), \(M=(t^d+v)u-v^3\) and \(H=u^3+AM\). A partial model of the comparison cover \(M=x^9,\ v=xy\) has \(z=u/x^3\) and equations
\[
 z^3+A(t,x^3z,xy)=0,\qquad y^3-(t^d+xy)z+x^6=0 .
\]
The slice \(x=0\) is finite free over the \(t\)-axis (two monic equations), reduced because its fraction fields are given by \(y^9=-t^{3d}A(t,0,0)\), with \(z=y^3/t^d\). This is a reduced surface complete intersection, with no vertical surface component and étale comparison off the distinguished axis; at its generic points on the mark it agrees with the smooth cyclic cover. The slice dualizing generator \(dt/(9y^2z^2)\) gives total conductor exponent \(6d+8e-9+\gcd(9,3d+e)\), by summing normalized valuations. The bound for \((B\cdot C)_p\) is this number divided by nine. These comparisons work without assuming that \(3C\) is Cartier on the normalization.

## Fixed type-two \(A_8\): a quadratic argument instead

In completed coordinates \(F=UV+t^9\), \(v=V-t^2\), and \(H=h+AF\), take \(h\) so \(V^2h=v^9\pmod F\). In this chart \(H_U|_C\) has order \(e+2\), where \(e\) is the reduced first-symbol multiplicity, not the raw order of \(A\). Weierstrass preparation in \(U\) writes \(H\) up to a unit as \(w_0^2-\Delta(t,v)\). Write \(\Delta=\beta^2D\) with \(D\) squarefree. The normalization adds \(w=w_0/\beta\), and its conductor ideal is \(\beta\) times the normalized ring (compare the two free bases). Hence \(b=(B\cdot C)_p=\operatorname{ord}_t \beta(t,0)\).

Write \(F=P+Vw_0\). Its norm is \(\eta v^9\) for a unit \(\eta\) because it cuts exactly \(9C\), and only the marked sheet contributes generically over the axis. Put \(Q=P/\sqrt\eta\). Then \(Q^2-v^9=(V\beta)^2D/\eta\); \(Q\) and \(V\beta\) have no common prime since \(v\) divides neither \(V\) nor \(\beta\). Differentiating in \(t\) gives \(V\beta\mid Q_t\). Since \(Q(t,0)\) has order \(e+4\), this gives \(b\le e+1\). On each prime factor of \(\beta\), the identity \(Q^2=v^9\) forces \(\operatorname{ord}(v)\) even in the normalization of that plane branch. Thus \(b\) is even. More generally an actual quadratic norm with support \(\prod f_i^{m_i}\) forces \(\sum m_i\operatorname{ord}(f_i)\) even on each conductor branch avoiding those factors; this is an incidence constraint, not an additive moment relation.

If \(b=e+1\) then \(D(t,0)\) has order two. Parametric splitting gives the normalized ring \(xy=v^r\); the two lifts of \(v=0\) are its coordinate branches. The class of the marked branch has order \(r\), so \(r\mid9\) and \(F\) has order \(9/r\) on the opposite branch. The same order from the original norm presentation is \(e+4\), forcing \(r=1,e=5\) for \(1\le e\le8\). In particular the normalization is smooth there.

The \(e=5,b=6\) bound is sharp in a formal germ. Substitute \(v=z^2\) in \(S=z^9 T_9(t/(cz))\), \(R=z^8 U_8(t/(cz))\); both polynomials are even in \(z\). Set \(c=i/\cos(k\pi/9)\), \(1\le k\le8\), so \(V\mid R\). Use \(S^2-v^9=(t^2/c^2-v)R^2\), and choose \(P=\pm iS\) so that \(P|_{V=0}=t^9\). With \(a=(P-t^9)/V,\ \Delta=(P^2+v^9)/V^2\), take \(H=-[(U-a)^2-\Delta]\). On \(H\), the mate \(F=P+V(U-a)\) has norm \(-v^9\); on \(F\), \(V^2H=v^9\). The half-difference of the two \(U\)-roots along \(v=0\) has order seven, giving \(e=5\); \(\beta=R/V\) has order six and the residual branch equation is linear in \(v\). This is not a construction of a global sextic.

## Global use and stopping point

The resulting maxima for \(9B\cdot C\) at the fixed \(A_8\) value (ordered by \(e=1,\ldots,8\)) are \(60,72,56,66,78,68,60,72\) in rank 84 and \(66,78,68,78,90,74,66,72\) in rank 85. Compute by distributing the remaining degree \(8-e\) among clean points and available fixed points, adding \(9b\); for the clean baseline at degree \(j>0\), one collision has the largest upper bound \(8(j-1)+\gcd(9,j)-1\). Away from the fixed \(A_8\) the maxima are 68 and 74 respectively. Genus four in rank 84 needs 72 and so must lie over the fixed \(A_8\) with \(e=2,5,8\). These are numerical admissibility tests, not realizations.

A general global projection of a sextic has six sheets, and the local quadratic piece does not control the norms from the other four sheets. The branchwise parity is therefore not a global pencil relation. The separate rank-85 Hodge route also needs new geometric input: constant periods, finite monodromy with no fixed vectors and an upper extension \(\mathcal O(1)^{10}\) are compatible abstractly on the two-punctured projective line (take sign monodromy on a constant positive definite Hodge lattice). Neither observation closes the degree-ten sector. The local bounds are worth preserving as reusable methods, not as a reason to continue the next genus.

## Review boundary

Independently reconstruct projection formula and comparison-cover conductor transfer, verify local normal-form and residue hypotheses on actual pencils, and replay the finite budget. The separate low-genus classification and canonical graph/Hodge computations are not adopted as accepted by this packet. They require their own complete proof and source reconciliation if they are to be used.
