# Additive degeneration of the six-ratio compactification

This is an ambient degeneration and a divisor-level comparison, not a criterion for a complete intersection. The question is whether one can track both actual equations, not just the limiting arrangement, as multiplicative ratios become additive differences.

## Flat ambient comparison

Work over \(\mathbf C\). Keep all six coordinates \([A_{ij}:U_{ij}]\) of \((\mathbf P^1)^6\), indexed by the unoriented edges of \(K_4\); reversing an edge negates \(U_{ij}\). For \(h\ne0\), impose the ratio dictionary
\[
 \frac{A_{ij}+hU_{ij}}{A_{ij}-hU_{ij}}=\frac{x_j}{x_i}.
\]
The graph closure is the three-dimensional permutohedral variety, the blowup of the four coordinate points and then the six strict coordinate lines. Take its scheme-theoretic closure \(\mathcal X\) in the product over \(\mathbf A^1_h\). This closure is flat over the parameter: its local rings are torsion-free over \(\mathbf C[h]\) by schematic density of the generic family, which itself is flat over the punctured base.

For each simple oriented cycle, the difference of the two products \(\prod(A_e+hU_e)-\prod(A_e-hU_e)\), with the oriented signs in \(U_e\), vanishes on the generic fibers. Dividing by \(2h\) and specializing gives the homogenized linear circuit equation. By [Ardila and Boocher, Theorem 1.3](https://arxiv.org/abs/1312.6874), these equations generate the ideal of the closure \(Y\) of \(u_{ij}=a_j-a_i\) in the product. Thus the special fiber is a closed subscheme of \(Y\). Every finite point of \(Y\) lifts via \(x_i=1+2ha_i\); in the edge coordinates this is \([1+h(a_i+a_j):a_j-a_i]\). Therefore the special-fiber ideal vanishes on the dense finite open of the reduced scheme \(Y\), and the containment is equality scheme-theoretically.

## What happens to the hyperplane class

Let \(D_{ij}\) be the six ambient projection classes, which extend on \(\mathcal X\). On the generic blowup their expressions are \(H-E_k-E_l-E_{ij}\) where \(\{k,l\}=\{0,1,2,3\}\setminus\{i,j\}\) and \(E_{ij}\) is indexed by the line \(x_i=x_j=0\). In particular the projection classes are independent and their span contains no nonzero multiple of \(H\): compare the six exceptional line coefficients.

The Picard comparison uses [Porcher, Proposition 3.1](https://arxiv.org/abs/2608.21637), which gives generation of the complex additive fiber Picard group by ambient projection classes. If \(L\) extends, subtract an ambient combination with the same special restriction. The residual line bundle \(M\) is trivial on the special fiber. Conservation of intersection products with the relatively ample sum \(D=\sum D_{ij}\) gives \(M D^2=M^2D=0\) on the generic fiber. The Hodge index theorem for divisor classes then gives numerical triviality; on the smooth complete toric generic fiber this implies triviality. Thus no nonzero multiple of the original hyperplane class extends as a line bundle on this model. This does not rule out a Weil-divisor replacement or extension after changing the total space.

## Boundary valuations and the actual equations

At a generic additive boundary divisor \(B_{I|I^c}\) the differences within each block are finite, while those across the blocks have a common simple pole. In the finite open \(V=\mathbf C^4/\mathbf C(1,1,1,1)\), the degeneration localizes at the identity \(p=[1:1:1:1]\): if a degree-\(d\) equation has order \(\nu\) at \(p\), its rescaled finite equation specializes to its initial homogeneous form \(f_\nu\) on \(V\). The directions of poles are \(\ell_I=\mathbf C[\mathbf 1_I]=\ell_{I^c}\).

### A local chart fixes which equation is being specialized

Choose anchors \(i_0\in I,j_0\in J=I^c\) and write \(t=A_{i_0j_0}/U_{i_0j_0}\). Use within-block affine coordinates \(u_i,v_j\) for the oriented ratios to the anchors, setting the anchor values to zero. With \(z_i=(1+hu_i)/(1-hu_i)\) and \(z_j=(1+hv_j)/(1-hv_j)\), the projective coordinates on the generic fiber have representative
\[
X_i=(t-h)z_i \quad(i\in I),\qquad
X_j=(t+h)z_j \quad(j\in J).
\]
These reconstruct the edge coordinates near the generic cut: same-block ratios cancel the common factor \(t\pm h\); cross edges have \(A=(X_j+X_i)/2,\ U=(X_j-X_i)/(2h)\), where \(U\) is regular and a unit near \(h=t=0\). Anchor projections recover the free coordinates. The reconstruction holds on the total-space neighborhood by schematic density; in particular \(t=0\) cuts the boundary on the special fiber.

Expand a homogeneous equation by
\[
 F(X)=\sum_{\ell\ge\nu} X_{i_0}^{d-\ell}\, f_\ell\bigl((X_i-X_{i_0})_{i\ne i_0}\bigr).
\]
All differences have a factor \(h\); the normalized equation \(h^{-\nu}F(X)\) is regular on the chart. Modulo \(h\) it is \(t^{d-\nu}f_\nu(2\mathbf 1_J+t b)\), in the quotient by the diagonal, where \(b\) has generic transverse values from the within-block coordinates. Thus its divisor on the special fiber has generic boundary coefficient \(d-\nu+\mu_I\). This gives a local specialization of the **total pullback equation**, after removing its common parameter factor.

For a spanning-tree presentation rooted in \(I\), homogeneous coordinates are products of the edge numerators for edges on the root-to-vertex path and denominators for the other edges. Suppose \(q\) of the \(k_T(I)\) crossing edges, oriented away from the root, leave \(I\). On the two horizontal cut components \(t=\pm h\), the common orders of the tree coordinate vector are \(q-1\) and \(k_T(I)-q\): the differences between the two crossing directions on a root path are \(0\) in the root block and \(1\) in the other block. Each component specializes to the generic additive boundary with multiplicity one. The extraneous factor in a degree-\(d\) tree equation therefore contributes \(d(k_T(I)-1)\). Removing it gives exactly the anchored coefficient, independent of the tree. This compares the same total pullback, not the strict transform. For the closure of the divisor on the dense torus one must also subtract the actual vanishing orders of the equation on the two horizontal cuts. For equations without coordinate-hyperplane components, this gives the usual birational strict transform here. For example, \(x_0x_3-x_1x_2\) at \(01|23\) has order one on each horizontal cut; the total coefficient is two, and these actual factors leave coefficient zero for the strict transform.

For the marked quartic the identity direction is \([(0,1,3,4)]\), distinct from the seven \([\ell_I]\). If the initial forms of the actual equations are a regular sequence, they cannot both vanish at one of these seven directions: their initial ideal is then generated by them and its support is the tangent line to the sole supported quartic. Even so, the two individually limiting divisors can share boundary divisors. The needed bridge is an excess-intersection comparison for the simultaneous limit, not a conclusion that the two limiting equations still generate the correct cycle. For the quartic's root-of-unity ratios, the partitions at \(-1\), primitive third roots and primitive fourth roots are respectively \(03|12\), \(02|13\), \(03|1|2\). The last is codimension two. No new STCI exclusion or moment constraint is claimed.

Compare the distinct [fixed-endpoint additive compactification](../../arguments/torus/fixed_endpoint_tropical_forgetful_fibers.md): it concerns forgetting a spectral mark, whereas the six coordinates here come from the ambient coordinate-ratio graph.
