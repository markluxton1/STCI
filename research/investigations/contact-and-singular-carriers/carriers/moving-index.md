# What the moving exceptional fibers do to the normalized root

**Provisional deduction.** This is conditional on an actual sole-support pair satisfying [R-0153](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/integral_exceptional_cut.md) in characteristic zero. It explains precisely why the global period test at the end of [root descent](../scrolls/root-descent.md) alone cannot exclude the general larger carrier. The argument also works with one branch, although our interest is in the fully thick case.

Write \(a\le b\) for the degrees of \(F,G\), \(e\ge2\) for the common transverse order, and \(D\) for the integral full exceptional cut of class \((d,e)\). Let
\[
 n=ab/(4e)-e,\qquad m=n+e=ab/(4e),\qquad g=\gcd(b,4e).
\]
Here \(n>1\) by \(a,b\ge3e\). On the blowup of the smooth quartic, the two strict equations restrict on the exceptional product to the equation of \(D\) times two base multipliers of positive degrees \(4a-7e-d,4b-7e-d\), with no common zero. Their strict intersection has local ideal \((h,u^n)\), with \(u\) the exceptional equation and \(h\) either strict equation whose multiplier is a unit.

Replace \(G\) by a general \(G'=G+PF\), \(P\) homogeneous of degree \(b-a\). This preserves the ideal, and the exceptional multiplier of \(G'\) has simple zeros over which \(D\to C\) is étale. Indeed the linear system spanned by the two types of term on the base is basepoint free, and the general member can be rescaled to this form. The branch map is generically étale by integrality and characteristic zero. The new multiplier retains its degree and has no common zero with the smaller multiplier. Off \(C\), the same system on three-space is basepoint free. Thus the general replacement is smooth there by Bertini. It is integral by the factor argument in [root descent](../scrolls/root-descent.md).

Write \(Y\) for the larger strict surface. Over any multiplier zero, let \(L\simeq\mathbf P^1\) be the exceptional fiber. On \(Y\), \(E=D+\sum L\) as a Weil divisor, with the sum over the simple zeros. Away from these fibers and from the finitely many singularities of \(D\), the cut in \(E\) is smooth, hence so is \(Y\) there. The same holds on \(L\setminus D\). Normality of the integral hypersurface \(Y\) follows from regularity in codimension one. Its map to the normalization \(S\) of \(V(G')\) contracts precisely those vertical lines. Indeed it factors by normality, has connected fibers by proper birationality over a normal target, and is an isomorphism where the fibers are finite. Each line goes to a single point. Let \(\Gamma\) be the image of \(D\).

## The local class determined by an ordinary moving fiber

At each of the \(e\) distinct points of \(D\cap L\), take \(u\) and the strict equation \(h\) of \(F\) as two local coordinates of the smooth threefold. Then the equation of \(Y\) after division by a unit is \(h v=u^n\), where \(v\) gives a third coordinate. This follows from the local ideal equality above, because the coefficient of \(h\) reduces on \(E\) to the quotient of the two multipliers, with a simple zero in a parameter along \(D\). In these coordinates \(D=(h,u)\), \(L=(v,u)\). Thus \(D+L\) is Cartier locally, and the local index of \(D\) here is exactly \(n\). One elementary check uses the completed cover \(h=z^n,v=w^n,u=zw\). If \(kD\) is principal, its pullback is \(k(z=0)\), so its equation is a unit times \(z^k\). Invariance under \((z,w)\mapsto(\zeta z,\zeta^{-1} w)\) on the generic point, followed by evaluating the unit at the origin, implies \(n\mid k\). Conversely \(h\) gives \(nD\).

On \(S\) the original equation \(F\) cuts precisely \(m\Gamma\). Its divisor on \(Y\) near \(L\) is
\[
 nD+e(D+L)=mD+eL.
\]
Consequently the rational Cartier pullback of \(\Gamma\) near \(L\) is \(D+(e/m)L\). If \(k\Gamma\) is Cartier at the image of \(L\), then \(ke/m\) must be integral and the class at each of the above singular points of \(Y\) forces
\[
 n\mid k-ke/m=kn/m.
\]
It follows that \(m\mid k\). The converse follows from \(F\) itself. In particular
\[
 \boxed{\operatorname{index}_{S,\,\pi(L)}\Gamma=m.}
\]
This conclusion uses one ordinary moving fiber and no global classification of the normalization or its singularities.

Thus the normalized divisor class \(\Delta=(b/g)[\Gamma]-(4e/g)[H]\) on the larger carrier has local class of exact order
\[
 m/\gcd(m,b/g)=a g/(4e).
\]
Indeed \(4e/g\) divides \(a\), so \(b/g\mid m\). Globally the same order suffices since \(m\Gamma\sim aH\). The normalization is smooth off the inverse curve's image in the original carrier, so there is no off-curve conductor there. The moving fiber already accounts for the **entire** normalized period demanded by the other equation. Torsion of the global class therefore records the same phenomenon as the moving singularities on this carrier. Counting the two as independent obstructions would overstate the constraint.

## Intersection matrix check

The exceptional graph over the contracted point consists of the strict transform of \(L\), of square \(-e-1\), joined to \(e\) disjoint chains of \(n-1\) curves of square \(-2\). Indeed at \(hv=u^n\) the minimal resolution gives that chain joining the strict transforms of \(D,L\), with each curve appearing with multiplicity one in the divisor of \(u\). This can also be obtained successively by blowing up the origins. The two outer charts are smooth and the central chart has equation \(h'v'=u^{n-2}\), giving the chain recursively. For \(n=2\) the exceptional is a single smooth conic, and for \(n=3\) the two new curves meet in a smooth point. The divisor of \(u\) has reduced total transform in these charts, so intersection against each exceptional curve gives its square \(-2\). Intersecting the total transform of \(E\) with the strict transform of \(L\) now gives its square plus \(e\), equal to \(-1\) on the original exceptional fiber. The absolute determinant is \(n^{e-1}(n+e)\) by the chain determinant formula and one Schur complement.

This is a local calculation. Singularities unrelated to these fibers may persist over singular points of \(D\). The moving resolution chains are the same ones contributing to the global Hodge bound. This calculation supplies no such lower bound for a fixed smaller strict carrier whose multiplier zeros need not be simple or whose singularities may be nonisolated.
