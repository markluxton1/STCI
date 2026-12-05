# Two provisional global reductions for the degree-ten sextic pencil

This note preserves deductions and conditions, not an acceptance decision. Work over \(\mathbf C\) in the two globally Du Val degree-ten profiles of the [companion conductor note](README.md). Keep the two routes below separate.

## Low genus via a finite \(A_2\) comparison

The local argument needs **actual \(3C\) Cartier at the charged contacts on the normalized special fiber**, not numerical divisibility or Cartierness of uncharged fixed points. The existing normalization, [conic-bundle](../../arguments/carriers/sextic_conic_bundle_marked_indices.md) and [adjoint-plane](../../arguments/carriers/sextic_adjoint_plane_marked_indices.md) results address parts of that hypothesis. The missing scope in the currently reviewed double-plane and other genus-three lanes must not be supplied by appeal to this note. Under the Cartier hypothesis, if \(M\) is the actual mate, write \(M=w^3\) (absorbing a local unit); put \(q=v^3/w\). The transverse coordinate \(v\) has generic order one along the mark, so \(q\) is regular by normality. The map to \(T=\{v^3=wq\}\) is finite whenever \(k=\operatorname{ord}(q|_C)\) is positive and finite: the three generators cut a primary ideal in the completed local ring. It has degree \(k\), since the inverse axis has only the marked branch with transverse index one.

Let \(R\) be the effective ramification divisor of this map and \(B\) the normalization conductor. Compare the two canonical residues \(dv\wedge dq/q\) and \(dv\wedge dt/H_u\), where \(H\) cuts out the special member in the local ambient coordinates. Their ratio cuts the Cartier sum \(B+R\), not necessarily either divisor separately. Its restriction to the mark has order \(\operatorname{ord}(H_u|_C)-1\), by the simple pole of the logarithmic derivative of \(q|_C\). The local degree and charge are:
\[
\begin{array}{c|cc}
 & k & (B+R)\cdot C\\
\text{clean}&e/3&e-1\\
\text{fixed }A_2,A_5\ (d=1,2)&d+e/3&d+e-1\\
\text{fixed type-two }A_8&(e+4)/3&e+1 .
\end{array}
\]
For the last row, the identity \(V^2h-v^9=F(t^9-UV-9t^7V)\) makes the reduced symbol order the order of \(A-7t^5\) on the mark, and \(H_U\) has that order plus two. See the local equations in the companion note.

For use in extending this comparison, let \(Z\) be the numerical correction of the strict mark on the minimal resolution, and set \(\delta_p=Z\cdot C'+K_{\widetilde X}\cdot Z\). Taking the residue along \(C'\) of the pullback of \((dv\wedge dq/q)/v\) gives
\[
R\cdot C=\delta_p+k/3-1.
\]
Indeed its divisor downstairs is \(R-C-\frac13\operatorname{div}(q)\); the local residue upstairs has order \(-1\) on the marked line. Numerical pullback and the relative canonical correction give the displayed identity. This step must use the Weil intersections, not assume that the normalization is Gorenstein.

Sum the \(B+R\) charge only over points with positive reduced-symbol multiplicity in this fiber. The conductor is supported along the mark only at these points, since unhit fixed points are normal ADE and noncolliding clean points are smooth. An unhit fixed point need not have zero ramification charge for a comparison map; it is not part of this sum. The sum is at most ten, distributing total degree at most eight in one symbol fiber. Thus whenever the Cartier hypothesis holds, normalized genera one and two cannot occur (required conductor is 12 and \(32/3\)). The rank-84 genus-three case is also excluded under that hypothesis: without \(A_5\) total charge is at most nine, against \(28/3\). For rank 85 and genus three, only charge-ten combinations survive the first estimate: fixed \(A_8\) of degree 2 plus fixed \(A_5\) of degree 6; fixed \(A_8\) of degree 2 plus fixed \(A_5,A_2\) both of degree 3; or fixed \(A_8\) of degree 5 plus fixed \(A_5\) of degree 3. The required ramification sum over the charged points is \(2/3\). A proposed refinement excludes these using the minimal numerical correction and comparing the actual mate upstairs at the marked \(-3\) quotient. It needs separate checking of the marked-resolution equality cases, the finite comparison, and the lift of the root; the charge bound alone does not settle rank 85 in genus three.

## A distinct canonical-graph/Hodge route in rank 85

The incidence threefold is \(aF+bG=0\) in \(\mathbf P^3\times\mathbf P^1\); away from \(C\) it is the graph of the pencil map. At a primitive marking, after a total-space coordinate change its local model is \(uz+v^9=0\) times the free marked parameter. At a fixed marked \(A_{r-1}\) write \(F=UV+t^r\), \(C=(U,V)=(-t^{r-c},t^c)\), with the mate \(h=(V-t^c)^9/V^k\bmod F,\ k=9c/r\). Replace negative \(V\) powers by \(UV=-t^r\). After unit changes the incidence equation near the exceptional value is \(h+zF\) with positive weights \((r-c,c,1,(9-k)c-r)\) and degree \((9-k)c\). The weights sum to the degree plus one. The proposed canonicality proof uses the crepant weighted blowup, with punctured charts canonical by the generic primitive or fixed ADE description. Check the quotient charts, including absence of codimension-one branching in the chart cover, and the non-exceptional-value charts before using this globally. If canonicality holds, hypersurface adjunction and pushforward from a resolution give \(f_*\omega_{\widetilde{\mathcal X}/\mathbf P^1}\simeq \mathcal O(1)^{10}\).

Over the equisingular open, the rank-85 root lattice and \(H\) span \(H^{1,1}\) of the resolved sextic. The positive definite integral complement has rank twenty, finite monodromy, and zero period derivative by transversality. The invariant cycle theorem and rationality of the resolved total graph give no invariant class on this complement; in particular at least two punctures must have nonidentity transcendental monodromy. This is not an impossibility proof. Constant periods, finite monodromy with no fixed class and an upper Hodge extension of degree \(+1\) per summand are compatible: sign monodromy about two punctures has upper-extension residues \(-1/2,-1/2\). An actual geometric restriction on local monodromy or an equally applicable marked Torelli result is missing. Do not continue by classifying sectional genera without a new global mechanism.
