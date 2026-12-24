# Common ambient translations of marked Chow configurations

Work over an algebraically closed field of characteristic zero. Keep the two endpoints ordered, distinguish component labels from marked-point labels, and retain the full Chow form as the cycle coordinate. The torus coordinates below are for the marked incidence and fan computations, not a replacement for the full Chow form or embedded structures. The [independent and diagonal intrinsic-torus quotients](marked_chow_configuration_boundary.md#1-quotient-tower-and-the-two-families) retain relative longitudinal positions; here we also divide by simultaneous ambient diagonal translation.

Source: December 22, 2026 research note `STCI-marked-quotients-and-fans.md` and accompanying integer verifier. The calculations address the open-torus quotient and the **coarse** fan comparison in two-label arity; neither the full embedded tower nor a weakly semistable refinement is asserted.

The external input is the normalized toric Chow quotient theorem of [Kapranov–Sturmfels–Zelevinsky, as reviewed by Di Rocco–Schaffler §3.1](https://doi.org/10.1007/s00209-022-03047-y): for a normal projective toric variety and a subtorus, the normalized quotient has the fan given by the common subdivision determined by the images of all source cones. Di Rocco–Schaffler, Proposition 3.7, gives deletion morphisms for diagonal quotients of powers of one projective toric variety. See also [Nabijou, Theorems 3.3 and 3.6](https://doi.org/10.1007/s00209-024-03608-3) for the stacky configuration fan and projected cone lattice description.

## 1. Two points and the endpoint symmetry

Put $D=(\mathbf G_m)^4/\mathbf G_m$, $H$ the subgroup of weights $(0,1,3,4)$, and $T=D/H$. The coordinates

$$
[1:r:Ur^3:Vr^4],\qquad q=U/V,\quad \eta=U^2/V,\qquad
U=\eta/q,\quad V=\eta/q^2
$$

exhibit $D$ as a torus with coordinates $(r,q,\eta)$. The inverse is integral. For $d=[d_0:d_1:d_2:d_3]$, the multipliers of $(r,U,V)$ are $d_1/d_0,d_0^2d_2/d_1^3,d_0^3d_3/d_1^4$. They are independent. Simultaneous translation on two copies therefore has quotient coordinates

$$
R=r_2/r_1,\quad A=U_2/U_1,\quad B=V_2/V_1,\qquad Q=A/B,\quad E=A^2/B .
$$

Here $E$ denotes a ratio of $\eta$ values. Reversing the four projective coordinates and dividing by the new first coordinate gives

$$
(r,U,V)\mapsto (U/(Vr),V^2/U^3,V^3/U^4).
$$

Consequently
$$
(R,A,B)\mapsto(A/(BR),B^2/A^3,B^3/A^4),
\qquad (R,Q,E)\mapsto(Q/R,Q,E^{-1}).
$$

The two endpoint coordinates $r=x_1/x_0$ and $\bar r=x_2/x_3=q/r$ are exchanged. In particular $R,\bar R=Q/R,E$ form an integral basis in which reversal exchanges the first two coordinates and inverts the last.

The component diagonal is $Q=E=1$. Its sublocus $R=1$ is the point diagonal. Their codimensions are two and three. On the former, reversal sends $R$ to its inverse. The family $(R,Q,E)=(c,1+t,1)$ with $c\ne0$ makes the distinction concrete. Its limit is a point collision precisely for $c=1$. Even the *position valuations* coincide for all these families. To see contact one needs residues or orders of differences.

There is no integral choice $R'=RQ^a E^b$ with $\iota^*R'=1/R'$ since $1+2a=0$. This explains why a product compactification using just one longitudinal coordinate can break symmetry. Both endpoint coordinates work without a square root.

## 2. Arbitrary incidence and the maximal extra quotient

Let $I$ index components, $J$ index marks, and $\pi:J\to I$ record incidence. Allow unmarked components. Set $L_K=\mathbf Z^K/\mathbf Z\mathbf1$ and $L_K^\vee=\ker(\mathbf Z^K\xrightarrow{\sum}\mathbf Z)$, both zero for the empty set. In the open ambient space $T^I\times\mathbf G_m^J$, keep diagonals for now. The effective diagonal quotient $X_\pi$ has

$$
N_\pi=(L_I\otimes N_T)\oplus L_J,\qquad
M_\pi=(L_I^\vee\otimes M_T)\oplus L_J^\vee .
$$

Indeed, subtract a common transverse pair and a common longitudinal coordinate, or dually require separately zero total exponents for $q,\eta,r$. The dimension for nonempty $I,J$ is $2(|I|-1)+|J|-1$. Without marks $H$ acts trivially. With one mark per component the dimension is $3(|I|-1)$. This quotients the residual common $T$ as well as the common $H$ of the repository's longitudinal tower.

Writing $(x_i,y_i,z_j)$ for the valuations of $(q_i,\eta_i,r_j)$ modulo constants, reversal is
$$
(x,y,z)\mapsto(x,-y,\pi^*x-z).
$$
All incidence-compatible deletions restrict these arrays. Characters pull back by extension by zero. Forgetting a mark while retaining its component loses one dimension if another mark remains. Forgetting a component with $k$ marks loses two transverse dimensions if another component remains and $\operatorname{rank} L_J-\operatorname{rank} L_{J\setminus\pi^{-1}(i)}$ longitudinal dimensions. Merging labels on their diagonal identifies both sets of marks on the new component. These operations commute with reversal. Reanchoring after a deletion divides by a new reference value.

**Criterion.** For a specified collection of subtori of coincidences and ratio characters, form the lattice generated by their defining characters in $M_\pi$. An additional translation subtorus preserves each coincidence locus and each specified ratio exactly when its cocharacter lattice annihilates this lattice. Indeed a translation preserves a subgroup if and only if it belongs to that subgroup. For a connected quotient one takes the saturated span on the character side. To keep reversal, require an invariant kernel, equivalently include reversed tests when finding the largest kernel. A map $f$ descends between chosen quotients exactly when $f_*(N_{K_{\rm source}})\subset N_{K_{\rm target}}$ for their kernel tori. This tests deletion and, on a diagonal, merger.

Keep all component diagonals. These force every extra translation to act purely longitudinally. Draw an edge between marks whenever their endpoint-normalized ratio must survive, or their point coincidence must be recognized on a permitted component diagonal. On a shared curve $r_b/r_a$ is the cross-ratio in the coordinate sending $(0,\infty,r_a)$ to $(0,\infty,1)$. For different curves it is a comparison in the common ambient frame. It becomes that cross-ratio when the curves merge. Ordinary four-point ratios on one curve follow from these ratios. A comparison in the opposite frame is $q_{\pi(b)}r_a/(q_{\pi(a)}r_b)$.

The largest extra kernel is one common scaling per connected block of the graph, modulo overall scaling. Its dimension for nonempty $J$ is the number of blocks minus one. Any subtorus of this kernel works at a fixed level. For a system, apply the preceding map test. In particular,

* Allow all mergers with all marks retained. The graph is connected and **no further positive-dimensional translation quotient survives**. Already the point diagonals force this, even if ratios are only requested after merger.
* Keep only comparisons internal to each original component. For $b$ marked components one may remove $b-1$ relative scalings. The longitudinal character lattice becomes $\bigoplus_i L_{\pi^{-1}(i)}^\vee$. This commutes with deletions. A merger of two marked components requiring cross-comparisons fails the map test. In the two-point example it identifies every $c$.
* With only component data, forget all longitudinal positions. With only spectral ratios, further transverse translations are possible, at the cost of component coincidence. The four pencil ratios together recover all transverse comparisons because $q,\eta$ are a basis. The two contact pencils $U,\alpha=1/(q\eta)$ alone have index two and miss the simultaneous sign change in $(q,\eta)$.

These conclusions concern translation subtori of the specified ambient configuration torus. They do not classify birational automorphisms or automorphisms of expanded boundary components.

## 3. Why twelve rays occur

Use $(x,y)=(\nu Q,\nu E)$ for differences and the same axes for a single $(q,\eta)$. A valuation $(p,s)$ of $(U,V)$ becomes $(p-s,2p-s)$. Write $\pm D_0$ for the union of a set of vectors and their negatives. The rows below are sets of primitive ray generators.

| Model | Rays | Count |
|---|---|---:|
| Single Chow surface $S$ | $D_0=\{(1,2),(-1,1),(-1,-1),(1,-2)\}$ | 4 |
| Two transverse labels on $S$ modulo $T$ | $\pm D_0$ | 8 |
| Four-pencil surface $S_8$ and its two-label diagonal quotient | $\pm\{(1,0),(0,1),(1,1),(1,-1)\}$ | 8 |
| Common refinement $\Sigma_{12}$ | $\pm\{(1,0),(1,1),(1,2),(0,1),(-1,2),(-1,1)\}$ | 12 |

For any complete surface fan $\Sigma$, the projected product cones are differences $\sigma_2-\sigma_1$. Their boundary rays can only come from $\pm\Sigma(1)$, and taking one cone zero forces each such ray. This proves the surface rows. The two eight-ray fans are incomparable. The common refinement of the *single* Chow fan with $S_8$ has only ten rays: it lacks $(-1,\pm2)$. The twelve-ray base concerns two transverse labels. The [single-orbit multigraded Hilbert surface](single_orbit_hilbert_surface.md#the-six-systems-and-the-hilbert-fan) identifies the ten-ray refinement as the full rank-two toric Hilbert scheme with its six compatible quotient systems. The [four-label chain tower](free_mark_chain_tower.md) uses only common intrinsic longitudinal scaling; its auxiliary curve and deletions differ from this relative ambient quotient. All successive determinants in the last row are one. The involution is reflection in the $x$-axis. Label exchange is central inversion. In particular, the two symmetries are distinct.

### Six-character presentation of the coarse fan

The December 23 chat excerpts (17:56–19:05 UTC) describe a zonotope
$P_{12}=\sum_{i=1}^6[0,m_i]$, for the exponent vectors of
$U,V,V/U,V/U^2,V^2/U^3,V^3/U^4$. This is another presentation of
the **coarse** fan in the table: in the integral $(q,\eta)$ basis
these characters are $\eta/q,\eta/q^2,q^{-1},\eta^{-1},
(q\eta)^{-1},(q^2\eta)^{-1}$, whose unsigned kernel rays are exactly
$\Sigma_{12}(1)$. Changing signs of character exponents just translates
the zonotope. The normal fan of a sum of segments is the common
refinement of their normal fans, by the usual normal-cone rule for
Minkowski sums.

In the source's symmetric local notation put $y=q^{-1}$ and
$t=\eta^{-1}$; then the same six character directions are $y$ and
$r_k=ty^k$ for $-2\le k\le2$ (two of the previous characters are
inverted). Reversal exchanges $r_k$ with $r_{-k}^{-1}$ and fixes $y$.
The reported progression equations $r_ir_j=r_hr_l$ for $i+j=h+l$
hold on this torus. With the specified common ratio $y=Y_1/Y_0$,
write $r_k=R_{k,1}/R_{k,0}$. The four consecutive trilinear equations
$$Y_0R_{k+1,1}R_{k,0}=Y_1R_{k+1,0}R_{k,1}
\qquad(-2\le k\le1)$$
give the relation on the dense torus, not automatically its
scheme-theoretic graph closure on boundary charts. The two quartic
net maps are the existing $[1:U:Uy]$ and
$[1:V^2/U^3:yV^2/U^3]$ from the single-orbit Hilbert account.
The source's proposed elementary four-point maps and their
stable fiber-product refinement are a separate
[marked-curve comparison](stable_marked_test_curve_pullback.md).
This six-ratio model refines the
[single-orbit Hilbert fan](single_orbit_hilbert_surface.md#the-six-systems-and-the-hilbert-fan);
it does not identify that ten-ray Hilbert surface with the twelve-ray
relative base. For a selected single-orbit graph one may pull back
its graded-flat universal ideal along the toric refinement; that
base change does not supply the universal embedded marked or CI family.
The [stable-tree comparison](fixed_endpoint_tropical_forgetful_fibers.md#six-character-markings-and-projected-trees)
records the unresolved finer boundary and collision questions.

### Marking first forces precisely this common refinement for a specific Chow tower

Start with $Y=((\mathbf P^3)^2//_{\rm Ch}D_{\rm diag})^\nu$. Its dense torus is the marked pair quotient. Then form the normalized Chow quotient of $Y$ by the remaining **relative** $H$, which forgets the longitudinal comparison. This second operation produces a base for the marked family. It is not a proposed identification of marked objects.

**First stage.** In $\mathbf R^4/\mathbf R\mathbf1$, the fan of $Y$ orders the four relative heights $h_i$. To see this, let $I_0,J_0$ be nonempty sets of required minima in the first and second projective factors. A difference $h=b-a$ is possible precisely when
$$
\max_{j\in J_0} h_j\le \min_{i\in I_0} h_i .
$$
For sufficiency choose $c$ between them, $a_k=\max(0,c-h_k)$ and $b_k=h_k+a_k$. For singletons this gives every comparison. Thus one gets the $A_3$ braid fan with 24 chambers and 14 rays, the nonempty proper subset indicators modulo constants.

**Second stage.** The projection of a height vector is
$$
h\mapsto (h_1+h_2-h_3-h_0,\ 2h_2-2h_1-h_3+h_0).
$$
Singletons project to $D_0$ and triples to its negative. The pairs $01,02,03$ project respectively to $(0,-1),(0,3),(-2,0)$ and complements give the opposites. In dimension two, overlaying the projected cones adds exactly the nonzero projected ray directions. Therefore
$$
\operatorname{Fan}((Y//_{\rm Ch}H_{\rm rel})^\nu)=\Sigma_{12}.
$$
The direct quotient of the original product straight to the same transverse torus gives just $\pm D_0$, by projecting its eight rays. The torus quotients agree and their boundary models differ.

**Evaluation graph check.** Replacing $\mathbf P^3$ by the [normalized evaluation graph $W$, equations (6)–(7)](chow_quotient_fan_and_blowup_comparison.md#5-the-normalized-graph-fan-and-its-two-global-endpoint-sections) gives 44 rays in the marked diagonal quotient and again exactly $\Sigma_{12}$ after the relative quotient. The [integer calculation](../../computations/verify_stci_marked_fans.py) checks this by overlaying sectors, using the eight rays and twelve maximal cones of equations (6)–(7). It was replayed successfully over the integers and checks the ray counts, endpoint reversal, both projected ray sets and the crossing lattice below. In dimension three every boundary facet of a projected product cone is covered by sectors generated by two of its projected rays. Such sectors come from a same-factor two-face (the fans here are simplicial) or from one ray in each factor. Each sector is itself a projected cone. Consequently the overlay rays are the signed original rays and the intersections of noncoplanar sectors lying inside both. Coplanar overlaps introduce only existing endpoints. The script tests membership by oriented cross products and projects the result. This is an equality of coarse transverse fans only.

**Where integral indices remain.** In the $\mathbf P^3$ model set $t=\nu R$. The heights are
$$
0,\quad t,\quad 3t+y-x,\quad 4t+y-2x .
$$
In pairs $01,02,03,12,13,23$ the six crossing positions are
$$
0,\quad (x-y)/3,\quad (2x-y)/4,\quad (x-y)/2,\quad (2x-y)/3,\quad x.
$$
Their order changes on the six lines of $\Sigma_{12}$. Over an open chamber the crossing graphs have integral lifts simultaneously precisely when $x-y$ is divisible by six and $2x-y$ by twelve. The congruence sublattice has index 72. This is the crossing-lattice index of the marked-pair projection; it is neither the generic isotropy order of the dense torus nor the index-two phenomenon of the four-pencil scaffold. Full comparison of projected cone lattices with the evaluation-graph model is not made here. A smooth coarse base alone does not establish reduced fibers.

## 4. More labels and deletion

For a complete projective surface fan $\Sigma$, write $\mathcal Q_I(\Sigma)$ for the overlay of images of $\Sigma^I$ in $L_I\otimes N_{T,\mathbf R}$. The four-pencil configuration fan is $\mathcal Q_I(\Sigma_8)$, since the translates of the four kernel lines are exactly the scaffold. The unmarked Chow version is $\mathcal Q_I(\Sigma_S)$. Then $\mathcal Q_I(\Sigma_{12})$ refines both. Every coarse source cone is a union of refined cones, so the same holds for its image. Equality with the smallest common refinement is not assumed for larger $I$.

For a complete arrangement of lines through zero in a plane, translating its lines to each position $p_i$ gives an explicit base fan. Compare offsets of parallel lines and test concurrence for every triple of distinct directions. These tests suffice because the feasibility of any system of closed half-plane inequalities in the probe is determined by nonnegative minimal dependencies of their normals, supported on at most three normals. Conversely each circuit inequality is a projection of a union of sign cones. For the four pencils this includes $y_j=x_i+(y_k-x_k)$, with three different labels allowed. Thus simply pulling back pair fans loses information.

A concrete marked model on $N_\pi$ is the common refinement of the pullback of $\mathcal Q_I(\Sigma_{12})$ and the braid fans comparing across marks each of the six projective coordinate ratios. In formulas, let
$$
\ell_j=(0,z_j,3z_j+y_{\pi(j)}-x_{\pi(j)},4z_j+y_{\pi(j)}-2x_{\pi(j)}).
$$
For each $a<b$ order the values $\ell_{jb}-\ell_{ja}$ over $j$. These comparisons include both endpoint ratios. The resulting fan is complete and pointed because the transverse fan and the $01$ comparisons together separate every direction. It is invariant under endpoint reversal. Deletions act torically by Prop. 3.7 on the first factor and by dropping entries in the orders on the others. Over transverse valuation zero the fiber fan is the usual longitudinal braid fan. If one wants all ambient Chow coordinates, refine also by the pullback of the marked diagonal Chow fan for $W^J$ using the incidence evaluation map. Deletions still act torically. None of these assertions identifies a forgetful family with the universal expansion, or establishes flatness.

The full comparison of iterated marked Chow quotients in larger arity, their stack indices, and the resolution of interior collision diagonals remain open. A toric subdivision at infinity cannot record the differing approaches to an interior point collision. Thus neither hübschness nor realizability by two actual projective equations follows from the quotient geometry.


## Relationship with actual realization

A simultaneous ambient diagonal translation acts by projective automorphism on
actual homogeneous pairs, so realization and multiplicities descend on the
relative open configuration torus. For any comparison mark $p_0$, the normalized
first moment $M_1/q_{p_0}$ is translation invariant (the absolute moments
are not). Sole support lies on the component diagonal. The action also
transports the [paired endpoint conductors](paired_endpoint_conductor_duality.md)
and the [joining-line test](paired_endpoint_conductor_line.md), because the
endpoints and joining line are invariant. Their ranks are invariants of the
actual-source quotient, not determined by its cycle coordinates or coarse fan.
No new CI obstruction follows from the fan calculation; the deletion maps concern configurations, not a guarantee of preservation of CI realizability or moment balance.

**Scoped review (2026-12-23).** Independent constructive review reconstructed
the quotient and the two-stage coarse fan comparison and replayed the verifier,
correcting the single-component common refinement to ten rays. The integer
catalogue is exact at two labels. Higher-arity comparisons, stack indices and
boundary realization remain research questions.
