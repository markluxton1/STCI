# Two marks, the incidence strata and a flat forgetful map

Work over an algebraically closed field of characteristic zero. Write
\[
T=\mathbf G_m^2,\quad \chi_k=\eta q^k,\quad \mathcal C=\{q\}\cup\{\chi_k:-2\leq k\leq2\},\quad
F=T\setminus\bigcup_{\chi\in\mathcal C}\{\chi=1\}.
\]
Let \(S=S_{12}\) be the smooth toric surface for their common sign fan. Put \(e=(1,1)\), \(\epsilon=(-1,1)\), \(B=\operatorname{Bl}_{e,\epsilon}S\). The one-mark model is \(F\subset B\). For the two marks use
\[
a=p_1,\quad b=p_2,\quad c=b/a,\qquad
X=\{(a,b,c)\in F^3:b=ac\}\longrightarrow F,\quad (a,b,c)\mapsto a.
\]
The goal here is flatness and a closed embedding of fibers. Smoothness of the relative boundary is a stronger condition.

## 1. The incidence stratification over F

Write \(i^2=-1\) and let \(\omega\) be a primitive cube root of unity. Put \(R=\{-1,\omega,\omega^2\}\). The discriminant for the incidence of the twelve labeled curves in the fiber is the following union, restricted to \(F\).

| Character | Levels | Number of curves |
|---|---|---:|
| \(q,\chi_{-1},\chi_1\) | \(R\cup\{i,-i\}\) | 15 |
| \(\chi_0,\chi_{-2},\chi_2\) | \(R\) | 9 |

This is the restriction of the discriminantal arrangement construction in [Pagaria, §8](https://arxiv.org/pdf/1710.00409). A direct argument gives the precise list. In the \(b\)-torus the two copies of the arrangement are \(H\) and \(aH\), where \(H\) is the union of the six identity levels. The points on at least two distinct branches of \(H\) are
\[
V=\{e,(-1,1),(-1,-1),(i,-1),(-i,-1)\}
\cup \{(\omega^j,\omega^k):j,k\in\{1,2\}\}.
\]
Indeed, two distinct indexed equations force \(q^{k-l}=1\). The multiplicities at \(e,\epsilon\) are six and three, with two at each other point.

The two copies have disjoint parallel curves for \(a\in F\). Any mixed multiple point has at least two branches in one copy, hence lies at a vertex of that copy. The condition for another branch to pass through it is \(\chi(a)=\chi(v)\) or \(\chi(v)^{-1}\) for \(v\in V\). Since \(V=V^{-1}\), evaluation on the nine points gives the table. Pairwise intersections between distinct directions always have their determinant count, with multiplicity one. At toric infinity each direction has its own two boundary divisors and the two levels there are distinct. These observations account for every change of incidence.

No two opposite vertices coincide over \(F\). In the displayed list each pair of vertices has the same value of at least one character, so \((V/V)\cap F=\varnothing\). Thus every mixed incidence adds one branch at a vertex. It is paired with a second incidence under \(b\mapsto a/b\).

The stratification by active levels has one dense open, 24 curves with their intersections removed and 158 points. The point counts are 130 with two active levels, 26 with three, and 2 with four. The last two are \((-1,\omega^{\pm1})\). These count **base levels** rather than branches of the arrangement in the fiber. Here is an exact reproducible tally. Write the two coordinates as powers of a primitive 144th root. An intersection of two indexed levels gives \(q^{k-l}\in\mu_{12}\) with \(|k-l|\) equal to 1, 2, 3 or 4. Its solutions and the resulting \(\eta\) all lie in \(\mu_{144}\). This also covers intersections involving \(q\).

```python
from collections import Counter
from itertools import product
R = {72, 48, 96}
U = R | {36, 108}
counts = Counter()
for q, h in product(range(144), repeat=2):
    values = [q] + [(h+k*q) % 144 for k in range(-2, 3)]
    if 0 in values:
        continue
    n = sum(v in levels for v, levels in zip(values, [U,R,U,R,U,R]))
    if n >= 2:
        counts[n] += 1
assert counts == {2: 130, 3: 26, 4: 2}
```

Over \(F\) the surface model in §2 is \(\operatorname{Bl}_{e,\epsilon,a,a\epsilon} S\). A new branch at \(\epsilon\) or \(a\epsilon\) meets the existing exceptional line in a new point. At an ordinary double vertex a new branch gives a triple crossing on the surface. Generically only \(\chi_{-1}=-1\) and \(\chi_1=-1\) have exclusively the first behavior. The other 22 levels produce triple crossings. In particular, at \(q(a)=i\) the curves \(\chi_{-2}(b)=\chi_2(b)=1\) and \(q(b)=q(a)\) concur at \((i,-1)\).

## 2. A flat model without any further blowup of B

Use the normalized toric graph
\[
W=\operatorname{Norm}\overline{\{b=ac\}}\longrightarrow S_a\times S_b\times S_c,
\qquad
Y=W\times_{S_a\times S_b\times S_c}(B_a\times B_b\times B_c).
\]
Here the normalized graph is equipped with its map to the product. The fiber product defining \(Y\) is the ordinary scheme fiber product. It gives a proper flat family over \(B_a\) with open part \(X\) and also works for the other two projections.

**Proof.** The fan of \(W\) records the cones of the three valuations \(v_a,v_b,v_c\) with \(v_b=v_a+v_c\). The fan of \(S\) is centrally symmetric and \(S\) is smooth. By [Di Rocco–Schaffler, Lemma 5.1 and Proposition 3.8](https://arxiv.org/html/2110.04842v2), the two-factor quotient fan is the fan of \(S\) and \(W\to S_a\) is flat. Base change to \(B_a\) preserves this.

Near \(b\in T\) the graph is \(S_a\times T_b\), since \(c=b/a\) extends there by torus translation and inversion on \(S\). The same holds with \(b,c\) interchanged. Thus either one of the two remaining blowups alone is locally a product. Their centers meet only if \(b,c\in\{e,\epsilon\}\), forcing \(a=e\) or \(\epsilon\). In a fiber over either such value, we have two copies of the blowup at the same smooth point. Their fiber product over the surface is locally
\[
\{xv=yu,\quad xs=yr\}\subset\mathbf A^2_{x,y}\times\mathbf P^1_{[u:v]}\times\mathbf P^1_{[r:s]}.
\]
Off the origin this is a graph. Over the origin it contains \(\mathbf P^1\times\mathbf P^1\). The equations have codimension two, and on an affine chart reduce to \(y=xv,\ x(s-v)=0\). The two components are the blown-up surface and the quadric surface, glued along the diagonal exceptional line. This occurs at both centers of the surface. The two incidence equations are a regular sequence on every affected fiber, so the [fiberwise flatness criterion, Stacks 10.128.3](https://stacks.math.columbia.edu/tag/00R3) proves flatness. The generic fiber is integral with the given dense open, so flatness also identifies this model with the schematic closure of that open. The construction is symmetric up to inversion, which preserves both centers.

The same proof gives a flat family over \(S_a\) before the base change to \(B_a\). The base change keeps \(B_a\) as the original one-mark compactification. This choice of total space gives up some of the limiting directions recorded by the log canonical model. For example the rank-four circuit over \((-i,1)\) at \(b=(i,-1)\), \(c=(-1,-1)\) has neither \(b\) nor \(c\) a blowup center. The product model retains an ordinary point there.

## 3. The kernel torus and the embedding

On \(F\) take its intrinsic graph with coordinates \(q,\eta\) and the six units \(\chi-1\). On \(X\) take the four independent original coordinates and the eighteen such units in the three blocks. The ranks are 8 and 22, since the inverted binomials are distinct primes in a Laurent polynomial ring. The kernel \(K\) for the first projection has rank 14. Over a fixed \(a\in F\) the map
\[
b\longmapsto\big(b,(\chi(b)-1)_{\chi},(\chi(b)/\chi(a)-1)_{\chi}\big)
\]
is a closed graph in a translate of \(K\). This gives an intrinsic torus of the open fiber since the twelve deleted curves remain distinct.

Here is the compact version. Use the toric bundle \(Z\to S\) containing \(B\) from the one-mark construction. For clarity, each pencil \([1:\chi]\) defines a line bundle on \(S\) by pullback of \(\mathcal O(1)\). Compactify its total space by a projective line bundle. In the product of the six bundles over \(S\), take the graph of the six differences of the pencil sections. Blow up the toric locus where all six fiber coordinates vanish, then the strict transform of the locus where the three even ones vanish. On the graph these blow up \(e\) and \(\epsilon\), respectively. At \(e\) the even forms span the cotangent plane, so their strict transforms have no common point over \(e\). This gives \(B\hookrightarrow Z\).

Now
\[
Y\hookrightarrow \mathcal P
=W\times_{S^3}(Z_a\times Z_b\times Z_c)
\longrightarrow Z_a
\]
is a closed embedding over \(B_a\hookrightarrow Z_a\). The ambient space is toric since the bundles and coordinate blowups are torically locally trivial over their base charts. Over every geometric point \(s\in B_a\) this gives \(Y_s\hookrightarrow\mathcal P_s\). The latter is a toric bundle over the corresponding fiber of \(W\to S_a\), with two sets of six extra coordinates. The rank count is \(2+6+6=14\). Over the interior it is an ordinary toric variety. Over the toric boundary it can have several components. A closed embedding by itself gives no transversality. At the triple crossing in §1 the surface hits a codimension-three coordinate stratum.

**Reducedness at infinity.** For a fixed integral valuation \(v_a\), the cells for \(v_c\) are intersections \(\sigma\cap(\tau-v_a)\). With \(v_a=(1,0)\) and the rays \((-1,1),(1,1)\) the cell is the single point \((-1/2,1/2)\). This forces a multiplicity by [Di Rocco–Schaffler, Theorem 3.10](https://arxiv.org/html/2110.04842v2). The bundle charts preserve it. If a broken toric variety is required to be reduced, take the normalized toric pullback by the power map \([12]\) on the original two base coordinates. Every nonempty cell has a vertex. The possible nonzero absolute determinants of two ray directions are 1, 2, 3 and 4, so every vertex becomes integral on that lattice. This supplies the cone-by-cone lattice surjectivity for weak semistability, with the same kernel lattice. See [Nabijou, §2](https://arxiv.org/pdf/2306.03215). Using the new toric graph with the same bundle and incidence construction gives flatness and embeddings into reduced unions of toric components. The cover is étale over the original torus, so the proof near coincident centers is unchanged. This is a sufficient finite base alteration. It removes no levels and is unnecessary for flatness.

## 4. Keeping the log canonical total model

This section uses the specific sign and matroid fan of §4 of *STCI-very-affine-one-and-two-marks.md*. The following point count is for that fan, before any arbitrary subdivisions. Write \(L\to B\) for its compactified first projection. The result is for this projection individually.

**Exactly fourteen points of B have three-dimensional fibers.** Seven are \(V\setminus\{e,\epsilon\}\). The others are
\[
(1,-1),\ (1,\omega^{\pm1}),\ (\omega^{\pm1},1),\ (\pm i,1).
\]
Blow up these fourteen points of \(B\) and take the strict transform of \(L\). The resulting map is flat. All fourteen points are necessary among modifications of this base that retain the total model by strict transform and are isomorphisms away from the chosen centers. The first seven are crossings of boundary divisors. The other seven lie on smooth parts of boundary divisors and cannot be isolated by a subdivision of the old target fan.

### Checking the point images

A fiber of dimension three contains a divisor in the fourfold. Since the open projection is smooth, such a divisor must be on the boundary. Recall how the fan lists the divisors. The original valuations determine a sign cone. The extra nonnegative weights on the active differences give the cone of a loopless maximum-weight matroid. Locally these two cones are a product. A pure sign ray projects to zero or a base sign ray, since the projected cones come from intersections with differences of cones of the centrally symmetric surface fan. The leading torus coefficients vary freely on a dense open, so these divisors never map to points.

The other rays have zero original valuations. Their active forms are the differentials of the vanishing levels of \(a,b,c\) at a generic point of an intersection, viewed in logarithmic coordinates. Each such ray has weight one on a **connected** set of forms and zero elsewhere. Indeed the dimension of the weight cone is the number of components of the initial matroid, and unequal positive weight levels split that matroid. At uniform weight it is the original matroid. Equivalently the open divisor over the intersection is the complement of the tangent hyperplanes in the projectivized normal space, with the intersection itself allowed to vary.

Let \(A,D,E\) be the sets of active characters on \(a,b,c\). In the independent coordinates \(b,c\) the forms are respectively \((u,-u),(v,0),(0,w)\).

* With no \(A\), connectedness allows just one of the other blocks. The remaining variable is free.
* With at least three in \(A\), the image in \(S\) is \(e\) or \(\epsilon\). The projection of the normal space onto the first tangent plane is surjective, so the divisor dominates the exceptional line in \(B\).
* Two in \(A\) give an ordinary double vertex. Each occurs by taking \(b=a,c=e\). The two relations connecting the three copies of the same character join the two pairs of forms to the six connected forms at \(c=e\).
* For \(A=\{\chi\}\), a singleton by itself maps onto a curve. In a larger connected set the form of \(\chi\) must be in the span of each of \(D,E\), else the first form is a coloop. If one of these spans has rank one, the corresponding variable can vary along its kernel, giving a curve of possible \(a\). Thus a point image requires \(b,c\in V\). If \(\chi(b)=\chi(c)=1\), a double vertex in either block would have an independent second form disconnected from the rest. If both are multiple vertices then \(a=e\) or \(\epsilon\). This leaves precisely \(\chi(b)=\chi(c)\ne1\). In that case expanding the first form in bases of the two other blocks uses both elements of each basis, a connected circuit. Any remaining forms in a multiple block are connected to it.

The only repeated nonidentity values of a single character on \(V\) are for \(q\) and \(\eta\). The equal-\(q\) ratios give \((1,-1),(1,\omega^{\pm1})\). The equal-\(\eta\) ratios give \((\pm i,1),(\omega^{\pm1},1)\) after already resolved values are discarded. This finishes the list.

### Why one round of blowups suffices

Every connected arrangement giving one of these point images has rank four. For two active first forms, a rank-three extension would have all the other forms parallel modulo the two first forms. Thus they use a single direction, which must occur in both remaining blocks for connectedness. It then occurs in the first block too and leaves the other first form disconnected. The single-active case already has rank two in each remaining block.

At the generic point of each contracted divisor the first-order direction in the base varies over a dense open of the exceptional line, since the map of tangent spaces \((h_b,h_c)\mapsto h_b-h_c\) has rank two. Locally the strict transform is the graph closure in \(L\times\mathbf P^1\) of this direction map. A threefold component over one fixed direction would project isomorphically to an old contracted divisor with constant generic direction. This is impossible. All fibers therefore have dimension two. Normalizing the graph already gives flatness, since a normal source satisfies Serre's \(S_2\) and the two base parameters then form a regular sequence by the codimension calculation. See [Stacks, Lemma 10.128.2](https://stacks.math.columbia.edu/tag/00R3).

For the **unnormalized strict graph**, which keeps the closed embedding by base change, here are the local details. Schönness supplies smooth toric local models via the multiplication map, in particular a normal Cohen–Macaulay source. Away from the common divisorial components, the two parameters form a regular sequence, and their graph is locally a hypersurface.

1. At an ordinary double vertex the parameters are two boundary coordinates. Their ratio has exponent \(m\) with values in \(\{-1,0,1\}\) on primitive rays in each local cone \(\sigma\). These are the positive rays described above, and on any remaining sign rays both parameters have weight zero. Each toric graph chart has saturated monoid \((\sigma^\vee\cap M)+\mathbf N m\), or the chart with \(-m\). Indeed if an integral \(u\) satisfies \(u-tm\in\sigma^\vee\) for some real \(t\ge0\), the ray inequalities define an interval with integral finite endpoints and one can choose an integer \(t\). The chart is normal. The same holds for the arrangement graph by smooth pullback along the schön multiplication map and descent along the torus factor. Multiplying the two parameters by torus units preserves their ideal.
2. At a point of the second list each contracted divisor is locally Cartier. To see this, fix its rank-four active set \(J\). Both remaining vertices are double, or one is triple and one double. Any connected proper ray support inside \(J\) is a singleton or the full triple. A circuit using the first form requires two independent forms from each other block, hence spans rank four and forces all active levels at that point. In a cone containing the full ray there is a common maximum-weight basis for all its rays. Each singleton ray demands its element in that basis. A triple ray demands two elements of its triple. These proper rays cannot cover \(J\), since covering it would require at least five basis elements. Thus some active difference has order one on the full ray and zero on all the other rays in the chart. This cuts out the divisor locally. Distinct contracted centers over this base point are separated by their \((b,c)\) coordinates. Each base parameter has generic order one there. Divide out the common local equation. The remaining pair generates the unit ideal or is a regular sequence, so the strict graph is locally Cohen–Macaulay.

Equidimensionality over a smooth surface now gives flatness of the strict graph itself. The graph embeds in the base change of the original toric ambient family. This assertion about embedding alone imposes no reducedness condition on that ambient family.

## 5. Fewer absolute exclusions and the quotient

One can interpolate. Choose any \(D\subseteq\mathcal C\) of absolute identity levels to exclude on both marks, keeping all six relative exclusions. Let \(F_D\) denote this larger open and let \(B_D\) blow up just the intersections of at least three of the chosen levels on \(S\). Its centers form a subset of \(\{e,\epsilon\}\). Then
\[
W\times_{S^3}\big((B_D)_a\times (B_D)_b\times B_c\big)\longrightarrow (B_D)_a
\]
is flat by the two local calculations of §2. The kernel rank is \(8+|D|\). In particular if \(D=\{\chi_{-1},\chi_1\}\), the first two factors are simply \(S\). This is a choice of a coarser total space.

For the diagonal torus action all absolute exclusions must disappear, or one must supply a reference label that transforms along with the others.

With two genuine labels and the six relative exclusions the entire construction before dividing by simultaneous translation is
\[
M_1=T,\qquad M_2=T\times F,\qquad (p_1,p_2)\mapsto (p_1,p_2/p_1).
\]
The quotient \(M_2/T=F\) is the one-relative-mark surface. A flat compactification is \(S\times B\) for the first projection, or \(W\times_{S_c} B_c\) when both original projections should extend. The three-label quotient \(M_3/T\) is exactly \(X\), after setting the first label equal to the identity. This explains why the 24 incidence curves first appear in the three-label problem. The calculations concern the character arrangement and make no identification with the Hilbert family of unions in projective space.
