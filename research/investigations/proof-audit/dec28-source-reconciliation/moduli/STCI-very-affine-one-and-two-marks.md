# One and two marks in the intrinsic tori

Work over an algebraically closed field of characteristic zero, with trivial valuation on the ground field. The marks are ordered. Put
\[
T=\mathbf G_m^2,\qquad
\mathcal C=\{q\}\cup\{\eta q^k:-2\le k\le2\},\qquad
H_\chi=\{\chi=1\}.
\]
Let \(S=S_{12}\) have the complete fan cut out by the six character kernels. In \((\nu q,\nu\eta)\) coordinates its rays are
\(\pm(0,1)\) and \(\pm(1,j)\) for \(-2\le j\le2\). It is smooth and centrally symmetric.

**Counting marks matters.** With no distinguished point, the one-mark space is \(T\). The surface \(F=T\setminus\bigcup H_\chi\) already compares a mark to the identity. Sections 1–3 use the first convention. Section 4 treats the product construction beginning with \(F\). The distinction changes the answer about the forgetful map.

## 1. The product and its six deleted divisors

Take \(M_1=T\) and
\[
M_2=(T\times T)\setminus\bigcup_{\chi\in\mathcal C}
       \{\chi(p_2)=\chi(p_1)\}.
\]
The coordinate change \((p_1,p_2)\mapsto (p_1,r=p_2/p_1)\) gives
\(M_2=T\times F\), with the two maps \((p_1,r)\mapsto p_1,p_1r\).
Write \(r=(Q,E)\). The units on \(F\) modulo scalars have basis
\[
Q,\ E,\ D_q=Q-1,\ D_k=EQ^k-1\quad(-2\le k\le2).
\]
Indeed the coordinate ring of the complement is a Laurent polynomial ring localized at six pairwise nonassociate irreducible binomials. These equations give a closed graph in the intrinsic torus \(K=\mathbf G_m^8\). Thus the first forgetful homomorphism of intrinsic tori is \(T\times K\to T\) with kernel \(K\). The dimension of its very affine fiber is two.

The identity embedding \(M_1=T\) has the schön compactification \(S\). Its multiplication map is smooth, and \(K_S+\partial S=0\). Neither \(M_1\) nor \(M_2\) is hübsch. Both have a free torus factor, so the log canonical class on a product compactification fails to be big. The relative surface \(F\) has a different answer.

## 2. The relative surface is hübsch

Let \(e=(1,1)\), \(\epsilon=(-1,1)\), in the coordinates \(Q,E\). Then
\[
B=\operatorname{Bl}_{e,\epsilon}S
\]
is the log canonical tropical compactification of \(F\) in \(K\).
At \(e\) all six curves meet, and at \(\epsilon\) the three even-indexed curves meet. Indeed two indexed equations imply \(Q^{k-l}=1\). Three distinct indices with the same value at \(Q\ne1\) must have the same parity and \(Q=-1\). All other intersections are transverse ordinary crossings. The six curves meet the toric boundary transversely, one point on each of the twelve open boundary divisors. This follows by taking a primitive character as a coordinate along its kernel ray's open orbit.

### The intrinsic embedding

For an explicit toric ambient compactification let \(L_\chi\) be the pullback of \(\mathcal O(1)\) by the pencil \([1:\chi]\) on \(S\). Form the fiber product over \(S\) of the six projective line bundles compactifying the total spaces of \(L_\chi\). The six sections given by the differences of the two pencil coordinates give the graph of the \(D_\chi\). In a chart at a pole their regular expression is \(1-\chi^{-1}\).

Blow up the toric coordinate locus where all six fiber coordinates vanish, then the strict transform of the locus where the three even ones vanish. On the graph these operations blow up \(e\), then \(\epsilon\). Over the first exceptional divisor the three even differentials have no simultaneous projective zero, so the second center adds nothing there. The closure is \(B\). It meets the ambient torus orbits transversely. At either exceptional curve one local parameter cuts out the exceptional divisor, and the distinct linear tangent forms cut out distinct simple points on it. Elsewhere transversality follows from the ordinary crossings and the toric boundary description above. Keeping only the ambient orbits met by \(B\) therefore gives a smooth surjective multiplication map, as required for schönness.

### Ampleness

Write \(H=\sum_\chi [\overline H_\chi]\) on \(S\), and write \(E_6,E_3\) for the exceptional curves. With reduced full boundary \(D\),
\[
K_B+D=\pi^*H-4E_6-E_3,\qquad
(K_B+D)^2=2\left(5+\sum_{j=1}^4j(5-j)\right)-16-1=33.
\]
Distinct pencils have intersection number the absolute character determinant. The degrees on the exceptional curves are 4 and 1. Each strict character curve has at least three punctures, so its degree is positive by adjunction. For every other irreducible curve downstairs, of multiplicities \(m,n\) at \(e,\epsilon\), the six pencil intersections sum to at least \(6m+3n\). This gives positive degree when \(m+n>0\). Otherwise positivity follows from the finite map to the product of all six pencil lines (their common fan is precisely the fan of \(S\)). Nakai–Moishezon proves ampleness. This argument also explains why simply retaining the twelve toric divisors would miss the log canonical model of the relative space.

## 3. The symmetric forgetful family

The product \(S\times B\) already gives a schön compactification for the first projection. To extend both projections symmetrically form
\[
W=\operatorname{Norm}\overline{\{(p_1,p_2,r)\in T^3:p_2=p_1r\}},\qquad
Y=W\times_{S_r}B.
\]
Here the closure is taken in \(S^3\) and then normalized. Over \(r\in T\) the graph is \(S\times T\), so the second operation blows up two disjoint sections. The fan of \(W\) prescribes the cones containing \(a,b,a+b\), where \(a=\nu p_1,b=\nu r\). This is the toric family of Di Rocco–Schaffler for two copies of \(S\) with quotient \(p_1=p_2/r\). Their Lemma 5.1 gives the fan of the base since the fan of \(S\) is centrally symmetric. Proposition 3.8 gives flatness over the smooth base. The two section blowups are products over the base locally around their centers, preserving flatness. Reversing labels replaces \(r\) by \(r^{-1}\) and exchanges the two maps.

Let \(Z\to S_r\) be the complete toric bundle with the two toric blowups in §2. Its base change \(\mathcal P=W\times_{S_r}Z\) is toric, locally a bundle over \(W\) with fixed toric fiber. It contains \(Y\) as a closed subvariety. On the toric open formed by the orbits met, this is the refinement of the product compactification by the fan of \(a+b\). It is schön by Luxton–Qu, Theorem 1.5. Equivalently the graph remains transverse in each bundle chart. For every base point \(s\) the closed immersion base-changes to
\[
Y_s\hookrightarrow\mathcal P_s .
\]
In fact \(K\times Y_s\to\mathcal P_s\) is smooth and surjective on the part consisting of orbits met. The other factor \(T\) preserves \(Y\), so in the full multiplication map its action can be absorbed by changing the \(Y\)-coordinate. Smoothness and surjectivity descend after dropping that free factor and persist on the fibers. Over an interior base point this is just \(B\) in its eight-dimensional toric ambient variety. Completeness of the ambient fiber uses the complete bundle, while the tropical fan alone gives the open part met.

### A multiplicity at the boundary

For fixed \(a\), the relevant cells in \(b\) are \(\sigma\cap(\tau-a)\), for cones of \(S\). For \(a=(1,0)\), the two constraints
\[
 b\in\mathbf R_{\ge0}(-1,1),\qquad a+b\in\mathbf R_{\ge0}(1,1)
\]
force \(b=(-1/2,1/2)\). This cell has no lattice point. Equivalently the primitive source ray \(((2,0),(-1,1))\) projects to twice a primitive ray. The toric family has a multiplicity-two component by the lattice criterion of Di Rocco–Schaffler, Theorem 3.10. It lies over the toric boundary in the \(r\)-factor, away from both section blowups. In particular the embedded fiber also has this multiplicity.

For either chosen forgetful map the normalized pullback along the power map \([12]\) of the base suffices for reduced fibers. Indeed every nonempty cell is pointed and has a vertex. Each vertex is an apex or the intersection of two translated ray lines with nonzero absolute determinant \(1,2,3\) or \(4\). When \(a\in12\mathbf Z^2\) all such vertices are integral. This proves surjectivity on lattice points of cones in the new lattices. The kernel lattice is unchanged. The bundle construction and the two disjoint section blowups commute with this normalized toric construction, as is clear over \(r\in T\) and over its complement where \(B\to S\) is an isomorphism. The resulting ambient fibers are reduced unions of toric varieties for \(K\) glued along toric strata. This is a sufficient base alteration, with no claim of minimality. The original closed immersion exists before any alteration.

## 4. If the one-mark space already excludes the six identity levels

This is the convention \(X_1=F\) used for the punctured surface in the preceding discussion. Applying the same product rule literally gives
\[
X_2=(F\times F)\setminus\bigcup_{\chi\in\mathcal C}
\{\chi(p_1)=\chi(p_2)\}.
\]
The two intrinsic tori have ranks 8 and 22. There are four original coordinates and eighteen independent deleted-divisor units upstairs. The kernel for the first projection has rank 14. The general fiber is the complement of twelve character curves in \(T\), six through each of \(e,p_1\). For general \(p_1\) its own log canonical compactification is the blowup of \(S\) at \(e,\epsilon,p_1,\epsilon p_1\). Indeed all other intersections are ordinary and the computation of §2 repeats for two copies, with the same positive lower bound summed over both pairs of centers. The square of the log canonical divisor is \(4\cdot50-2\cdot17=166\).

### Why the total space is also hübsch

Here are details of the argument for the intrinsic graph. They separate the calculation for these arrangements from the general compactification theorems. Write \(t=(p_1,p_2)\) and \(z_i=t^{m_i}-1\) for the eighteen units, where the characters are \(\chi(p_1),\chi(p_2),\chi(p_2/p_1)\). Take weights \(v=\nu t,\ w_i=\nu z_i\). Set
\[
\alpha_i=\langle m_i,v\rangle,\qquad
I=\{i:\alpha_i=0\},\quad
J=\{i\in I:w_i>0\}.
\]
Outside \(J\) we must have \(w_i=\min(0,\alpha_i)\). Those initial coordinates are either \(-1\), \(t^{m_i}\), or \(t^{m_i}-1\) according as \(\alpha_i\) is positive, negative, or zero.

The remaining initial scheme, omitting these determined coordinates, is the product
\[
\{t:t^{m_j}=1\ (j\in J),\ t^{m_i}\ne1\ (i\in I\setminus J)\}
\times
\big(\operatorname{in}_{w_J}L_J\cap\mathbf G_m^J\big),
\quad L_J=\operatorname{im}(h\mapsto(\langle m_j,h\rangle)_{j\in J}).
\]
For verification take integral weights after clearing denominators. In the rescaling with parameter \(s\), the active equations are \(t^{m_j}=1+s^{w_j}z_j\). At any point \(t_0\) of the first factor, formal coordinates \(h=\log(t/t_0)\) turn them into linear equations \(\langle m_j,h\rangle=s^{w_j}z'_j\), where \(z'_j=s^{-w_j}\log(1+s^{w_j}z_j)\equiv z_j\bmod s\). Split the common kernel of the forms off and eliminate the other \(h\)-coordinates. Saturation by \(s\) gives exactly the flat linear degeneration on the right. This proves the description on completed local rings, including the scheme structure. The first factor is open in a disjoint union of torus cosets in characteristic zero. The second is an open linear space. Thus all nonempty initial schemes are smooth, which is the Helm–Katz criterion for schönness.

Use the sign cones of the \(\alpha_i\), and on each positive set \(J\) take the cones of constant maximum-weight bases of the matroid of the \(m_j\), retaining the loopless initial matroids \(N\). These specify the fan on the tropical support. Here is the face check. When some positive weights become zero and \(J'\) remains positive, the maximum-weight bases first select a basis on \(J'\), then a basis of the contraction by \(J'\). A loopless limit forces \(J'\) to be a flat in \(J\), and the induced subdivision is exactly the same basis subdivision on \(J'\). When \(I\) grows on a sign face, the additional forms were nonzero on \(v\) and therefore outside the span of \(J\). Their deleted levels cannot contain an entire surviving coset. Together these observations give compatible faces. Schönness on this supported fan follows from Luxton–Qu, Theorem 1.5.

The cone dimension is \(4-\operatorname{rk}I+c(N)\), where \(c\) counts matroid components. Indeed the sign part has dimension \(4-\operatorname{rk}I\) and the other part has dimension \(c(N)\) by the matroid polytope dimension formula. Strict positivity costs no dimension. This also equals the dimension of the connected torus stabilizer of **each** initial component. In the first factor translations must kill the characters in \(J\). The graph coordinates for \(I\setminus J\) force these characters to be fixed too, since a scaling preserving \(z_i=t^{m_i}-1\) fixes both entries, including when the character is constant on that component. The other determined graph coordinates impose no further restrictions. In the linear factor diagonal symmetries are the scalings constant on each component of \(N\), by comparing nonzero Plücker coordinates under basis exchanges. Thus quotienting by the cone torus leaves no positive-dimensional stabilizer on any open stratum. Hacking–Keel–Tevelev, §§3 and 9, or Luxton–Qu, Theorem 2.14, gives the log canonical property. This proves hübschness for the indicated fan. An arbitrary smooth refinement need not have ample log canonical class.

### Forgetting a mark and the dimension jump

Projection to the first mark respects these fans. The sign conditions project into a sign cone. With at least three positive first-mark differences, their linear forms have rank two and any two are independent. Their weights are all equal with at most one larger. Modulo the common weight the possible directions are rays with no opposite pair, so the convex image of one cone lies in one branch. One or two positive indices require no further subdivision on the base. Hence the map extends to the indicated compactifications and its scheme fibers embed by base change into fibers of the ambient toric map.

For a general retained point the compactified fiber agrees with the four-point blowup described above. To see this, on the torus of the retained coordinate the ambient toric fiber uses the subfan in the kernel. A stratum meeting a general fiber has no active first-mark equations. Among the other two groups the active equations can be entirely in one group, or one from each with independent directions. Two independent equations within one group force a fixed torsion position in its own coordinates, so any further equation in the other group would impose a proper level condition on the first mark. The surviving cones therefore give exactly the single-surface fan with the two sets of pencil curves. In the mixed case the cone is an ordinary quadrant. Equivalently, the four exceptional curves come from the two independent multiple intersections in each group. No extra component at infinity occurs generically, since the generic fiber of the integral total space is the closure of its dense open fiber, and the latter is geometrically integral. This argument concerns general retained points only.

**The map of log canonical compactifications is not flat.** Choose \(i^2=-1\) and take
\[
p_1=(-i,1),\qquad p_2=(i,-1),\qquad p_2/p_1=(-1,-1).
\]
Exactly five deleted equations vanish, with indices \(0\) on the first mark, \(-2,2\) on the second, and \(-1,1\) on the ratio. In logarithmic coordinates using the second mark and the ratio as independent pairs, the latter four forms are two independent bases. The first form is the difference of the two \(\eta\)-forms and uses every vector of those bases with nonzero coefficient. Thus the five form a rank-four circuit. Giving all five weight one and everything else weight zero yields a ray, since its matroid is connected. Its boundary stratum has a component equal to the complement of five hyperplanes in \(\mathbf P^3\), the projectivized tangent arrangement at this point. It maps to the single point \((-i,1)\) on the open \(\eta=1\) divisor of \(B\). The fiber has dimension at least three instead of two. The divisor records a genuine special position even though the retained mark lies on just one deleted curve. Subdividing the target fan cannot separate a special point inside this one-dimensional stratum.

### What survives for the ambient kernel torus

Here is one explicit **refined** ambient construction. For each arrangement use the sign fan on the original characters and, on each sign cone, the complete fan ordering all
\[
d_i=w_i-\min(0,\alpha_i)
\]
together with zero. This is an integral piecewise linear shear of a product of complete fans. The intrinsic tropicalization is a subfan, since eligibility of the coset and the loopless maximum-basis condition depend only on signs and the weak order. This refinement stays schön. The toric maps are compatible with forgetting characters. Each cone maps onto a cone. In the sign part the possible \(v_1\) are the intersection of a cone of \(S\) with a difference of two cones of \(S\), a cone of the same fan by central symmetry in dimension two. In the order part a weak ordering projects onto the induced ordering. Integral weights in that ordering always lift integrally by repeating adjacent values.

Consequently the same normalized lattice change multiplying the two original base coordinates by 12, leaving its six difference coordinates unchanged in the ambient torus, makes the ambient map weakly semistable by the vertex argument in §3. Here one takes the lifted base closure and the closure of the pulled-back open upstairs. This gives embeddings into reduced broken toric ambient fibers for the rank-14 kernel. The three-dimensional component above is not removed by this procedure. Indeed it occurs at zero original-character valuations, the cover is étale there, and the circuit ray persists. An embedding in a flat ambient toric family does not imply flatness of the embedded family.

## References and scope

- [De Concini–Gaiffi, *Projective wonderful models for toric arrangements*](https://arxiv.org/abs/1608.08746), for the arrangement compactification framework.
- [Tevelev, *Compactifications of subvarieties of tori*](https://arxiv.org/abs/math/0412329), and [Luxton–Qu, *On Tropical Compactifications*](https://arxiv.org/abs/0902.2009), Theorems 1.5 and 2.14.
- [Hacking–Keel–Tevelev, *Stable pair, tropical, and log canonical compactifications of moduli spaces of del Pezzo surfaces*](https://arxiv.org/abs/math/0702505), §§3, 9, 10, especially Proposition 10.15 for the additional relative hypotheses.
- [Gubler–Rabinoff–Werner, *Tropical Skeletons*](https://arxiv.org/abs/1508.01179), Proposition 9.8 (Helm–Katz), and [Feichtner–Sturmfels, *Matroid polytopes, nested sets and Bergman fans*](https://arxiv.org/abs/math/0411260), Propositions 2.4–2.5.
- [Di Rocco–Schaffler, *Families of pointed toric varieties and degenerations*](https://arxiv.org/abs/2110.04842), Proposition 3.8, Theorem 3.10 and Lemma 5.1. [Nabijou, *Toric configuration spaces*](https://arxiv.org/abs/2306.03215), §2, for weak semistability.

The fan, ampleness and fiber calculations here specialize the cited criteria. They concern compactifications of labeled character arrangements. No identification with a flat Hilbert family of embedded unions of quartics in projective three-space is assumed.

