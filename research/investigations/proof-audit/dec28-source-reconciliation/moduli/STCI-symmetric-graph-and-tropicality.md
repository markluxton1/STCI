# What the symmetric graph forgets

Work over an algebraically closed field of characteristic zero, with ordered labels. Let
\[
T=\mathbf G_m^2,\quad
\mathcal C=\{q\}\cup\{\eta q^k:-2\le k\le 2\},\quad
H_\chi=\{\chi=1\},\qquad F=T\setminus\bigcup_{\chi\in\mathcal C} H_\chi.
\]
Dividing the three labels by simultaneous translation leaves
\[
X=\{(a,b,c)\in F^3:b=ac\}.
\]
Put \(e=(1,1),\ \epsilon=(-1,1)\). Let \(S=S_{12}\) be the smooth toric surface given by the common sign fan of the six characters, and let \(B=\operatorname{Bl}_{e,\epsilon}S\). Use the two compactifications
\[
W=\operatorname{Norm}\overline{\{b=ac\}}^{\,S^3},\qquad
Y=W\times_{S^3}B^3,\qquad L=\overline X^{\,\mathrm{lc}}.
\]
Here \(L\) is the intrinsic log canonical compactification of §4 of *STCI-very-affine-one-and-two-marks.md*. The graph \(Y\) is the flat model of §2 of *STCI-two-mark-strata-and-flatness.md*.

**Result.** The map \(L\to Y\) preserves the full compactified family over any one retained ratio in \(F\). It contracts 102 prime divisors at the boundary. The pair consisting of \(Y\) and its reduced boundary fails to be log canonical even at certain smooth points. The graph is not tropical for the intrinsic torus, and §4 below rules out realizing this same pair as a tropical compactification in any other torus.

## 1. A single character gives the basic obstruction

A tropical compactification has a faithfully flat multiplication map from the torus times the compactification to the toric ambient space. Consequently each orbit met cuts out its expected codimension, by the dimension formula. A schön compactification has smooth multiplication. These are conditions on the total space, distinct from flatness of a forgetful map. See [Tevelev, §2](https://arxiv.org/pdf/math/0412329) and [Hacking–Keel–Tevelev, §§1, 9](https://arxiv.org/pdf/math/0702505).

Fix \(\chi\) and take a general point of the surface \(\chi(a)=\chi(c)=1\). All three ratios are away from the blowup centers. With \(x=\chi(a)-1,\ y=\chi(c)-1\), the three boundary equations transverse to the surface are
\[
x=0,\qquad y=0,\qquad x+y+xy=0.
\]
The transverse slice is three smooth branches with distinct tangents. The three units have independent orders on those three boundary divisors, so their valuations in the intrinsic lattice are independent. A cone containing them has dimension at least three. The surface has codimension two. This excludes every intrinsic tropical realization of the graph.

The log canonical model blows up the surface at its generic point, recording \([x:y]\). Indeed the three linear forms have rank two with a single relation. Their projectivized normal arrangement is a line with the three points \(0,-1,\infty\) distinguished. The blowup gives normal crossings, and the log divisor has degree one on the exceptional line. Writing \(D\) for the reduced boundary and \(D'\) for its strict transform, one has
\[
 K_{Y'}+D'=f^*(K_Y+D)-2E,\qquad
 K_{Y'}+D'+E=f^*(K_Y+D)-E.
\]
Thus the discrepancy of \(E\) is \(-2\). This explains precisely the failure of log canonicity at a smooth point of the graph.

## 2. Comparing the models

For clarity, recall the part of the earlier fan calculation used here. In the intrinsic torus use four independent original coordinates and the eighteen units \(z_{d,\chi}=\chi(d)-1\) for \(d=a,b,c\). On the original coordinates take the sign fan for all three blocks. On the characters of valuation zero with \(z_{d,\chi}\) of positive valuation, take the fan of maximum-weight bases of the active tangent forms, keeping loopless initial matroids. This is the log canonical fan in the earlier calculation. In particular, the dimension of its positive-weight part is the number of connected components of the initial matroid. At uniform positive weight on a connected set it gives a ray. The corresponding open divisor records the projectivized normal directions off all active hyperplanes. A disconnected set splits into independent factors. This is the usual linear-arrangement description in logarithmic coordinates. See [Feichtner–Sturmfels](https://arxiv.org/abs/math/0411260) and the intrinsic criterion in [Luxton–Qu, Theorem 2.14](https://arxiv.org/html/0902.2009v2).

Each block projects into the one-mark fan. For three or more active forms in a block, any two are independent and the rank is two, so all weights are equal except possibly one larger weight. A convex cone of feasible weights cannot switch between two choices of the exceptional index. The original sign fan already maps to \(W\). The three resulting maps to \(B\) and the map to \(W\) agree over \(S^3\), hence give a proper birational morphism
\[
L\longrightarrow Y.
\]

Over \(a\in F\) the first block has no active differences and the two remaining blocks use independent coordinates \(b,c\). Their linear matroid is a direct sum, so the positive fan there is just the product of their separate fans. The sign part agrees with \(W\). Equivalently the separate compactifications give the same toric charts along this open base, and the graph is the closure of the same open. The fiber in either model is \(\operatorname{Bl}_{e,\epsilon,a,a\epsilon}S\). The argument works for any of the three projections. Thus even the special incidences on the 24 curves inside \(F\) do not account for a difference between these total spaces. A special fiber can fail transversality in its own ambient toric variety while the total space is schön.

There is a consequence for choosing the base. [Hacking–Keel–Tevelev, Theorem 1.10](https://arxiv.org/pdf/math/0702505) says that for a hübsch variety every fan structure on its intrinsic tropicalization refines the log canonical fan. Thus **every intrinsic tropical compactification of this open dominates \(L\)**. The rank-four circuit
\[
a=(-i,1),\quad b=(i,-1),\quad c=(-1,-1)
\]
illustrates the obstruction. The five active forms are indexed by \(0\) on \(a\), \(-2,2\) on \(b\) and \(-1,1\) on \(c\). The last four form a basis in the independent coordinates \(b,c\). The first is the difference of the two logarithmic \(\eta\) forms, using all four with nonzero coefficients. The open divisor over the point is the complement of five hyperplanes in \(\mathbf P^3\). Its closure is a threefold in the fiber of \(L\to B\) over \(a\). All three entries are away from the two blowup centers, so the entire threefold maps to a single point in \(Y\). Its inverse image in any such compactification has dimension at least three. Consequently no intrinsic tropical compactification extending the given projection can be flat over this unchanged \(B\). Even a subdivision of the original base fan is an isomorphism over the open stratum of the ray \(\eta=1\) containing this point. An ordinary blowup at that point changes the base in a different way.

## 3. The exact divisorial loss

Each positive ray comes from a connected set of active forms, counted separately on each connected component of its geometric intersection. Indeed unequal positive weights split the initial matroid into at least two weight levels. Pure sign rays survive on \(W\). A single-block divisor survives on the corresponding \(B\). Two active blocks alone are independent, so a connected dependence involving several blocks uses all three.

Let \(r\) be the rank of a connected mixed intersection, and let \(t\) count the blocks whose ratios lie at \(e\) or \(\epsilon\). The center downstairs in the original four-torus has dimension \(4-r\). The open divisor on \(L\) records \(r-1\) projective parameters over the center. The graph records \(t\) separate directions. If \(t=1\), the projection of the normal space onto the corresponding tangent plane is surjective. If two blocks are centers, all three are centers, and three pairwise distinct directions determine their relative scales by their unique linear relation. Thus the image has dimension \(4-r+t\) and the generic loss is \(r-1-t\).

| Rank \(r\) | Center blocks \(t\) | Prime divisors | Image dimension | Parameters lost generically |
|---:|---:|---:|---:|---:|
| 2 | 0 | 6 | 2 | 1 |
| 3 | 1 | 27 | 2 | 1 |
| 4 | 0 | 36 | 0 | 3 |
| 4 | 1 | 33 | 1 | 2 |
| 4 | 3 | 4 | 3 | 0 |

The first four rows give 33 divisors mapping onto surfaces, 33 onto curves and 36 onto points. The count is for labeled ratios and the log canonical fan, before further subdivisions.

### Checking the count

Use the symmetric coordinates \((a,c,b^{-1})\), with product \(e\). If the character spans of the three blocks are \(U_1,U_2,U_3\), the rank is \(\sum\dim U_j-\dim(\bigcap U_j)\). This follows from the single vector relation among the three logarithmic coordinates.

* Rank two gives the six common-character intersections of §1.
* Rank three requires one rank-two block and two singleton blocks with the same character. That character is active in the rank-two block as well. If the rank-two block has just two forms, its other form is disconnected. A connected set therefore requires \(e\) or \(\epsilon\), giving \(3(6+3)=27\).
* Rank four and connectedness require at least two vertex blocks. Otherwise the singleton forms in a rank-four span of type \((2,1,1)\) would be coloops. The vertex list is
\[
V=\{e,\epsilon,(-1,-1),(\pm i,-1)\}\cup
\{(\omega^j,\omega^k): j,k\in\{1,2\}\},
\]
where \(\omega\) is a primitive cube root. Take two entries from \(V\), solve for the third and keep the connected rank-four arrangements. The 173 distinct candidates give the counts below.

| Sorted numbers of active forms | Count |
|---|---:|
| \((1,2,2)\) | 36 |
| \((1,2,3)\) | 6 |
| \((2,2,6)\) | 21 |
| \((2,2,3)\) | 6 |
| \((3,3,6)\) | 3 |
| \((6,6,6)\) | 1 |

For a hand check, with one singleton the other vertices must have reciprocal nonunit values of that character. At value one a double vertex has an unused, disconnected form. Only \(q\) and \(\eta\) give possibilities. Per singleton slot, the cube-root vertices supply four ordered pairs for each of these two characters. At level \(-1\), the character \(q\) supplies the two orders of \(\epsilon,(-1,-1)\), and \(\eta\) supplies four orders pairing \((-1,-1)\) with \((\pm i,-1)\). For triples of vertices the possibilities containing \(e\) are permutations of \((e,v,v^{-1})\), giving 21, 3 and 1. With \(\epsilon\) but no \(e\), the triples are permutations of \((\epsilon,(i,-1),(i,-1))\) and its inverse, giving six. The remaining triples consist of three identical cube-root vertices and split into two independent triangles.

### An additional loss on the four surviving divisors

At three simultaneous centers write the formal logarithmic displacements of \(a,b,c\) as \(x(1,u),(x+y)(1,v),y(1,w)\). The graph equation is
\[
x(v-u)+y(v-w)=0.
\]
The divisor \(x=y=0\) is \((\mathbf P^1)^3\). Along the diagonal \(u=v=w\) the graph has a threefold node transverse to the diagonal. For a common direction away from the marked slopes, the joint projective normal data on \(L\) still remembers \([x:y]\). The graph forgets this ratio. Locally adjoining \([x:y]\) gives the small resolution, with the three points \(x=0,y=0,x+y=0\) distinguished on the exceptional line. To see this in the fan, away from marked slopes the weights within each block agree. Among the three block weights the minimum occurs at least twice. The resulting three cones compare precisely the orders of \(x,y,x+y\), the fan of that projective line with its three marked points.

## 4. Could another torus make the graph tropical?

The three independent valuations in §1 are intrinsic. Changing the embedding might identify some rays. Here is a separate argument excluding that possibility for this graph.

Suppose a closed embedding of \(X\) into a torus gave \(Y\) as a tropical compactification. Write \(n_D\) for the order vector of a boundary prime on the ambient characters. Expected codimension forces its generic point into a codimension-one orbit, so \(n_D\) is a positive multiple of a ray. At a common intersection the corresponding rays lie in a common cone. We use the elementary fact that every unit of \(X\) is a constant times a monomial in four original coordinates and the eighteen deleted differences. Indeed the coordinate ring is a localization of a Laurent polynomial ring at distinct irreducible binomials.

Work at \((a,b,c)=(e,\epsilon,\epsilon)\). Write \(G\) for the triple-direction divisor and \(E_a,E_b,E_c\) for the individual exceptional divisors over these respective centers. All four meet at a common general slope, by the node equation in §3. At a generic point of \(G\) all active differences vanish to order one. At a generic point of an individual exceptional divisor only those in its own block do so. Thus for every embedding
\[
n_G=n_{E_a}+n_{E_b}+n_{E_c}.
\]
All four vectors span rays of the same pointed cone. Extremality forces all four rays to coincide, say with \(\rho\).

For each even index \(k=-2,0,2\) put \(\chi_k=\eta q^k\). Write \(B_k,C_k\) for the strict boundary divisors in the second and third blocks at this character. The three divisors \(E_a,B_k,C_k\) meet along a surface, given by \(a=e\), general \(b=c\in H_{\chi_k}\) and an arbitrary direction over \(a\). The common cone has dimension at most two. In the cocharacter space modulo \(\rho\), the projected vectors \(b_k,c_k\) of \(B_k,C_k\) are therefore pairwise dependent for each \(k\). Moreover
\[
\sum_k b_k=\sum_k c_k=0,
\]
since the unprojected sums are the order vectors of \(E_b,E_c\).

Fix a general \(u\) in \(G\) and vary \(v,w\). Near \(v=w\ne u\) with general slope, this surface lies in the orbit of \(\rho\). Indeed the graph is smooth there and the only boundary divisors through the point are \(G,E_a\), both on that ray. A larger orbit cone would have a regular monomial vanishing at the point with order zero on \(\rho\), by taking a supporting functional for the face \(\rho\). Its zero set would require an additional boundary divisor through the point.

Let \(m\) be any character of that orbit, so \(m\) annihilates \(\rho\). Its restriction to this surface is, up to a nonzero constant,
\[
\prod_{k\in\{-2,0,2\}}(v+k)^{\langle m,b_k\rangle}
                  (w+k)^{\langle m,c_k\rangle}.
\]
In fact the three even differences at \(\epsilon\) have leading forms \(v+k\) or \(w+k\) times their individual radial parameters. Each radial exponent sums to zero. All original coordinates and inactive differences specialize to constants, and the first direction is fixed.

If one triple of vectors vanishes, one direction is invisible. If one triple spans a line, it has at least two nonzero entries. The corresponding two entries of the other triple lie in that line, and hence so does the third. If both triples have rank two, each has a unique relation up to scaling, so \(c_k=\lambda b_k\) with the same \(\lambda\) for all three indices. In every case the logarithmic derivatives with respect to \(v,w\) at \(v=w\) span at most one dimension as vectors in the orbit tangent space. This contradicts immersion of the smooth two-dimensional surface in the orbit. It rules out any torus embedding realizing the same open pair as a tropical compactification.
