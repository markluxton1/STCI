# One rational point over \(k(C)\)

## What changes when the pencil restricts to the identity

Work over an algebraically closed field \(k\) of characteristic zero. Write
\[
 c([s:t])=[s^4:s^3t:st^3:t^4],\qquad C=c(\mathbf P^1),\qquad K=k(C)=k(u),\quad u=t/s.
\]
Fix any integral surface \(S=V(F_a)\) containing \(C\). A mate of degree \(b>0\) is a section of \(\mathcal O_S(b)\) with zero set exactly \(C\). It lifts to a homogeneous form, unique modulo multiples of \(F_a\).

The [existing pencil argument](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/curve.tex) uses two general quadrics. Their ratio on \(C\) generates an index-eight subfield of \(k(C)\). The marked point on the projective generic curve has degree eight over that subfield. The [plane pencil](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/plane_pencil_equation_bundles.md) instead gives the desired field directly, but special fibers can have components invisible on the generic curve.

Here we adapt the first argument to make the marked point rational over the actual field \(K\). We can delete the seven fixed marks and allow arbitrary poles there. A section with the required zero set on the remaining curve automatically extends across them. The conclusion is an equivalence for a fixed surface, with no exclusion in new degrees.

## The curve and the assertion

Choose a general binary septic \(D\) and general quadratic lifts
\[
 A(c(s,t))=sD(s,t),\qquad B(c(s,t))=tD(s,t).
\]
These exist because products of two of the four coordinate monomials span all binary octics. The freedom in each lift is a scalar multiple of \(Q=x_0x_3-x_1x_2\). Thus \(B/A\) restricts to \(u\) on \(C\).

Let \(p_1,\ldots,p_7\) denote the images under \(c\) of the roots of \(D\). Set
\[
 X=V(F_a,B-uA)\subset\mathbf P^3_K,\qquad
 Y=X\setminus\{p_1,\ldots,p_7\},\qquad P=c([1:u]).
\]
Then \(X\) is geometrically integral, \(Y\) is an affine curve, \(Y\cap C_K=\{P\}\) scheme-theoretically, and \(\mathcal O_{Y,P}=\mathcal O_{S,\eta_C}\) via the graph of \(B/A\). Indeed the base locus misses \(\eta_C\), and passage to the generic fiber inverts only elements already invertible there. The equality of fields at the mark comes from \((B/A)|_C=u\).

**Claim.** One such choice for the fixed \(S\) works for all \(b>0\). Restriction gives a bijection
\[
 \frac{\{G\in H^0(S,\mathcal O_S(b)):\operatorname{Supp}V(G)=C\}}{k^\times}
 \ \xrightarrow{\ \sim\ } \frac{\{g\in H^0(Y,\mathcal O_Y(b)):\operatorname{Supp}V(g)=\{P\}\}}{K^\times}.
\]
No condition on \(g\) at the seven deleted points is imposed. The surface may be singular along the whole of \(C\). The zero set is taken over the field scheme-theoretically up to reduction, so other closed points of any residue degree are forbidden.

## Why this special pencil works

**Every fiber on the surface is integral.** We use the bound from the existing pencil argument, recalled below. The quadrics cutting a nonintegral or improper section of a fixed integral nonplane surface have codimension at least two in \(\mathbf P^9\). Apply this to both \(S\) and \(V(Q)\).

For \(\lambda=[s_0:t_0]\) the member \(L_\lambda=s_0B-t_0A\) restricts to \((s_0t-t_0s)D\). Consider the incidence of pairs \((\lambda,[L])\) with \(L\) passing through \(c(\lambda)\) and not containing \(C\). Its map to the space of quadrics is finite over the open of quadrics not containing \(C\), since it just records one of the eight zeros on \(C\). Thus the bad subset still has codimension at least two. For fixed \(\lambda\), the linear map from the vector space of admissible pairs \((A,B)\) to the quadrics through \(c(\lambda)\) is surjective. Divide the restriction of the target quadric by \(s_0t-t_0s\), then adjust a lift by \(Q\). The ranks are constant, so pulling the incidence back to pairs with \(D\ne0\) and \(\lambda\) preserves the codimension bound. Forgetting \(\lambda\) costs at most one dimension. A general pair therefore avoids every bad member. Varying \(D\) is essential to this argument.

**Some base point lies off \(C\).** On \(V(Q)\) the two integral cuts are distinct, so their intersection has length eight. It contains the seven roots of \(D\), each simply for general \(D\). Indeed the parameter space with the seven roots ordered is irreducible, and symmetry makes the seven general local lengths equal. They cannot all be at least two.

Consequently the differentials of \(A,B\) restrict to independent forms on the tangent plane of \(V(Q)\) at each root. Adding arbitrary multiples of \(Q\) to the lifts makes the tangent line of \(V(A,B)\) there vary through all directions transverse to that plane. General choices avoid the tangent cone of \(S\) at all seven roots simultaneously. Each local intersection length with \(S\) is therefore \(r=\operatorname{mult}_C S\), the ordinary multiplicity at a general point of \(C\).

A general secant is not contained in \(S\), since secants fill \(\mathbf P^3\). For this curve the two endpoint tangent lines already span \(\mathbf P^3\), so the secant parametrization is dominant by its differential. Hence \(2r\le a\). The base scheme on \(S\) has length \(4a\), leaving
\[
                     4a-7r\ \ge\ a/2>0
\]
off \(C\). Fix any such base point \(q\). It remains a point of \(Y\). Its smoothness is unnecessary.

## Descent and the seven missing points

Let \(g\) be a section on the right of the bijection. Away from the base scheme the graph identifies \(K(X)\) with \(k(S)\), so regard \(g\) as a rational section on \(S\). At every horizontal prime it is regular, and it is a unit except along \(C\). This uses the actual local rings, even at singular horizontal primes. The seven points removed from \(X\) map to closed points on \(S\).

Every vertical prime is an entire reduced integral member \(V_S(L_\lambda)\). Its local ring is a DVR since its maximal ideal is generated by the member equation. If \(n_\lambda\) is the signed order of \(g\) there, put
\[
 M=\sum_\lambda n_\lambda,\qquad
 G=g\prod_\lambda L_\lambda^{-n_\lambda}.
\]
Only finitely many orders are nonzero. The section \(G\) of \(\mathcal O_S(b-2M)\) is regular in codimension one and extends everywhere by \(S_2\). Its only zero curve is \(C\), and a nonzero section on an integral surface has no isolated zeros. On \(X\) one has
\[
                         G|_X=\gamma(u) A^{-M}g,\qquad \gamma(u)\in K^\times.
\]
At \(q\), both sections are units in local frames while \(A\) vanishes. Thus \(M=0\). This proves descent in degree \(b\) and shows that the seven possible poles disappear. Proportionality over \(K\) of two global mates implies proportionality over \(k\), since a nonconstant rational function of \(B/A\) would have a vertical zero or pole. Restriction in the other direction is immediate.

With no zeros on \(Y\), the same argument gives a nowhere vanishing section on \(S\) of the same degree. Thus \(\Gamma(Y,\mathcal O_Y^\times)=K^\times\) and \(\mathcal O_Y(1)\) has infinite order in \(\operatorname{Pic}(Y)\).

## What the point remembers

The global section cuts the cycle \(mC\) with \(4m=ab\). The generic pencil member meets \(C_K\) simply at all eight points. Proper Cartier intersection with this cycle shows that \(g\) extends to \(X\) with local colength **exactly \(m\) at every one of the eight points**. This conclusion requires no prescribed multiplicity on \(Y\).

Write \(H=[\mathcal O_Y(1)]\). The intrinsic problem on \(Y\) asks when \(bH\) is represented by an effective Cartier divisor supported at \(P\). The distinction between a local equation and its length matters.

* If \(P\) is regular, put \(h=\gcd(a,4)\). The allowable degrees are precisely \(b=(4/h)j\) for positive integers \(j\) annihilating
  \[
                  (a/h)[P]-(4/h)H\quad\text{in }\operatorname{Pic}(Y).
  \]
  Although \(Y\) is affine, the required coefficient of \(P\) is forced by descent.
* For arbitrary \(P\), a local nonzero nonunit \(f\in\mathcal O_{Y,P}\) defines a Cartier divisor \(D_f\) by taking the unit equation away from \(P\). The exact test in degree \(b\) is \([D_f]=bH\) for some such \(f\). The colength alone need not specify \(D_f\).
* For existence in some degree, partially normalize only at \(P\), giving \(\nu:Y'\to Y\) and closed points \(P_i\) above \(P\). The equivalent test is
  \[
             \sum_i n_i[P_i]=b\nu^*H\quad\text{in }\operatorname{Pic}(Y'),
             \qquad b>0,\quad n_i>0\ \text{integers}.
  \]
  Pullback gives necessity. Conversely a section realizing this divisor vanishes on every branch. In a local frame a sufficiently high power lands in the conductor, hence descends. This may change the degree. All other singular local rings are retained.

## An intrinsic formulation without the embedding

Suppose \(a>2\). The abstract marked \(K\)-curve \((Y,P)\) suffices for the existence question. The Koszul resolution of the \((a,2)\) complete intersection, dualized into \(\mathcal O_{\mathbf P^3_K}(-4)\), gives
\[
               \omega_{X/K}=\mathcal O_X(a-2),\qquad
               \omega_{Y/K}=\mathcal O_Y(a-2).
\]
Hence \(S\) admits a mate in some degree if and only if, for some \(n>0\), the line bundle \(\omega_{Y/K}^{\otimes n}\) has a section whose only zero is \(P\). A degree-\(b\) mate gives such a section with \(n=b\) by taking its \((a-2)\)-nd power. Conversely such a section gives a mate of degree \(n(a-2)\). At a singularity this uses the dualizing line bundle on the actual curve.

In fact every such section extends across the punctures as a section of \(\omega_{X/K}^{\otimes n}\) with local colength
\[
                   \frac{na(a-2)}4=\frac{n(2p_a(X)-2)}8
\]
at each of the eight marks. The open-curve condition forces the equal distribution on the projective curve. For a specified degree \(b\) keep the original polarization and the same-degree bijection.

This reduces the fixed-surface question to a marked affine curve over \(k(C)\). It does not determine whether such a positive relation can occur as \(S\) varies.

## The bound for quadrics and sources

For completeness, here is the characteristic-zero argument for the codimension bound from the repository. [Benoist, Theorem 1.5(i) and Proposition 3.5](https://www.numdam.org/item/BSMF_2011__139_4_555_0.pdf) give the general bound and the cone degeneration. The general bound alone gives only codimension one for quadrics on a surface. The nonplane hypothesis supplies the improvement.

Degenerate \(S\) to the cone over an integral general plane section \(T\) by scaling the fourth coordinate \(w\). The bad incidence is closed by flatness on the proper complete-intersection locus and openness of geometric integrality. The improper locus is closed separately. Properness of the parameter space and upper semicontinuity reduce the dimension bound to the cone.

Quadrics through the vertex form \(\mathbf P^8\). A general such quadric \(\ell w+q\) gives an integral cut, as \(\ell,q\) have no common zero on \(T\), the complement of the vertex is a graph, and the complete intersection has no embedded points. Thus the bad part here has dimension at most seven.

The remaining quadrics have form \(w^2+\ell w+q\). The cut is a finite flat double cover of \(T\). Failure of integrality gives a root over \(k(T)\) which extends by monicity to a section \(v\) of \(L=\mathcal O(1)\) on the normalization of \(T\). For fixed \(\ell\), if \(2v+\ell\ne0\), the tangent equation
\[
                 (2v+\ell)\dot v+\dot q=0
\]
forces \(\dot q\) to vanish on the zero scheme of \(2v+\ell\) and determines \(\dot v\). Plane linear forms have rank at least two on that scheme, since they span a three-space and the kernel on all sections of \(L\) is one-dimensional. Multiplying by a linear form missing the scheme gives the same lower bound for plane quadrics. This leaves dimension at most \(3+(6-2)=7\). If \(2v+\ell=0\), the root is determined by \(\ell\) and \(q\) is specified modulo at most one quadric vanishing on \(T\). This proves the bound.

Other references include [Hartshorne–Polini, Proposition 7.1](https://arxiv.org/pdf/1301.3222) for the almost-Cartier formulation when \(C\) meets the singular locus only finitely, the Stacks Project on [extension across depth-two loci](https://stacks.math.columbia.edu/tag/0AVT) and [Cartier intersection](https://stacks.math.columbia.edu/tag/02TB), and [Djaljapayan, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1) for the computer-assisted lower bound of six on both degrees. No literature priority is claimed for the adaptation above.
