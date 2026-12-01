# Arithmetic genus along the binomial quartet's spectral translation

The [common projection graph](spectral_translation_projection_graph.md) is fixed along the shear of the reduced binomial quartet. Its projected images have different arithmetic genera because the finite projection changes the local ring at one endpoint.

Let \(k\) be algebraically closed of characteristic zero. Start with the proper pair \((x^4-z^3w,\ y^4-zw^3)\). The four quartics on the coordinate torus exhaust the intersection degree \(16\), so the pair defines their reduced union by purity. Their normalized parametrizations have \(w_i=v_i=1\) and spectral marks equal to the four roots \(\zeta_i\) of \(\zeta^4=1\). Put \(q_i=c+\zeta_i\) and take \(c^4\ne1\), so the four shifted marks remain distinct, nonzero and in the translated interior. The finite projections of the common graph give their reduced union \(Z_c\). The branches are disjoint away from the two endpoints.

## Endpoint defects

At \(z=1\), use \(r=x\). The completed normalization is \(\prod_i k[[r]]\), and the local ring is generated over \(k[[r]]\) by \(y=qr^3\), where \(q\) denotes the vector of marks. It has basis \(r^{3j}q^j\), \(0\le j\le3\), since the marks are distinct and \((q-c)^4=1\). The normalization cokernel has length \(0+3+6+9=18\).

At \(w=1\), write the normalized branches as \(x=r^3,\ z=r^4,\ y=qr\). In degree \(d\) in \(r\), the local ring gives the subspace spanned by \(q^j\) with \(d-j\in\langle3,4\rangle\). This is the [endpoint normalization-defect calculation](arrangement_endpoint_delta.md#the-exact-two-endpoint-rank-formula) in the common parameter \(r\). Rank is measured in \(k[q]/((q-c)^4-1)\), and the defect is the sum of the deficits from rank four.

For \(c\ne0\) the ranks at degrees zero through five are \(1,1,1,2,3,3\). At degree four the vectors \(1,q,q^4\) are independent by the coefficient \(4c\) of \(q^3\) in the reduction of \(q^4\), and multiplication by \(q\) gives degree five. At degree six the vectors are \(1,q^2,q^3,q^6\). The coefficient of \(q\) in the reduction of \(q^6\) is \(4c(9c^4+1)\), by expanding in \(q-c\). Thus the degree-six rank is four except at \(c^4=-1/9\), where it is three. Degree seven includes \(1,q,q^3,q^4\), independent by the coefficient \(-6c^2\) of \(q^2\) in \(q^4\). All higher ranks are full by multiplication by the unit \(q\). At \(c=0\), reducing powers modulo \(q^4=1\) gives ranks \(1,1,1,2,2,2,3,3,3,4\) through degree nine and full rank thereafter.

The common graph has the same local ring at \(p_0\), where \(h=r^3\) was already present. At \(p_\infty\) the graph adjoins \(h=r\) and has the plane equation \(\prod_i(y-q_i h)=0\), with normalization defect \(0+1+2+3=6\). Consequently the graph has arithmetic genus \(18+6-3=21\). The normalization sequence and finite projection give the following lengths and genera.

| Parameter | \(\delta_\infty(Z_c)\) | Projection cokernel length at \(p_\infty\) | \(p_a(Z_c)\) |
|---|---:|---:|---:|
| \(c=0\) | 18 | 12 | 33 |
| \(c^4=-1/9\) | 14 | 8 | 29 |
| Other interior \(c\ne0\) | 13 | 7 | 28 |

The nonzero shifts in this orbit therefore leave the \((4,4)\) Hilbert polynomial. This genus drop is a calculation for this reduced orbit.

## The flat image and its endpoint correction

Over the interior parameter curve \(U=\mathbf A^1\setminus V(c^4-1)\), the simultaneous projection \(\Phi:\widehat Z\times U\to\mathbf P^3\times U\) is finite. Let \(\mathcal Z\) be its scheme-theoretic image and \(Q=\Phi_*\mathcal O_{\widehat Z\times U}/\mathcal O_{\mathcal Z}\). Both \(\mathcal O_{\mathcal Z}\) and \(\Phi_*\mathcal O_{\widehat Z\times U}\) are flat over \(U\) because the latter comes from the product and the former is a torsion-free submodule over the regular base curve. Off \(p_\infty\) the map onto its image is an isomorphism, using \(x\ne0\) away from the endpoints and \(h=x^3\) on the \(z=1\) chart. Thus \(Q\) is supported at that endpoint section.

Specialization of the exact sequence shows
\[
\ker(\mathcal O_{\mathcal Z_c}\to\mathcal O_{Z_c})
  =\operatorname{Tor}^{\mathcal O_U}_1(Q,\kappa(c)).
\]
The flat image has the generic genus \(28\); the kernel has length five at \(c=0\) and length one at each \(c^4=-1/9\), all at \(p_\infty\). These finite corrections record exactly the failure of the scheme-theoretic image to commute with specialization in this family.
