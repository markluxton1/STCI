# Joint base points and the endpoint contraction

30 December 2026 · Research note · characteristic zero

## Conclusion

The ruled-surface pencil obtained by blowing up the moving point of the quartic and the surface obtained by resolving the axis projection are two different blowups of the same relative plane. Their centers collide to order three at the endpoint. The common graph has a reduced special fiber with an extra \(\mathbf P^1\times\mathbf P^1\), and each blowup sees a different projection of this component.

A residual branch whose two directions differ must have contact at least three times its longitudinal ramification with both centers. Even the same specialized embedded base scheme on the first ruled surface can lift to different attachment points on the second. The full relative embedded base ideal, rather than its special fiber or its weighted cluster alone, controls the comparison.

These statements concern the local endpoint comparison, not an exclusion of STCI or a proof of global homogeneous realization.

## 1. Established theory and the specific gap

Relevant existing theory is the strict-transform/iterated-blowup description ([Stacks, Lemma 31.34.2](https://stacks.math.columbia.edu/tag/080E)) and flat base change for Rees algebras ([Stacks, Lemma 31.33.3](https://stacks.math.columbia.edu/tag/0805)). The latter does not allow substitution of a special fiber, which is generally not flat. Kleiman–Piene–Tyomkin, [Enriques diagrams, arbitrarily near points, and Hilbert schemes, Theorem 5.7](https://arxiv.org/abs/0905.2169), construct the embedding of the weighted-cluster space for a fixed diagram with proximity inequalities into the Hilbert scheme of associated complete ideals in characteristic zero. This is not a statement about arbitrary two-generated pencil base ideals or change of blowup center during specialization.

Project inputs are *STCI-pencils-on-the-ruled-surface.md*, *STCI-boundary-and-moving-sections.md*, *STCI-normalization-and-the-cubic-double-cover.md*, and *STCI-opposite-axis-divisors.md*. The first three retain the base scheme after removal of the common multiplicity at the moving point and provide reconstruction of the pencil under their fixed-top hypotheses. The question here is how this geometry interacts with the contraction resolving the two skew axes. No new general theorem about clusters is needed.

## 2. The two centers and their collision

Use homogeneous coordinates \([z:x:y:w]\), axes \(A=V(y,w)\) and \(B=V(z,x)\), and the pencil parameter \(u=x/z\). Near \(p_0\) work with \(z=1\). Set

$$
 j=y-u^3,\qquad k=w-uy.
$$

The quartic is the section \(P:(j,k)=(0,0)\) of the relative affine plane over \(R=k_0[[u]]\), where \(k_0\) is the ground field. The axis is the section \(Q:(j+u^3,k)=(0,0)\). Their scheme intersection has length three over the base. The plane blowup at \(P\) is the local chart of the ruled-surface pencil model; the blowup at \(Q\) is the corresponding chart of the simultaneous blowup of the skew axes. The opposite axis is absent in this endpoint chart.

Use direction coordinates \(r=k/j\) and \(h=k/(j+u^3)\) on the two blowups, respectively. Thus \(h=w/y-u\), and the latter contraction is exactly

$$
 (u,j,h)\longmapsto (u,j,k=(u^3+j)h).
$$

For nonzero \(u\) the two centers are disjoint. At \(u=0\) the centers coincide. Interchanging coordinates at \(p_\infty\) gives the identical order-three model.

## 3. Common graph and the exceptional comparison surface

Let \(X_P,X_Q\) be the blowups, and let \(M\) be their common graph over the original relative plane. It is the blowup of the pullback ideal of either center on the other blowup. For example, on the \(r\)-chart of \(X_P\) the ideal of the second blowup is

$$
 (j+u^3,jr)=(j+u^3,u^3 r).
$$

On the \(h\)-chart of \(X_Q\) it is \((j,u^3h)\). In the joint chart the equation is

$$
 \boxed{ j(r-h)=u^3h. }
$$

This is an integral hypersurface and is flat over \(R\). It is the closure of the common graph for \(u\ne0\). The other direction charts have analogous equations, e.g. with \(s=j/k,t=(j+u^3)/k\) the equation is \(k(t-s)=u^3\); in the mixed chart with \(r=k/j,t=(j+u^3)/k\) it is \(j(rt-1)=u^3\). The fourth is symmetric. In each case the equation is irreducible and its generic part is dense. These verify that the two-blowup fiber product itself is the common graph locally.

In the special fiber the first equation becomes \(j(r-h)=0\). Globally in the direction charts,

$$
 M_0=\operatorname{Bl}_0\mathbf A^2\ \cup_{\Delta}\ (\mathbf P^1_r\times\mathbf P^1_h).
$$

Both components are reduced. The diagonal is the exceptional line of the ordinary single blowup embedded diagonally in the extra surface. The two projections contract the extra surface along different rulings. The map to the original plane contracts that entire surface to the endpoint.

The order three is retained in the total equation, not merely in the reduced special fiber. The same calculation for any collision \((j,k)\) and \((j+\alpha(u),k)\) uses \(\alpha(u)\) in place of \(u^3\). No equation degree, base-point multiplicity, or number of base points enters this construction.

Specializing the single blowup first and identifying its two direction lines misses the comparison surface. This is a real noncommutation of specialization with forming the graph.

## 4. Which residual attachments occupy the extra surface?

Let a branch of a residual curve through the endpoint be normalized, with valuation \(v\), and suppose it is not contained in either center or in the special plane \(u=0\). Define the two contact orders

$$
 a=v(j,k)=\min(v(j),v(k)),\qquad b=v(j+u^3,k).
$$

These are the orders of the pullbacks of the ideals of the quartic section and the axis section on this branch; the two exceptional lines record the corresponding leading directions.

If the two direction limits differ, the leading vectors \((j,k)\) and \((j+u^3,k)\) cannot cancel at their minimum order. Their difference is \((u^3,0)\). Hence

$$
 \boxed{ \min(a,b)=3v(u). }
$$

Any branch with either contact less than \(3v(u)\) must attach on the diagonal. Off-diagonal attachment requires both contacts at least \(3v(u)\), with equality for at least one of them. If neither direction is the direction \([1:0]\) of the line joining the centers, both contacts equal \(3v(u)\): unequal orders would make the leading difference parallel to the lower-order vector. This proof uses leading vectors and covers infinite direction slopes as well.

This constrains residual branches, not their incidence multiplicity in the full CI. Branches contained in a center or entirely in the special plane require the actual embedded ideal on the common graph; the valuation statement does not apply to them.

## 5. A uniform attachment example

Fix \(r_0\ne0\) and a constant \(c\ne0,-1\). For any \(m\ge2\) consider the local complete intersection

$$
 F=k-r_0j,\qquad G=j^m(j-cu^3).
$$

Over \(k_0((u))\) it has a length-\(m\) primary part at \(P\), with ideal \((k-r_0j,j^m)\) in the local ring there, and a reduced residual point \(j=cu^3\), \(k=r_0cu^3\). The generic local primary ideal is independent of \(c\).

After blowing up \(P\) and removing one common exceptional factor, the pencil base ideal on the indicated chart is

$$
 (r-r_0,j^{m-1}(j-cu^3)).
$$

Its relative base algebra is \(D=R[j]/(j^{m-1}(j-cu^3))\). Every \(c\) has the same special embedded base scheme on \(X_P\), namely \((r-r_0,j^m)\). The generic primary portion of this base scheme is also independent of \(c\).

On the common graph take the closure of the generic scheme. The other direction of the residual branch is

$$
 h_c=\frac{cr_0}{1+c}.
$$

In fact the algebra of the flat closure in the common chart is exactly

$$
 D^\sharp=R[h]/(h^{m-1}(h-h_c)),\qquad
 j=\frac{u^3h}{r_0-h},\quad r=r_0.
$$

Indeed \(r_0-h\) is a unit in the displayed algebra, and substitution gives the defining equation of \(D\). In the generic fiber the transformation is invertible. The graph closure is the indicated algebra because it is torsion-free over \(R\), and it is generated by the regular graph coordinates. Both algebras are finite flat of rank \(m\).

In the special fiber of the common graph, the old primary part has length \(m-1\) at \((r,h)=(r_0,0)\), while the residual point is at \((r_0,h_c)\). In the \(P\)-blowup both occupy the same point \(r_0\). In the \(Q\)-blowup they remain separated. Varying \(c\) changes \(h_c\) without changing the special embedded base scheme on the first blowup.

There is also a uniform lattice calculation. Put \(\phi=h/(r_0-h)\). The elements \(1,\phi,\ldots,\phi^{m-1}\) form a basis for \(D^\sharp\): over the constants the fractional linear change identifies the algebra of \(h^{m-1}(h-h_c)\) with that of \(\phi^{m-1}(\phi-c)\). The inclusion \(D\subset D^\sharp\) in these bases is diagonal with entries \(1,u^3,\ldots,u^{3(m-1)}\). Therefore

$$
 D^\sharp/D\simeq\bigoplus_{i=1}^{m-1}R/(u^{3i}),\qquad
 \ell_R(D^\sharp/D)=\frac{3m(m-1)}2.
$$

This is loss of actual scheme information, not simply a difference in zero cycles. The base schemes here arise from two local equations, and the construction is uniform in \(m\); it is not a claim that they extend to a pair with prescribed homogeneous degrees and no other residuals in projective space.

## 6. Exact specialization criterion for finite base schemes

On an affine direction chart of \(X_P\), let \(D\) be the algebra of a relative finite flat embedded base scheme. Suppose \(j+u^3\) is a unit on its generic fiber. Then its graph closure on the joint chart has algebra

$$
 D^\sharp=D\left[\frac{jr}{j+u^3}\right]\subset D[1/u].
$$

This is the torsion-free graph closure, directly from the affine blowup construction. If \(j\) is nilpotent in \(D\), the element adjoined is nilpotent, so this extension is finite and \(R\)-flat. For arbitrary residual components it need not be finite in this chart; the projective graph and complementary direction charts must be kept. The formula requires the generic invertibility just stated.

If \(D^\sharp\) is finite flat and \(T=D^\sharp/D\), the exact sequence after specializing is

$$
 0\to T[u]\to D/uD\to D^\sharp/uD^\sharp\to T/uT\to0.
$$

Here \(T[u]=\ker(u:T\to T)\). This measures exactly the difference between contracting the flat closure and taking the scheme-theoretic image after specialization. The latter can lose length \(\dim_{k_0}T[u]\). The same comparison works with a separate deformation uniformizer when the two algebras are finite flat and generically equal over that trait. This is a module calculation, not an assumption that all graph closures of pencils are flat over two-parameter bases.

For the physical contraction of a finite flat separated algebra \(D_Q\) in the \(h\)-chart take the image subalgebra generated by the physical coordinates \(j,(u^3+j)h\). When it agrees generically with \(D_Q\), the identical torsion sequence gives the specialization defect. These images of transformed base schemes must not be confused with the original punctual complete intersection: removal of common exceptional factors changes its length. To recover actual homogeneous equations requires the lifting/interpolation conditions of the earlier pencil notes.

## 7. Implication for STCI

The relative full base scheme, coupled with the positions of the two centers and actual pullback ideals, determines the joint transform and thus its contraction. A single generic primary fiber over \(k(C)\), its Chow cycle, or the special cluster alone does not determine the longitudinal attachment; the example proves this even for a local complete intersection.

At both endpoints the comparison surface has the two distinct rulings. Residual branches with different directions consume at least the fixed order-three contact described in section 4. For the global STCI question one should retain the joint relative base ideal, including residual branches, and ask which off-diagonal attachments and graph-closure torsion modules can be realized by the same two global homogeneous equations, subject to the opposite-end conditions. None of the calculations proves that every such attachment can be realized globally, that the off-diagonal part is forced to be empty, or that its total contact exceeds the available degree. The fixed-top rational-point question likewise remains separate.
