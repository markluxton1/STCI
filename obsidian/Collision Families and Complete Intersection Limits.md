---
tags:
  - stci
  - flat-limits
  - curve-singularities
---

# Collision Families and Complete Intersection Limits

An arrangement can undergo a merger of quadric labels, a collision of its curves, or a change in the nilpotents and endpoint gluing. The repository's proper sextic–octic pairs exhibit the first two events separately. A degeneration to a complete intersection with sole support $C$ in characteristic zero remains open.

## Lifting a cycle path to equations

At fixed degrees $(a,b)$, the open locus of pairs of surfaces meeting properly carries a flat universal intersection by the fiberwise regular-sequence criterion. Two actual pairs of that bidegree can be joined by simultaneous projective pencils of their equations, restricted to the proper-intersection open containing both pairs. When each equation vanishes on $C$, the pencils can stay in the corresponding linear systems. Staying inside the locus of entire translated cycles, or reaching a chosen sole-support ideal, is a further incidence condition on actual pairs. [Chow Resultants and Schubert Pencils](Chow%20Resultants%20and%20Schubert%20Pencils.md) gives a test for a proposed pair. [Stacks, fiberwise regular sequences](https://stacks.math.columbia.edu/tag/0470)

Over a DVR the flat embedded closure of an orbit is defined by the ideal saturated with respect to the base parameter. The quotient is torsion-free over the DVR. The two individual limiting equations can acquire a common factor, and first symbols of the two equations can miss cancellations in the full initial ideal. An invariant Chow cycle imposes a condition on the image of the pair. An invariant ideal and the existence of a compatible pair of eigen-equations require their own tests. Compare [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md), [Complement Morphisms and the Rees Graph](Complement%20Morphisms%20and%20the%20Rees%20Graph.md) and [From Actual Equations to Chow Cycles](From%20Actual%20Equations%20to%20Chow%20Cycles.md). [Stacks, flatness over a valuation ring](https://stacks.math.columbia.edu/tag/0AUW)

For the exceptional $(4,4)$ pencil set $A=x^3-z^2y$, $B=y^3-xw^2$, $D=x^2y^2-z^2w^2$, and use the pair $\lambda y A+xB,\ D+\lambda xA+\lambda^{-1}yB$. As $\lambda\to0$, the limiting generator lines span $\langle xB,yB\rangle$. The full flat Hilbert limit uses cancellations along the family. With $D_0=z^2D-x^2yA$ it is

$$
J_0=(xB,yB,z^2B,A^2,D_0).
$$

Its pure quotient is defined by $(B,A^2,D_0)$ with Hilbert polynomial $16n-34$. Multiplication by $B$ exhibits the kernel of the pure quotient as $(k[z,x,y,w]/(x,y,z^2))(-3)$, a length-two scheme at $p_\infty$. The whole limit has polynomial $16n-32$, as does the moving CI. This gives the missing scheme contribution even though the Chow cycle already has a limit. See [Linkage and Specialization of Actual Ideals](Linkage%20and%20Specialization%20of%20Actual%20Ideals.md). [Pinned full limit](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits)

## Endpoint contact and first speeds

Use $[z:x:y:w]=[x_0:x_1:x_2:x_3]$ and write a translate on $z=1$ as $(x,y,w)=(t,U t^3,V t^4)$. Set $\kappa=V/U=1/q$. On the flag obtained from the marked endpoint and tangent-line blowups, the ratios $Y=y/x$ and $S=w/y$ have values $U t^2$ and $\kappa t$. On the opposite flag the parameter is $t'=y/w$, with reversed coefficients

$$
(\widehat U,\widehat V)=\left(V^2/U^3,V^3/U^4\right)
                     =\left(\kappa^2/U,\kappa^3/U\right).
$$

Both flags read the same $\kappa$. At the first nonzero separation order of two arcs, the relative first displacement $(\alpha,\gamma)=(\Delta U/U,\Delta\kappa/\kappa)$ is read at the other endpoint as $(2\gamma-\alpha,\gamma)$. Resolving the base of the pencil $[zw:xy]$ and blowing up the collision in the total base exposes the finite chart $(\kappa-\kappa_0)/\varepsilon$ on $Q_{\kappa_0}\times\mathbb P^1$. This compares first speeds even at the endpoints. Equal first speeds require the first higher order where the two sections differ.

For two distinct branches the endpoint contact is three when their cubic coefficients differ and four when only their quartic coefficients differ. For two arcs merging over $k[\![\varepsilon]\!]$, let $B=k[\![\varepsilon,t]\!]$. In the product of their branch rings the local union ring is $B\oplus J$, where

$$
J=(\Delta U\,t^3,\Delta V\,t^4)\subset B
$$

is the image after subtracting the first branch. It is flat over the DVR. The summand $J/\varepsilon J$ in the special fiber is square-zero. It is free of rank one over $k[\![t]\!]$ when the leading cubic displacement appears at the first separation order, or when the cubic displacement is identically zero. When the cubic displacement is nonzero and occurs $e>0$ orders later than the quartic one, $J$ is a principal multiple of $(\varepsilon^e,t)$. The special fiber then has, in addition to the rank-one layer, a punctual summand of length one. Thus a vanishing leading cubic displacement can hide an embedded point, depending on the higher order.

For $U=1,\ V=1+\varepsilon$ compared with $C=C_{1,1}$, the local family ideal has the form $(u,v(v-\varepsilon t^4))$. The relative blowup chart $uT=v(v-\varepsilon t^4)$ has fiber $uT=v^2$ at zero. In a smooth carrier chart $u=0$ with reduced branch equations $a_i=0$, the product chart of the blowup of $(u,\prod a_i)$ decreases each positive exponent of $(u,\prod a_i^{m_i})$ by one in the weak transform. This calculation uses the common smooth carrier.

The coordinate flag can change the ring on a generically nonnormal carrier. On the cuspidal cubic $y^3-xw^2=0$, the completed ring along the generic point of the singular line $y=w=0$ is $K[\![s^2,s^3]\!]$, with $K$ the function field of that line. The flag chart $w=ys$ gives strict transform $y=xs^2,\ w=xs^3$. It makes $s$ regular. The original conductor marking is $K\subset K[s]/(s^2)$. The local unit $1+s$ has zero divisorial orders there. Its positive powers have classes $1+ns$, which fail descent in characteristic zero. Restoring the original Artinian conductor is essential to testing descent on the normalized graph. The fixed-carrier criterion uses actual global sections and their full inverse support. See [Cartier Compression and Conductor Descent](Cartier%20Compression%20and%20Conductor%20Descent.md).

## Two exact sextic–octic comparisons

These are proper homogeneous pairs over a characteristic-zero field, with base parameter $\varepsilon$. Their generic support is computed in the torus coordinates $(U,V)$ and verified by exhausting the complete-intersection degree $48$.

**Two distinct curves reach one quadric.** Take

$$
F=x^6-z^4y^2,\qquad
G_\varepsilon=(y^4-zw^3)\bigl(y^4+2xyw^2+(-1+\varepsilon)zw^3\bigr).
$$

The sextic fixes $U=\pm1$. On each of its cubic factors the two quartics give $q^3=U$ and $q^3+U(2q-1+\varepsilon)=0$. At $\varepsilon=0$ the second polynomials are $q^3+2q-1$ and $(q-1)(q^2+q-1)$, with distinct nonzero roots. The two sets for each fixed $U$ are disjoint. The only shared mark across the two signs is $q=1$ for $(U,V)=(1,1),(-1,-1)$, with pencil speeds $0,-1$ in $\kappa$. All twelve quartics remain reduced. This realizes a merger of two quadric labels while keeping the branches separate. The repository shows degree product $48$ is minimal for a reduced entire translated CI with two distinct curves on one carrier quadric. Each equation has degree at least six by the ruling class of the two curves, and the degree-$(6,6)$ reduced invariant ideal would require eigen-equations vanishing on the extraneous coordinate line $x=y=0$.

**Two curves coalesce into an in-quadric ribbon.** Take

$$
\begin{aligned}
F&=x^6-3z^2x^3y+z^4y^2+z^3x^2w,\\
G_\varepsilon&=(y^4-zw^3)\bigl(y^4-2xyw^2+(1+\varepsilon)zw^3\bigr).
\end{aligned}
$$

The sextic is irreducible, by primitivity and degree one in $w$. Its parameter equation is $U^2+(\kappa-3)U+1=0$, and the quartic factors give $U=\kappa^3$ and $U=2\kappa^2-(1+\varepsilon)\kappa^3$. On the zero fiber the resulting degree-six polynomials in $\kappa$ are

$$
1-3\kappa^3+\kappa^4+\kappa^6,\qquad
1-6\kappa^2+5\kappa^3+3\kappa^4-4\kappa^5+\kappa^6.
$$

Both are squarefree by the derivative gcd test modulo $7$ in the source. Their only common curve is at $(U,\kappa)=(1,1)$. The ten other quartics stay simple. The moving branch has $U=1-\varepsilon+O(\varepsilon^2)$ and $\kappa=1-\varepsilon^2+O(\varepsilon^3)$, by $\kappa=1-(U-1)^2/U$. On the generic length-two algebra, $\kappa-1$ vanishes because its order in the smooth sextic parameter curve is two. Purity extends this vanishing to the pure primary component along the entire quartic. That component is the divisor $2C$ on $Q_1$. This is an actual CI containing an in-quadric doubled branch, with ten companions. A transverse ribbon instead has the quadric parameter generating its generic nilradical.

## Doubled quadric and endpoint gluing

In the scoped $(6,6)$ calculation, assume exactly two distinct translates on one $Q$ with each multiplicity at least two. Take the ruling order in which their reduced sum $D$ has class $(2,6)$. The restrictions of the sextics on $Q$ cut $D$ plus four fibers each, and the residual sets of fibers are disjoint by sole support. The cut on $Q$ is exactly $D$. If $W$ denotes the cut on $2Q$, its quadric-multiplication layer is $\mathcal O_D(-2)$ by the generic lengths and the purity of $D$. Lifting a defining equation of $D$ gives a Cartier equation for $W$ on $2Q$ by comparing both layers.

In characteristic zero $\operatorname{Pic}(2Q)\to\operatorname{Pic}(Q)$ has diagonal image. The square-zero obstruction in $H^2(\mathcal O_Q(-2,-2))$ vanishes on $(1,1)$. It is nonzero for a ruling class, because a lift of the line bundle and its defining ruling section would split off $\mathcal O_\ell(-2)$ in the conormal of the ruling $\ell$, whose ambient conormal is $\mathcal O_\ell(-1)^{\oplus 2}$. The class $(2,6)$ cannot lift. This argument handles the two-thick-branch premise. The independent one-mark theorem R-0091 in degree $(6,6)$ covers all possible weight profiles over one quadric and leaves sole support open. [R-0091](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/sextic_single_spectral_quadric.md)

Two further controls distinguish cycle, ribbon, and Hilbert data.

| What agrees | What differs |
| --- | --- |
| For $U=1$, the triples of marks $(1+\varepsilon,1-\varepsilon,-2)$ and $(1+\varepsilon,1-\varepsilon,-2+\varepsilon)$ have the same limiting cycle and the same double ribbon. | The first triple is a $(3,4)$ CI from a depressed cubic spectral polynomial. The second flat union has embedded length two at $p_\infty$. There the final summand in the evaluation module changes from $(\varepsilon t^6)$ to $(\varepsilon^2t^4,\varepsilon t^6)$, whose special fiber adds $k[\![t]\!]/(t^2)$. The Hilbert polynomials differ. |
| The fixed-$Q$ family $U=V\in\{1+\varepsilon,1-\varepsilon,2,3\}$ and the $V=1$ CI family given by $q^4-4q+3-\varepsilon$ both have Hilbert polynomial $16n-32$. | The doubled branch in the first limit lies in $Q$ and the second has a transverse ribbon at $q=1$. Their full weighted cycles differ. Four distinct branches on the fixed $Q$ give the matching genus without a proper $(4,4)$ pair. Both quartic equations would have to contain the quadric. |

For a scheme union $Z=\bigcup_i Z_i$ with finite gluing, the cokernel $E$ of $\mathcal O_Z\hookrightarrow\bigoplus_i\mathcal O_{Z_i}$ contributes $-\operatorname{length}E$ to $\chi(\mathcal O_Z)$. The December 6 digest records a more specific $(4,5)$ calculation of gluing length $48$, normal layer contribution $-27$ and finite point-scheme contribution $25$ for $3C_++2C_-$. Its layer definitions and proof were outside that recovery. The direct ideal and flag calculation for the pair is available in [Quartic–Quintic Pairs and Translate Weights](Quartic%E2%80%93Quintic%20Pairs%20and%20Translate%20Weights.md).

The Third Pass also preserves a proposed Hilbert-scheme comparison of the deepest torus collision with the actual CI realization image, and a directional ideal $(xy,sx^2-ry^2)$ indexed by $[r:s]$. The definitions and comparison of strata were incomplete in that recovery. The actual collision controls above use full family ideals and give separate evidence.

## Arithmetic genus, nearby fibers and cobordism

For a proper CI $Z$ of degrees $(a,b)$ with $ab=4m$, adjunction gives $\omega_Z=\mathcal O_Z(a+b-4)$ and $p_a(Z)=1+2m(a+b-4)$. If the arrangement is reduced with $m$ distinct normalized rational branches, then $p_a(Z)=1-m+\delta_0+\delta_\infty$. CI realization requires $\delta_0+\delta_\infty=m(2a+2b-7)$. On a fixed smooth quadric the system of class $(m,3m)$ contains a smooth general member, a union of $m$ translates on that quadric, and $mC$ as a divisor. Its arithmetic genus $(m-1)(3m-1)$ agrees with the CI genus exactly when $2(a+b)=3m+4$. The degree-$(4,4)$ example in the table shows the limitation of genus agreement.

Over a complex disk, the reduced central support of a singleton has the topology of $\mathbb P^1$, while the flat CI retains its arithmetic genus. For a specified proper family, nearby cycles on the special support recover the nearby cohomology with monodromy. The cone of the specialization map from the constant sheaf gives vanishing cycles. The local distribution of that cohomology can be studied using nearby fibers or a semistable model after suitable base change and modification. A pure torus orbit is a product over the punctured disk via the action, so its global cohomological monodromy is trivial. Local attachment and the comparison with actual carriers require more than that monodromy. The resolved graph in [Multiplicative to Additive Degeneration](Multiplicative%20to%20Additive%20Degeneration.md) is a concrete model with five separate tails in a genus-zero family. [SGA 7, Exposé XIII](https://grothendiecksga.com/read/sga7/en/13-2.html)

For the nodal control $C\cup R$ with $R$ smooth and connected and $d$ transverse intersection points, smoothing adds the graph contribution $d-1$ to the genus. Adjunction of a reduced proper $(a,b)$ CI of this form gives $d=4(a+b)-14$. The nodal picture has specified attaching points and smooth local branches. Over the reals the signs of local smoothings and the pairing of real branches carry further gluing data. A nonreduced singleton would need its own nearby-fiber comparison.

| Framework | Applicable comparison |
| --- | --- |
| Smoothing of multiple curves | Drézet's local maximal reducible deformation criterion applies to primitive double curves, which are Cohen–Macaulay curves locally embeddable in smooth surfaces with smooth reduction. It tests $H^0(C,L^\vee)\ne0$ for the associated conormal line $L$. An arbitrary transverse CI algebra requires additional hypotheses to use it. [Drézet, Theorem 3.2.7](https://arxiv.org/abs/1409.4175) |
| Nearby and vanishing cycles | Buchweitz–Greuel study smoothings of reduced complex curve germs. Motivic nearby cycles refine specialization in their own setting. Either use begins with a specified family. [Buchweitz–Greuel](https://portal.mardi4nfdi.de/wiki/The_Milnor_number_and_deformations_of_complex_curve_singularities) · [Guibert–Loeser–Merle](https://webusers.imj-prg.fr/~francois.loeser/GLM.pdf) |
| Algebraic or topological cobordism | The Levine–Pandharipande double-point relation uses two smooth transverse components and a correction over their intersection. A manifold cobordism needs specified boundary manifolds and gluing. The recovered expression $[D]=m[C]-m(2a+2b-7)[\mathbb P^1\to p]$ has an unspecified target and coefficient convention, so it remains a historical lead. [Levine–Pandharipande](https://arxiv.org/abs/math/0605196) |

## Sources

- `Mathematical Research Notes/Recovery - Cobordism and complete intersection degenerations.md`, DR05. December recovery supplement
- `Mathematical Research Notes/Roadmap - Families, cobordism and topology.md`, §12 of the roadmap. Symmetry of geometry
- `Mathematical Research Notes/STCI-context/Third Pass - Quartic limit, collision and gluing source context.md`, TP-I07, TP-I09 and TP-I10. Third Pass geometry
- `Mathematical Research Notes/Third Pass - Normal filtrations and invariant limits.md`, TP-I07–08. Third Pass inventory
- `research/arguments/torus/translated_quadric_collision_controls.md`, §§1–7 for contact, both actual $(6,8)$ pairs, the doubled quadric and the endpoint corrections. [Pinned repository argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/translated_quadric_collision_controls.md)
- `research/arguments/torus/quartic_hilbert_chow_limits.md`, full opposite limits of the exceptional $(4,4)$ pencil. [Pinned formula and proof](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/quartic_hilbert_chow_limits.md)
- `research/arguments/carriers/marked_conductor_on_coordinate_modifications.md`, exact flag control and original Artinian conductor. [Pinned argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/marked_conductor_on_coordinate_modifications.md)
- `research/results/isolated_shared_quadric_collision.md`, R-0140 and the degree-product minimum. [Pinned result](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/isolated_shared_quadric_collision.md)
- `research/results/sextic_single_spectral_quadric.md`, R-0091 and the one-mark scope. [Pinned result](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/sextic_single_spectral_quadric.md)
- `research/investigations/exceptional-endpoint-realization/index.md`, findings and hypotheses. [Pinned investigation](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/exceptional-endpoint-realization/index.md)
