# Quadric collisions and endpoint controls for translated quartics

Scope: algebraically closed characteristic-zero field. This note records comparison families and local lemmas, not a classification of complete intersections supported on one quartic. Existing inputs include [endpoint arrangement postulation](../../results/arrangement_strata_and_orders.md), [fixed-carrier partial collisions](fixed_carrier_chow_arrangements.md), and the [balanced conormal bundle](../../results/quartic_conormal_characteristic_jump.md). In particular, the existence of a characteristic-zero proper partial collision of quartic pairs is already recorded in the fixed-carrier account. The new comparison uses the normal direction of the ribbon, independent collisions of distinct carrier quadrics, and a conductor calculation on the shared doubled quadric.

## 1. Two endpoint charts and the relative pencil

Use coordinates [z:x:y:w] and write
\[
C_{U,V}=[1:t:Ut^3:Vt^4],\qquad
\kappa=V/U,\quad q=1/\kappa.
\]
Its supporting quadric is \(Q_\kappa=(zw-\kappa xy=0)\). Near \(p_0\) the flag chart of the coordinate point and tangent coordinate line blow-ups is
\[
 t=x/z,\qquad Y=y/x,\qquad S=w/y.
\]
On the curve it reads \(Y=Ut^2,\ S=\kappa t,\ w/z=tYS\). At \(p_\infty\), reverse coordinates, use \(t'=y/w\), and replace \((U,V)\) by
\[
 (\widehat U,\widehat V)=(V^2/U^3,V^3/U^4)=(\kappa^2/U,\kappa^3/U).
\]
In particular the same \(\kappa\) is read from either flag. For an arc pair coalescing at a finite nonzero mark, take the first nonzero relative displacement at its actual order in the base parameter, writing \(\alpha=\Delta U/U,\ \gamma=\Delta\kappa/\kappa\) for its leading coefficients. The two flag readings are \((\alpha,\gamma)\) and \((2\gamma-\alpha,\gamma)\). This comes from differentiating the exact expressions, not comparing two independently selected tangent directions.

The [flag normal bundle and exceptional budget](../normal-geometry/exceptional_jet_and_flag_comparison.md#what-the-coordinate-flags-change) give the corresponding change of normal coordinates.

In the [deformation-to-the-normal-cone construction](https://stacks.math.columbia.edu/tag/0FBG), the center is in the total family. Blowing up the doubled quadric itself is trivial, since its ideal is invertible. Instead resolve the pencil \([zw:xy]\) by its base blow-up. Its nonzero finite smooth quadric fibers are isomorphic to the original quadrics (on each the base ideal is Cartier) and have trivial normal bundle. The family modification at \((\kappa_0,h=0)\) is locally obtained by pullback of the base blow-up; the exceptional component is \(Q_{\kappa_0}\times\mathbf P^1\) and the finite chart reads \((\kappa-\kappa_0)/h\). It separates different first speeds even at the endpoints on the resolved model. Equal speeds require looking at the first higher order where the sections differ. The original \(Q\)-normal filtration of a double ribbon distinguishes a ribbon on \(Q\), for which \(q-q_0\) kills it, from a transverse ribbon, for which \(q-q_0\) generates its generic nilradical. The pencil speed does not determine the entire endpoint gluing.

## 2. Collision length at an endpoint

On \(z=1\) two branches have differences
\[
 (\Delta U\,t^3,\Delta V\,t^4);
\]
at \(p_\infty\) use the reversed coefficients above. Thus contact at an endpoint has length three when its cubic coefficients differ, and four when those coefficients agree but the quartic coefficients differ. A quadric merger with distinct \(U\)'s has length three at both ends on the common quadric, since \(\widehat U=\kappa^2/U\).

Here is the stronger flat-family statement. Work over \(B=k[[h,t]]\) and assume the two branches agree at \(h=0\). Subtract the first branch, then the total union ring is the evaluation image
\[
B\oplus J,\qquad J=(\Delta U\,t^3,\Delta V\,t^4)\subset B,
\]
where the second summand maps into the second branch and its product is ordinary ideal multiplication. This ring is flat over \(k[[h]]\) since it is torsion free there. If the leading cubic displacement is nonzero at the first separation order, then \(J\) is principal and the limit is a pure double near that endpoint. The same holds if \(\Delta U=0\) identically and the leading quartic displacement is nonzero. If the cubic displacement is nonzero but vanishes to higher order than the quartic displacement, then \(J\) is a principal multiple of \((h^e,t)\) for some \(e>0\); \(J/hJ\) has a free rank-one summand and torsion \(k[[t]]/(t)\). The latter is an embedded point of length one. Since \(J\subset hB\), the special-fiber second summand is square-zero. This explains why leading collision direction alone does not decide the embedded point: identically zero and higher-order zero are different.

For the pure-ribbon path \(U=1,\ V=1+h\), the local family ideal near \(p_0\) is \((u,v(v-ht^4))\). Its relative blow-up chart \(uT=v(v-ht^4)\) specializes to \(uT=v^2\), retaining the ribbon rather than the reduced center. More generally, if several reduced branches on a smooth carrier \(u=0\) have equations \(a_i=0\) there, blowing up \((u,\prod a_i)\) in the product chart reduces each positive exponent by one in the weak transform of \((u,\prod a_i^{m_i})\). The other chart has principal transformed ideal. This claim uses the common smooth carrier; it is not a rule for arbitrary non-lci reduced arrangement centers.

## 3. Two exact sextic–octic controls

The following computations are on proper homogeneous pairs, with support and multiplicity justified by Bézout. On the dense torus, after putting \(t=x/z\), weight-eigenforms are functions of \((U,V)=(y/(zt^3),w/(zt^4))\) times a unit; distinct simple solutions in those two coordinates give reduced translated components. When these components exhaust the complete-intersection degree, there is no residual support or isolated embedded component.

**One shared quadric, distinct reduced branches.** Take
\[
 F=x^6-z^4y^2,\qquad
 G_h=(y^4-zw^3)(y^4+2xyw^2+(-1+h)zw^3).
\]
The irreducible factors of \(F\) are the two cubics fixing \(U=\pm1\). On them the first quartic gives \(q^3=U\); the second gives \(q^3+U(2q-1+h)=0\). At \(h=0\), each polynomial has distinct nonzero roots: for the second factor the two cubics are \(q^3+2q-1\) and \((q-1)(q^2+q-1)\). For a fixed sign the two sets are disjoint, since a common root would have \(2q=0\). A common mark between signs and between the two factors must satisfy \(2q-2=0\), and just one orientation then works: \(q=1,\ (U,V)=(1,1),(-1,-1)\). Within either individual factor the two signs cannot share a nonzero mark. Each quartic is nonzero on each cubic, so the pair is proper. The twelve degree-four branches exhaust degree 48. Over \(k[[h]]\) small or at its formal generic point, this is a flat family of reduced CIs; only the displayed two quadric labels meet at the special point. The relative pencil speeds in \(\kappa\) are \(0,-1\).

This degree product is minimal for a reduced all-translated CI having two distinct curves on a common quadric. Neither surface can contain a supporting quadric: the mate would then cut on it a nonzero balanced divisor supported on translates of only the \((1,3)\) class. Two translates on a single quadric force each degree at least six. Degree 36, the only possible smaller product divisible by four, would be \((6,6)\). The ideal of the reduced translated union is invariant under weights \((0,1,3,4)\); an eigenbasis of the two degree-six generators is forced to have weights \(6,18\) by avoidance of the two middle coordinate vertices. Both weights vanish on \(x=y=0\) (all monomials there have weight divisible by four), contradiction.

**A genuinely in-quadric doubled branch in a proper CI.** Instead take
\[
 F=x^6-3z^2x^3y+z^4y^2+z^3x^2w,\qquad
 G_h=(y^4-zw^3)(y^4-2xyw^2+(1+h)zw^3).
\]
The sextic is irreducible: it is primitive linear in \(w\), with leading coefficient \(z^3x^2\) and constant coefficient divisible by neither \(z\) nor \(x\). Its parameter equation is \(U^2+(\kappa-3)U+1=0\). The two quartics respectively give \(U=\kappa^3\) and \(U=2\kappa^2-(1+h)\kappa^3\). At \(h=0\) the resulting two degree-six polynomials in \(\kappa\) are
\[
 1-3\kappa^3+\kappa^4+\kappa^6,\qquad
 1-6\kappa^2+5\kappa^3+3\kappa^4-4\kappa^5+\kappa^6.
\]
Both are squarefree (their gcd with their derivatives modulo 7 is one). Neither vanishes at zero, and \(U=0\) is excluded by the sextic. The two factors share only the *curve* at \(U=\kappa=1\), by equality of their formulas for \(U\). Thus each factor gives six simple curves of a proper sextic–quartic, and the product gives a proper sextic–octic with one length-two branch and ten simple branches. For \(h\ne0\) formally the shared curve separates: equality would require \(\kappa=2/(2+h)\), which is not a root of the first fixed sextic over \(k((h))\).

The fixed branch at \((U,\kappa)=(1,1)\) is approached by the second factor with \(U=1-h+O(h^2)\) and \(\kappa=1-h^2+O(h^3)\); the latter follows immediately from \(\kappa=1-(U-1)^2/U\). At the generic doubled component, \(\kappa-1\) is therefore zero on its length-two algebra: on the smooth parameter curve of the sextic it has order two. The pure primary component is contained in \(Q_1\) globally, because its restriction of the quadric equation vanishes generically and a pure structure has no point-supported submodule. It is the divisor \(2C\) on \(Q_1\) (a pure subscheme on a smooth surface is determined by its generic lci divisor in this situation; equivalently the two candidate ideals agree generically and both quotients are pure). This shows that the in-quadric direction is compatible with being a CI in the higher degrees, not an intrinsically non-CI ribbon.

## 4. A shared doubled-quadric obstruction in degree \((6,6)\)

Suppose a proper \((6,6)\) CI is supported precisely on two distinct translates on one \(Q\), and both multiplicities are at least two. Write the reduced divisor on \(Q\) as \(D=C_1+C_2\) of class \((2,6)\). Each sextic restricts to \(D\) plus four ruling fibers. The two residual sets of fibers have no common member by sole support, and hence no common point. It follows that the cut on \(Q\) is scheme-theoretically \(D\).

Put \(W=Z\cap 2Q\). Multiplication by the quadric equation gives a surjection \(\mathcal O_D(-2)\to q\mathcal O_W\), which is an isomorphism generically on each component: the generic quotient by \(q\) has length one, so \(q\) generates the maximal ideal, and each original length is at least two. The kernel vanishes by purity of \(D\). Locally lift a defining equation of \(D\) to a member \(f\) of the ideal of \(W\) on \(2Q\). This \(f\) is regular since its reduction is regular on \(Q\) and the square-zero kernel is invertible on \(Q\). The quotient \(\mathcal O_{2Q}/(f)\twoheadrightarrow\mathcal O_W\) is an isomorphism on both layers, so \(W\) is Cartier on \(2Q\).

In characteristic zero the image \(\operatorname{Pic}(2Q)\to\operatorname{Pic}(Q)\) is diagonal. The square-zero Picard obstruction takes values in \(H^2(\mathcal O_Q(-2,-2))\), vanishes on \((1,1)\), and is nonzero on a ruling class. Indeed a lift of \(\mathcal O_Q(1,0)\) would lift a defining section of a ruling line because \(H^1(\mathcal O_Q(-1,-2))=0\). Its divisor would give a double of that line with conormal quotient \(\mathcal O_\ell(-2)\) retracting the natural copy from \(Q\) in \(N^*_{\ell/\mathbf P^3}=\mathcal O_\ell(-1)^2\), impossible by \(\operatorname{Hom}(\mathcal O(-1),\mathcal O(-2))=0\). The obstruction is additive, so characteristic zero forces the diagonal kernel. The class \((2,6)\) cannot extend, contradiction. The \(1+8\) profile does **not** satisfy the two-thick-branch premise, but is excluded by the independent [sextic one-quadric theorem R-0091](../../results/sextic_single_spectral_quadric.md). The point of this proof is the doubled-quadric mechanism, not a new exclusion in that bidegree.

## 5. Matched branches versus matched Hilbert polynomial

For a reduced triple with \(U=1\), vary the three spectral marks \(q_i\) as \(1+h,1-h,-2\) in the \((3,4)\) CI, and as \(1+h,1-h,-2+h\) in a comparison family. The first family has quartic mate because its polynomial is depressed: on the cubic \(z^2y-x^3=0\), the spectral equation of \(y^4+bxyw^2+dzw^3\) is \(q^3+bq+d=0\). The first two moving curves are identical in both families, so their double ribbon in the limit is identical. The third limit is also identical as a reduced branch. Yet the latter full limit has embedded length two at \(p_\infty\). Here are details of the length calculation.

Over \(B=k[[h,t]]\), put \(a_i=q_i^{-2}, b_i=q_i^{-3}\) at \(p_\infty\). After subtracting branch 1, the evaluation image contains \(t^3 A,\ t^4 B_0\), where \(A=(a_2-a_1,a_3-a_1)\), \(B_0=(b_2-b_1,b_3-b_1)\). The second entry of \(A\) is a unit; use basis \(A,e=(1,0)\). The \(e\)-coordinate of \(B_0\) is proportional by a unit to \(\det(1,a_i,b_i)\); multiplying rows by \(q_i^3\) identifies this determinant with a unit times the Vandermonde times \(\sum q_i\). It vanishes identically in the CI and has order two in \(h\) in the comparison. The \(e\)-coordinate of \(A^2\) is \((a_2-a_1)(a_2-a_3)\), a unit times \(h\). Thus \(t^6 A^2\) gives \(h t^6 e\) up to a unit and the first summand. Every product of at least two generators has \(e\)-coordinate divisible by \(h t^6\): its \(t\)-order is at least six; the first entries and the \(e\)-coordinate remaining after subtracting the \(A\) component are divisible by \(h\). The full evaluation module is therefore
\[
 B\cdot{\bf 1}\ \oplus\ Bt^3 A\ \oplus\ Je,\qquad
 J= (ht^6)\ \text{or}\ (h^2t^4,ht^6),
\]
respectively. The first ideal gives a free special summand; the second is isomorphic to \((h,t^2)\) and gives a free summand plus \(k[[t]]/(t^2)\). Both families are flat over the base by their inclusion into the branch product; the two families have **different** Hilbert polynomials, each individually constant. At the other endpoint both lie on the common smooth cubic chart and no such torsion occurs. Away from the endpoints the ambient pair of moving branches is identical in both families and separated from the third. The comparison is thus cycle- and ribbon-matched, not Hilbert-polynomial-matched.

There is a complementary Hilbert-polynomial-matched comparison. As already observed in the [endpoint-projection account](endpoint_projection_product_recovery.md#detecting-a-homogeneous-complete-intersection), four distinct translates on one \(Q\) have class \((4,12)\), degree sixteen and genus thirty-three, just like a \((4,4)\) CI. Such a divisor is not a CI: neither quartic can cut it on \(Q\) without containing \(Q\). Let \(U=V\) run through \(1+h,1-h,2,3\). This gives a flat family of divisors in the one linear system on \(Q\), with limit \(2C_{1,1}+C_{2,2}+C_{3,3}\) there. Compare the fixed \(V=1\) CI family with spectral equation \(q^4-4q+3-h\); at the double mark \(q=1\) its pure ribbon is transverse to \(Q\) because \(q-1\) is nonzero at generic normal degree one. The two Hilbert polynomials both equal \(16n-32\); the *full* weighted cycles are different.

For four reduced branches, this comparison can also be seen in the endpoint postulation. At each endpoint the orders in an evaluation basis are one of \((0,3,4,6),(0,3,4,7),(0,3,4,8),(0,3,6,9),(0,4,8,12)\). If the marks are noncollinear, \((1,a,b)\) first spans dimension three and at least one of \(a^2,ab,b^2\) increases rank, since otherwise their span would be a separating subalgebra of \(k^4\). The last two sequences are nonvertical collinearity and constant \(a\), respectively. This gives local gluing lengths \(13,14,15,18,24\). A total gluing length of 36, equivalent to \(16n-32\), must be \(18+18\). At those lengths, each endpoint line either goes through the origin (all \(q\)'s equal at both ends) or misses it. In the latter case write the two lines \(AU+BV=1\), \(D\widehat U+E\widehat V=1\). The resulting weight-four and weight-twelve quartics are proper: \(q^4=(Aq+B)(Dq+E)\) has four distinct nonzero roots, so \(BE\ne0\); the first quartic is primitive linear in \(w\) and the second is not proportional. The four branches exhaust their degree. Thus these are precisely the two reduced quartic-arrangement alternatives at that Hilbert polynomial, not an unrestricted Hilbert-scheme classification.

## 6. Open use

The matched-cycle and matched-polynomial controls do not yet occur simultaneously in the comparison above. The doubled-quadric argument does not settle asymmetric weights in general; in the specific sextic bidegree the asymmetric case is already excluded by R-0091. Finally, relative blow-ups, pure primary components, and restrictions to an exceptional divisor must be compared using the actual total family; none of the computations gives an interchange rule for arbitrary special fibers or non-lci centers. The controls primarily prevent mistaken universal obstructions based only on Hilbert polynomial, shared quadric, or direction of a doubled branch.


## 7. Independent dictionary check on the known quartic–quintic pair

For the fixed actual pair of [R-0089](../../results/quartic_quintic_nonzero_first_moment.md) with cycle \(3[C_+]+2[C_-]\), the strict intersection on the coordinate-stratum model has six degrees
\[
 (17,17,20,10,17,17)
\]
in edge order \(01,02,03,12,13,23\). This is a statement about the strict transforms of the two individual surfaces (not the pullback of their original ideal when exceptional orders differ).

Here is an explicit check of all extra curves. At \(p_0\), \(F\) is smooth with coordinates \(t=x,w\) on it; its quintic mate restricts up to a unit to \((w-t^4)^3(w+t^4)^2\). The point multiplicities of \(F,G\) are \(1,3\); the point-exceptional plane has common line \(y=0\) in tangent coordinates. At a generic point of that line both \(x,w\) have order one in the point exceptional parameter, so the strict quintic on the strict quartic has order \(5-3=2\). Only \([x:w]\) varies on this old line. Its two endpoint directions are the coordinate lines toward \(x,w\).

At the tangent line toward \(x\), neither surface contains the center generically (their restrictions to \(y=w=0\) are \(-zx^3,-x^5\)). The flag coordinates of §1 give \(F_{\rm str}=0\) with \(Y=t^2\) times a unit; this follows by dividing \(F\) by \(t\) and applying the implicit function theorem in \(Y\), or by substituting the local smooth-carrier solution for \(y\) into \(w=tYS\). At a generic point of the new boundary curve \(t=Y=0\), \(w\) has order three, and the strict quintic has order \(15-3=12\). Only \([y:w]\) varies there.

At the line toward \(w\), use \(w=t,\ x=tX,\ y=tY\). The strict quartic has linear part \(Y-t\); its generic order along the line \(X=Y=0\) is zero, whereas the strict quintic has order two there (the original equation has nonzero quadratic terms along \(x=y=0\)). After the line blow-up put \(X=A,Y=AS\). At generic \(S\), on the strict quartic \(t\) has order one in \(A\), so \(w,x\) have orders one and two. The quintic restriction has order \(5\), removed exactly by \(t^3A^2\). There is no new common curve over this endpoint in this chart, and the generic calculation on the irreducible exceptional fiber rules it out in all charts. The line toward \(y\) misses the common tangent line; all centers away from the two endpoints miss the original intersection. Reversal exchanges the endpoint calculations since \(F\) is fixed and \(G\) changes sign.

The branches contribute \(5(1,3,4,2,3,1)\), and the four boundary contributions have weights \(2,12\) at \(p_0\) on edges \(13,23\), and \(2,12\) at \(p_\infty\) on edges \(02,01\). This proves the stated vector. The degree-four longitudinal projection sees none of the four curves.

The known pair also gives a direct reduced-arrangement blow-up comparison. On the flag at \(p_0\), put \(u=F_{\rm str}\), \(a=S-t,b=S+t\); in these regular coordinates the local strict CI ideal is \((u,t^{12}a^3b^2)\) (on \(u=0\) the only local curves are the three displayed branches with the computed multiplicities). Blow up \((u,ab)\). On \(u=ab\,U\) the weak ideal is \((U,t^{12}a^2b)\); on \(ab=uV\) it is principal even though the ambient chart has the node \(uV=S^2-t^2\). Before the flag modification the corresponding reduced-arrangement blow-up chart is \(uV=w^2-t^8\). Thus the arrangement blow-up records the contact of the reduced branches separately from the multiplicities of the strict CI. The line coefficient twelve is not recoverable from the longitudinal projection or from the reduced arrangement center alone.


## Separate characteristic and smoothing comparisons (provisional)

The [recovered explorations, §§12–14](../../investigations/proof-audit/dec31-source-reconciliation/pages/explorations.md)
give the characteristic-two \((4,5)\) example: ordinary filtration
\((0,2,2,1,0)\) versus quadric filtration \((2,2,1,0,0)\) at each of
five defects. This is not a characteristic-zero argument. Over
\(\mathbf C\) the separate \((6,8)\) collision at smoothing scale
\(\epsilon=ch^2\) gives the rescaled double cover
\(Y^2=(zw^3|_C)^2-4cP_8|_C\). General smoothing avoiding both ends gives
clusters 24 and 8, genus \(15=11+3+1\), distinct from gluing lengths
20 and 16. This describes the interior cover, not the entire genus-241
degeneration. These comparisons do not supply actual singleton pairs.
