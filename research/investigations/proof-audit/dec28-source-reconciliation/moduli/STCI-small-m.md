# The first four labels of the translated-quartic problem

Throughout, \(m\) counts all ordered labels before taking the diagonal two-torus quotient. Work over an algebraically closed field of characteristic zero, with the trivial valuation. Use
\[
 C_{u,v}=[s^4:s^3t:u st^3:v t^4],\qquad
 q=u/v,\quad \eta=u^2/v,\quad \chi_j=\eta q^j.
\]
For a set of primitive character directions \(D\), write \(U_m(D)\) for the quotient of \(T^m\) by simultaneous translation after removing every equality \(\chi(p_i)=\chi(p_j)\) for \(\chi\in D\) and \(i\ne j\). Inversion of a character leaves its exclusion unchanged. The original list is
\[
 D_6=\{q,\chi_{-2},\chi_{-1},\chi_0,\chi_1,\chi_2\}.
\]
We examine two separate questions.

* **Positions.** For which lists can all single deletions be flat between intrinsic schön compactifications?
* **Schemes.** On the original six-character open, how much extra information is required for flat limits in the Hilbert scheme of the embedded unions?

The first question has a sharp answer through four labels for spanning subsets of this list. The small-label deductions and the endpoint graph calculation below are arguments for this problem. The cited general results provide the compactification and Hilbert scheme tools. The second calculation describes the closure of the generic reduced unions over the distinct-position open. It does not classify arbitrary schemes supported on a repeated cycle.

## 1. What survives through four labels

| Test | Result |
|---|---|
| Two labels | The space is the single ratio surface. Its only deletion target is a point. |
| Three labels | Four of the six directions can be retained with all three deletions flat. No five work at the original identity levels. |
| Four labels | Three directions already force infinitely many rays if even two different deletions are flat. |
| Symmetric flat intrinsic schön system through four labels, among spanning subsets | Precisely a pair of characters forming an integral basis. |

The fourth-label obstruction in §2 survives **arbitrary further very affine shrinkings** that retain the three comparisons on all pairs and admit the stated deletion maps. We allow distinct finite fan refinements for the two targets. We do not claim this for stacky models, other compactifications, or a single chosen projection.

### The positive model from the paper

An integral basis gives torus coordinates. Labelled configurations on each axis, with 0 and infinity fixed and scaling divided out, give
\[
 U_m(D)=M_{0,m+2}^2,\qquad P_m=\overline M_{0,m+2}^{\,2}.
\]
These opens are hübsch, with flat deletions and fibers embedded in products of stable toric fibers, by the type D case of [Hacking–Keel–Tevelev, Theorems 1.11 and 1.18](https://arxiv.org/pdf/math/0702505). The two axes may be \(u,v\), as in *STCI-moduli.pdf*, pp. 2–3. There is no change of variables of finite degree in this example.

Three moving labels still have a tail cross ratio that all pairs forget. For \(m\ge4\), all triple restrictions together give a closed embedding, hence so do all single deletions. On each axis retain the two anchors in every restriction. The triples supply every four-point map containing infinity. For a missing quartet, add infinity and use the four maps on that five-set retaining infinity. In coordinates they are \(x,y,y/x,(y-1)/(x-1)\), whose joint graph is the blowup of \((\mathbf P^1)^2\) at \((0,0),(1,1),(\infty,\infty)\), the five-point space. This recovers all quartets, so [Giansiracusa–Gillam, Theorem 1.3](https://arxiv.org/pdf/1103.4661) applies. The tropical support is recovered from triples since every minimum-twice triangle condition occurs in a triple.

## 2. The obstruction at infinity for four labels

Here is the argument independently of any calculation at the finite arrangement vertices. We use three elementary properties of intrinsic schön compactifications.

1. A valuation of the positions is a point in \((\mathbf R^2)^m/\mathbf R^2\). Lift it to the intrinsic tropicalization by giving each Laurent polynomial unit the minimum of its monomial weights. This is realized by generic leading coefficients. For a very affine open inside a torus, the irreducible Laurent factors of units are themselves units, by unique factorization on the torus. Thus a finite list of such polynomials together with the original torus coordinates suffices. This lift is compatible with deletion, which on the original tori is a split projection.
2. For any compared ratio \(r=\chi(p_i/p_j)\), the pair of coordinates \((\nu r,\nu(r-1))\) lies on the tropical line with three rays. A convex cone there lies on one ray. If both coordinates vanish at a relative interior point, both vanish throughout the cone. In particular an equality of the two position weights for \(\chi\) in the generic lift is preserved on the whole cone containing the lift in its relative interior. If these constraints force the positions onto one nonzero ray, that cone is itself one-dimensional. Indeed a direction in its span fixing the positions could be varied with both signs near the given point. No additional polynomial weight can vary this way at its lower bound.
3. An extending deletion respects the fans. One can assume fan compatibility directly, or deduce it from smooth multiplication. Fix a point of a source orbit stratum. For every integral weight in the relative interior of its cone take a toric arc of that weight ending at this point. Smooth multiplication lifts the arc through the identity and the chosen point. The torus factor has valuation zero, so the other factor is an arc in the compactification with the required valuation and center. The images of these arcs have one common center. Thus the relative interior maps into a single target cone's relative interior. Further, flatness forces each source ray with nonzero image to map onto a target ray. A divisor of the sixfold mapping into codimension at least two in the fourfold would give a fiber of dimension at least three. Orbit strata have their expected dimensions by flatness of multiplication. See [Tevelev, §2](https://arxiv.org/pdf/math/0412329) and [Luxton–Qu, §2](https://arxiv.org/pdf/0902.2009).

Choose rational linear coordinates in the valuation plane making the three character kernels horizontal, vertical and diagonal of slope one. This is a choice of coordinates on the real fan, with no unimodularity assumption. In the following displays the points denote valuations, and the weights in the intrinsic torus are the generic lifts of item 1.

Keep \(A=(0,0)\) and \(B=(1,0)\). Consider the two deletions from \(ABCD\) to \(ABC\) and \(ABD\).

* The triple with \(C=(0,0)\) gives a ray. Equality in two directions forces \(C=A\), and the horizontal condition fixes the direction of \(AB\).
* Suppose the triple with \(C=(0,k)\) gives a ray. Set \(D=(1,k+1)\). In the four-label cone, the \(ABC\) projection is constrained to the known ray. The vertical through \(B\) and diagonal through \(C\) then determine \(D\). Thus this four-label weight gives a ray. Flatness of forgetting \(C\) forces the triple with \(D=(1,k+1)\) to give a ray.
* In another four-label valuation keep that \(D\), and take \(C=(0,k+1)\), using the vertical through \(A\) and the horizontal through \(D\). The same argument, forgetting \(D\), forces the next \(ABC\) ray.

Induction gives infinitely many rays with distinct normalized heights \(k\). A finite fan is impossible. This is an obstruction even if the three-label problem has already been resolved and even if we impose no condition on deletions to two labels.

### Why the pair must be an integral basis

Now take just two independent primitive characters, of determinant of absolute value \(d\). In their coordinates the position lattice is
\[
 \Lambda=\{(x,y)\in\mathbf Z^2:y\equiv kx\pmod d\},\qquad \gcd(k,d)=1,
\]
by primitivity. Suppose a symmetric flat system exists through four labels. A third direction in the two-label fan on generic position weights would give the same induction as above. Indeed the regular projections to pairs force that direction wherever it occurs, and the other two directions come from the comparison axes. Symmetry allows both orientations. Thus the positive quadrant of generic position weights is unsubdivided.

If \(d>1\), the pair cone has primitive generators \((d,0),(0,d)\), spanning a sublattice of index \(d\) in \(\Lambda\). Its orbit stratum on the pair surface is singular by smooth multiplication and descent of regularity. On the triple take
\[
 p_0=(0,0),\qquad p_1=(x,y),\qquad p_2=(0,y),\qquad x,y>0.
\]
The two comparison equalities constrain the smallest cone at every such generic lift to lie in that two-dimensional quadrant. The positive sign conditions hold throughout its relative interior. Any subdivision in its interior would give a ray projecting into the interior of the pair cone, contradicting flatness. The lattice on this triple cone requires both \(x,y\) divisible by \(d\), so its cone is regular. The difference-unit coordinates add no index, since they are integral linear functions on this sign cone. Thus a regular source point would map flatly to a singular target point, contradicting [Stacks, Lemma 10.110.9](https://stacks.math.columbia.edu/tag/00OF). This rules out \(d>1\).

In particular the two leading endpoint characters \(u=\eta/q\) and \(u'=1/(q\eta)\) have determinant of absolute value two. Keeping just these as comparisons does not supply the flat intrinsic tower through four labels. The pair \(u,v\) has determinant of absolute value one.

## 3. What is possible at three labels alone?

Keep the four directions
\[
 D_4=\{q,\eta,\eta/q,\eta q\}.
\]
The two-label surface uses the smooth eight-ray fan of their kernels, with blowups at \(e=(1,1)\) and \(\delta=(-1,-1)\). These are all vertices of the identity-level arrangement. Four branches meet at \(e\). At \(\delta\) the two diagonal characters meet, and blowing up is a subdivision of an ordinary crossing. The two vertices form a subgroup.

Here are details of the source fan check. Start with the sign and maximum-basis fan of the three-ratio arrangement \(b=ac\), as in §4 of *STCI-very-affine-one-and-two-marks.md*. The argument applies verbatim to any spanning subset. At nonzero original valuation fix the sign cones. At positive excess weight over the minimum monomial weight, the active differences are linear in formal logarithmic parameters. Every initial degeneration is a product of a smooth open in a union of torus cosets and a linear initial space with its coordinate hyperplanes removed. This gives schönness by [Helm–Katz, as stated in Proposition 9.8](https://arxiv.org/pdf/1508.01179). The sign cones and the cones of fixed maximum bases of the active forms fit along their faces by restriction to the surviving positive flat. We can subdivide the three-label fan along the pullbacks of the double-vertex cuts for all three projections simultaneously by [Luxton–Qu, Theorem 1.5](https://arxiv.org/pdf/0902.2009).

A sign ray maps to zero or to a sign ray in each block, since the common sign fan is centrally symmetric in dimension two. Its unconstrained leading coefficients prevent a point image. A positive ray after the cuts has uniform weight on the active set. To see this, the maximum-basis cones are specified by order comparisons from single basis exchanges. The added cuts are also comparisons within blocks. Distinct positive values can therefore be varied independently in a small interval. At uniform weight the free scalings are one per connected component of the linear matroid, with the two weights at a double vertex identified by the cut. On a ray these identifications connect the whole active set. This uses the matroid polytope dimension formula of [Feichtner–Sturmfels, Proposition 2.4](https://arxiv.org/pdf/math/0411260).

If a block is at a vertex, the joint normal space maps onto its tangent plane. Thus the open divisor maps dominantly to the corresponding exceptional line. If the first block is inactive the other two blocks are independent and the cuts do not link them. If the first block has just one active character, any connecting relation must express that character in the spans of both remaining blocks. A rank-one block then permits variation along its kernel. If both are rank two the ratio of their vertices is a vertex, ruling out a singleton. Hence no divisor maps to a point. The schön fourfold is Cohen–Macaulay by smooth multiplication and toric local models, so equidimensionality over each smooth surface gives flatness.

For sharpness, simultaneous flatness requires ratios of vertices lying on an excluded level to be vertices. Every vertex first requires its uniform ray on the pair surface, by taking two identical ratios equal to that vertex and the third equal to \(e\). The common character triangles through \(e\) link the full spanning arrangement. Given two vertices and a singleton ratio, the two required vertex rays force equal weights in each of those blocks. A relation expressing the singleton in bases of the two blocks ties their weights together in the canonical fan. This forces a source ray mapping to the singleton point. The necessity of the canonical fan follows from [Hacking–Keel–Tevelev, Theorem 1.10](https://arxiv.org/pdf/math/0702505) and the stabilizer criterion in [Luxton–Qu, Theorem 2.14](https://arxiv.org/pdf/0902.2009). In the sign and maximum-basis fan the stabilizer dimensions are the free original valuation dimension plus the number of connected components in the linear initial matroid, exactly the cone dimension. See also the detailed vertex argument in *STCI-tropical-fourteen-point-base.md*, §5.

Write \([r,s]=(\xi^r,\xi^s)\) for a primitive twelfth root \(\xi\). Each row gives vertices with singleton ratio for the indicated five directions. Reflect \(q\mapsto q^{-1}\) for the missing negative indices.

| Omit | First vertex | Second vertex | Singleton direction on their ratio |
|---|---|---|---|
| \(q\) | \([3,6]\) | \([6,6]\) | \(\chi_0\) |
| \(\chi_2\) | \([6,0]\) | \([6,6]\) | \(q\) |
| \(\chi_0\) | \([4,4]\) | \([4,8]\) | \(q\) |
| \(\chi_1\) | \([3,6]\) | \([4,4]\) | \(\chi_2\) |

The first row also works with all six. This proves the maximum of four among the six original identity comparisons at the three-label step.

## 4. A four-label relation that triples miss

For this calculation return to \(D_6\). Take the following special positions, in \((q,\eta)\) coordinates, with \(t=2\):
\[
 A=(1,1),\quad B=(t,1),\quad C=(1,t^2),\quad D=(t,t^2).
\]
Exactly one comparison is active on each edge. Orient edges alphabetically. Write \(r_{IJ}\) for the active character evaluated on \(p_J/p_I\). The horizontal edges use \(\eta\), the vertical edges use \(q\), and the diagonals \(AD,BC\) use \(\chi_{-2},\chi_2\). Direct multiplication gives the identity
\[
 r_{AB}r_{CD}r_{BC}=r_{AC}^{\,2}r_{BD}^{\,2}r_{AD}.
\]
The six logarithmic differentials have rank five. A relation at any vertex uses all three incident directions if it uses any, since each pair is independent. This propagates through the graph, so every proper subset of the six forms is independent. The four positions form a one-dimensional intersection layer modulo translation.

This gives two failures.

1. **Tropical linear slice.** Give all original coordinates weight zero. Give five active differences weight two and one weight one, with all other differences of weight zero. Every triple realizes its assignment, since the three relevant forms are independent. The full assignment violates the identity by its term of lowest order. Thus the intersection of the product of triple tropicalizations with the linear restriction space is strictly too big. This conclusion concerns supports and survives fan subdivision.
2. **Canonical compactifications.** The uniform positive ray gives a divisor with open normal fiber \(\mathbf P^4\) minus six hyperplanes. The canonical triple models encounter three independent ordinary crossings, so all this direction data is forgotten. This particular loss depends on the compactifications. Refining the triples can recover ratios locally, but §2 still prevents simultaneous flatness globally.

The example is a direction arrangement of the kind studied using wheels by [Martin](https://arxiv.org/abs/math/0302106). The minimum-twice test for linear circuits is discussed by [Yu–Yuster](https://arxiv.org/abs/math/0611579).

The same failure of the tropical slice occurs at five labels. Take the center \((0,0)\) with cyclic rim
\[
 (0,1),\ (-1,0),\ (1,-2),\ (1,1)
\]
in exponent coordinates, meaning \((r,s)\) denotes \((2^r,2^s)\). The active comparisons are exactly the four spokes and four rim edges. The rim diagonals have slopes \(-3,1/2\) outside the list. There is a nonzero common scaling displacement in the eight-dimensional space modulo translation. Hence the eight forms are dependent. At each rim vertex the three incident directions are distinct, forcing the dependence to use every edge. The rank is seven. As before every deletion misses the relation.

In fact there is no fixed cutoff on the number of labels needed for the tropical support with all six comparisons. For \(m=2n\), \(n\ge3\), take cyclic indices and multiplicatively independent scalars \(z_i\). Use
\[
 P_i=((z_i z_{i+1})^{-1},z_i),\qquad
 Q_i=((z_i z_{i+1})^{-1},z_{i+1}).
\]
Each \(P_i\) agrees with \(Q_i\) in \(q\), with \(Q_{i-1}\) in \(\eta\), and with \(Q_{i+1}\) in \(\eta q\). There are no other equalities, by comparing the exponent pairs \((1-j,-j)\) and \((-j,1-j)\) on adjacent indices. Each direction is a perfect matching. The product of the first two matching ratios equals the product of the third, all oriented from the \(P\)'s to the \(Q\)'s. Trivalence and connectedness force every edge into the unique linear dependence. As above, the weight assignment that violates this dependence passes every proper deletion.

## 5. The embedded unions have their own four-label modification

Now keep **all** six comparisons distinct on every pair, including in the special fiber. Over this open define \(G_m\) to be the scheme-theoretic graph closure of the generic reduced union and all its nonempty subunions in the product of their ordinary projective Hilbert schemes, retaining the positions. We take the generic Hilbert polynomials. Work in an ordered frame, or normalize one label and transport the embedded ideals. No repeated support is involved.

Define the two endpoint lists
\[
 (U_i,V_i)=(u_i,v_i),\qquad
 (U_i',V_i')=(v_i^2/u_i^3,v_i^3/u_i^4).
\]
At either endpoint both coordinates separately distinguish the labels. Write \(Z_0,Z_\infty\) for the loci where the respective list of four points is collinear in its affine plane.

**Description over this open.** For \(m\le3\) the graph equals the position space. For \(m=4\), with \(U=U_4(D_6)\),
\[
 G_4 \simeq \operatorname{Bl}_{Z_0}U
       \mathbin{\times_U}\operatorname{Bl}_{Z_\infty}U .
\]
Both centers are smooth of codimension two and they meet transversely. The four individual deletions \(G_4\to G_3\) are flat. All proper embedded Hilbert limits together leave the following exact fibers.

| Position of the four endpoint points | Fiber |
|---|---|
| Neither list collinear | A point |
| Just one list collinear | \(\mathbf P^1\) |
| Both lists collinear | \(\mathbf P^1\times\mathbf P^1\) |

### Evaluation by weight

At zero write \(z=1\) in \([z:x:y:w]\). The branches are \(y=U_i x^3, w=V_i x^4\). In parameter weight \(d\) the homogeneous kernel is the kernel of the evaluation columns
\[
 (U_i^a V_i^b)_i,\qquad 3a+4b\le d,
\]
because the monomial is \(x^{d-3a-4b} y^a w^b\). The reversed chart gives the primed list. The two charts cover all supports of the flat limits, since the limiting cycle is the indicated union and a limit of the incidence stays on that union, and on their overlap the translates are disjoint. Graded kernels are the local form of the Hilbert construction. Compare [Haiman–Sturmfels](https://arxiv.org/abs/math/0201271).

For one or two labels every rank is constant. For three labels the generic kernels at weights 4 and 5 are zero even when the special points become collinear. Their graph extensions are therefore zero. From weight 6 onward \(1,U,U^2\) are independent everywhere. This proves the graph assertion for three labels. A collinear triple acquires embedded length two at that endpoint in the generic-polynomial limit.

For four labels the generic kernels through weight 6 are zero. From weight 9 onward the four columns \(1,U,U^2,U^3\) guarantee full rank. Only weights 7 and 8 can carry additional choices. Define
\[
 \lambda(h)=\sum_i\frac{h_i}{\prod_{j\ne i}(U_i-U_j)} .
\]
This extracts the cubic coefficient of the degree-at-most-three interpolant of \(h\) in \(U\). Modulo \(1,U,U^2\) the remaining row at weight 7 is
\[
 [\lambda(V):\lambda(UV)] .
\]
Writing \(V=c_0+c_1U+c_2U^2+c_3U^3\) on the four points, the entries are \(c_3,c_2+(\sum_i U_i)c_3\). Their ideal is precisely \((c_2,c_3)\), the ideal of collinearity. Thus the graph at weight 7 is the blowup as a scheme. Weight 8 adds \(\lambda(V^2)\), already in this ideal, so its kernel extends on exactly the same blowup. The two projective entries above are understood in a fixed frame, with the natural change under rescaling.

For the scheme assertion, extend each kernel as just described on the fiber product of the blowups. The quotients in each weight are locally free. The ideal inclusions under multiplication hold on the dense generic locus and hence everywhere on this integral model. The resulting graded algebra is flat as a direct sum of locally free modules. The two endpoint charts glue to the same union off the endpoints by flatness and equality generically. Each chart is supported on the corresponding branches since the product of their ideals vanishes on the generic family and hence on its flat extension. One therefore glues with the empty subscheme on the complement of the union as well. Conversely the universal family on the graph is invariant under the longitudinal torus, since it is so generically and the graph is integral. The weight-7 piece of its affine coordinate quotient is a finite flat summand and recovers the displayed projective coordinates at each end. These constructions are inverse by equality on the dense open. The following transversality calculation justifies integrality of the fiber product.

### Both endpoints, and flatness of deletion

Use \(q_i=u_i/v_i\) and \(h_i=1/v_i\). The primed first-to-second coordinate ratio is also \(q_i\), and \(1/V_i'=q_i^4/h_i\). Because the \(q_i\) are distinct, the collinearity equations become
\[
 h_i=A+Bq_i,\qquad q_i^4/h_i=C+Dq_i.
\]
Here \(A,B,C,D\) are coefficients, with each pair uniquely determined by the first two points of the corresponding list. Each center is smooth. At a common point the four \(q_i\) are the distinct roots of
\[
 Q^4-(A+BQ)(C+DQ)=0.
\]
They are simple, so the combined incidence is smooth of the expected dimension by the Jacobian criterion. The same computation descends under the free torus quotient. For a nonempty example use \((A,B,C,D)=(1,1,1,2)\), whose quartic has discriminant \(-331\). All six characters separate the four roots. In particular \(\eta_i^2=(1+2q_i)/(1+q_i)\) separates them.

Fix any three labels in a common frame. The fourth position varies on a smooth surface. Collinearity at one end imposes a line condition on the fourth point if the retained three are collinear there, and is otherwise impossible. Over that curve the new fiber is a projective line. Both conditions together allow at most one possible fourth position by the quartic equation. Its fiber has dimension two. Thus every fiber of each deletion has dimension two. The source is smooth by the transverse blowup description, and the target is smooth. [Miracle flatness](https://stacks.math.columbia.edu/tag/00R4) proves flatness. Joint reconstruction fails precisely on the two centers, because the proper subgraphs are determined by their positions.

### Two calculations that separate the questions

For a reduced union, each endpoint normalization defect is the sum of the weights where independent columns first enter, counted with multiplicity. This is the sum over \(d\) of the codimensions of the evaluation images in \(k^m\). For the four-label rectangle of §4 the two determinants of \((1,U,V,U^2)\) are \(-27/4\) and \(-27/1024\). Every three-row minor of \((1,U,V)\) is nonzero at both ends, and both leading coordinates separate the labels. Thus even though the rectangle lies outside the comparison open, the union and every subunion have generic Hilbert polynomials there and are flat locally. The four-label polynomial is \(16n+4-2(3+4+6)=16n-22\). The lost projective four-space of directions makes no difference to these embedded limits.

Conversely take the four distinct positions \((u_i,v_i)=(i,i+1)\), \(i=1,2,3,4\). Every comparison is distinct, but the first endpoint list is collinear. At the opposite endpoint the four-column determinant is \(339917/3981312\) and all three-row minors of the first three columns are nonzero. The generic-polynomial limit has an embedded contribution of length five at zero, one in each weight from 4 through 8. The unique pure union has polynomial \(16n-17\).

For \(c=0,1\), use the families \(v_i=i+1+s(i^3+c i^2)\), keeping \(u_i=i\). Write \(L=w-xy-x^4\) and \(P_I=\prod_{i\in I}(y-i x^3)\) on \(z=1\). Each triple has the same flat limit
\[
 (P_I)+L(x^2,y,L).
\]
The two full limits have ideals
\[
 (P_{1234})+L\big(x^5,\ y-(10+c)x^3,\ L\big).
\]
Indeed the first-order values of \(\lambda(V),\lambda(UV)\) are \(1,10+c\), and at weight 8 the additional relation is \(L^2\). These formulas give the kernel of each indicated weight, with every higher weight equal to the special union kernel. In homogeneous coordinates one separating form is
\[
 (wz^3-xyz^2-x^4)\big(yz^2-10x^3\big).
\]
It vanishes on the first limit and fails on the second. Both have the same pure curve, and both extra structures are embedded at zero. Neither example asserts the existence of a complete intersection.

**Scope for the next step.** The product of two pointed-curve spaces solves the positions problem with the two chosen axes. The two endpoint blowups solve a different problem on the six-character open, namely the closure of the generic embedded unions through four labels. A compactified extension over position collisions that also retains nonconstant thickenings is still to be constructed.
