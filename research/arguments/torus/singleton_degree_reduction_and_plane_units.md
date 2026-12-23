# Large second degrees, plane sections and descent

Let \(C=[1:r:r^3:r^4]\) in coordinates \([z:x:y:w]\) over an algebraically closed field of characteristic zero. Suppose \(V(F_a,G_b)\) is a proper homogeneous intersection supported on \(C\), with \(a\le b\), \(m=ab/4\). A smaller presentation here means a genuine reduction of degree. Raising the lower equation to a power can change the ratio without reducing the intersection degree.

**Status.** The generic transverse scheme determines the smaller plane equation when \(b>4a\). Under the previous one-sided cover this puts the remaining variation in units of one plane curve. Below is a restriction on these units from monodromy and an elimination identity. The general reduction to \(b\le4a\) remains unproved.

## 1. Existing degree reduction and the exact missing inequality

For an integral degree-\(a\) carrier \(S\) regular at the generic point of \(C\), the [canonical fixed-carrier compression](../carriers/fixed_carrier_descent_and_cartier_models.md#canonical-compression-on-a-minimum-actual-carrier) already proves
\[
 e=\operatorname{lcm}_{p\in C\cap\operatorname{Sing} S}e_p,\qquad b_{\min}(S)=4e/a,\qquad b_{\min}(S)\mid b .
\]
Here \(e_p\) is the finite local almost-Cartier index, and the empty lcm is one. This uses [Hartshorne–Polini, Assumptions 2.1, Propositions 2.2, 7.1 and Lemma 7.6](https://arxiv.org/abs/1301.3222). The Picard torsion-freeness also follows from [Česnavičius–Scholze, Corollary 7.2.3](https://www.math.u-psud.fr/~cesnavicius/flat-purity.pdf#page=81), for projective complete intersections of dimension at least two over any field. Consequently \(e\le a^2\) is precisely the missing inequality for a mate of degree at most \(4a\) on this carrier. Reordering could still require another reduction unless the chosen carrier has least degree among all actual presentations. This does not apply to a carrier singular along the entire quartic; the [normalization and conductor criterion](../carriers/fixed_carrier_descent_and_cartier_models.md#4-an-exact-fixed-carrier-criterion-including-thick-support) retains the inverse support and section descent.

[Jaffe, Theorem 13.1](https://arxiv.org/abs/alg-geom/9410008) gives bounds assuming disjoint singular loci on integral reduced carriers; his list of numerical possibilities includes ratios above four and is not an existence classification. Neither this result nor the local index formula bounds the ordered ratio without additional hypotheses. No novelty claim is made for the arguments below.

## 2. The threshold \(4a\) has a geometric meaning independent of covers

Use the normalized affine planes \([1:r:r^3U:r^4V]\) over \(K=\mathbf k(r)\). Write \(f,g\) for the rows, up to scalar. Their ideal cuts out the whole length-\(m\) transverse scheme at \(p=(1,1)\). Set \(l=\deg_{U,V} f=a-\operatorname{ord}_{V(z,x)}F\).

**Low-degree recovery.** Every polynomial of total degree strictly below \(b/4\) vanishing on this scheme is a multiple of \(f\).

For a nonzero such polynomial \(P\), remove \(D=\gcd(P,f)\) over \(K\), and write \(f=D f_1,\ P=D P_1\). The factors of \(f\) lift to homogeneous factors of \(F\) up to base scalars, by Gauss's lemma on \(z=1,x\ne0\) and projective closure. There is no factor in the base variable since no plane \(x=rz\) contains \(C\). If \(f_1\) is nonconstant and its lift has degree \(c\), then
\[
 P_1\in(f,g):D=(f_1,g).
\]
The new pair has generic length \(cb/4\), since its homogeneous lift still has sole support. Plane Bézout on the coprime \(P_1,f_1\) gives
\[
 cb/4\le \deg P_1\deg f_1\le c\deg P_1,
\]
a contradiction. The result survives field extension by linearity of the restriction map in each bounded degree.

In particular when \(l<b/4\) the lowest-degree affine relation is unique up to scalar, and the entire relation space in degree at most \(j<b/4\) is \(f\cdot K[U,V]_{\le j-l}\), interpreted as zero for \(j<l\). This applies in particular if \(b>4a\). It does not require irreducibility of \(F\).

There is a useful distinction here. The generic plane section has length \(ab\), of which \(3m\) sits at the tangent-line endpoint. The recovery concerns the affine length \(m\). It gives a lower bound on the degree of any *independent* plane relation through this thickening. A lower-degree STCI on the same surface would generally cut a shorter thickening.

## 3. Return to the minimal extra-ramification cover

Use the notation of the [recurrence account](longitudinal_recurrence_and_sheet_descent.md), where \(k\) is the cover degree and \(n=k/d\). Assume the orientation
\[
 h(r)=r^{k-d}(r^d-1),\quad X=r^d,\quad n=k/d\ge2,\quad H(X)=X^{n-1}(X-1).
\]
Recurrence is at \(X=1\), stationarity at \(X=(n-1)/n\). The following analysis assumes \(l<b/4\), and the embedded ideal descends through \(h\). By §2, the line spanned by \(f\) descends. The primitive coefficient vector gives
\[
 F(1,r,r^3U,r^4V)=r^u f_{h(r)}(U,V)
\]
with \(u\) the minimum weight and \(f_t\) polynomial in \(t\). The stripped vector is primitive: no plane of the pencil is a component, and some coefficient is nonzero at zero. Primitive polynomial vectors defining the same projective map differ by a constant.

The [recurrence argument](longitudinal_recurrence_and_sheet_descent.md#3-why-a-generator-cannot-simply-descend) gives \(F|_{V(z,x)}=0\). Briefly, any surviving tangent-line monomial gives a pure power of \(r\) in the stripped vector. Equality at \(0,1\) forces this power to be zero, hence \(u\ge3a\). Avoidance of the line \(V(z,w)\) forces \(u=3a\) and then both first normal coefficients vanish on that line. This contradicts the [critical residue identity](critical_degree_quadric_gluing.md), which gives twice the nonzero first moment. Consequently \(G|_{V(z,x)}=y^b\) up to scale. Choose a \(\mu_d\)-eigenvector mate by projection, preserving this coefficient. Define
\[
 g_r=r^{-3b}G(1,r,r^3U,r^4V).
\]
It is a Laurent polynomial in \(X\), is monic of degree \(b\) in \(U\), and its leading total-degree form is \(U^b\).

Fix a geometric generic \(t\). On the affine plane curve \(D_t=V(f_t)\), the \(n\) rows \(g_i\) on the sheets have the same principal ideal. They are nonzerodivisors there, so
\[
 g_i/g_j\in\mathcal O(D_t)^\times .
\]
This is the exact form of the remaining freedom. The potential for a ratio to have zeros or poles on the boundary is essential.

## 4. A branch count forced by stationarity

Suppose \(F\) is squarefree (in particular any integral carrier is allowed), or more generally that \(D_t\) is geometrically reduced with every component containing the mark \(p\). Squarefreeness passes through localization to the generic plane and through field extension in characteristic zero. Every irreducible factor of \(F\) paired with \(G\) still has only singleton support, so its generic plane equation vanishes at \(p\). The geometric components of each irreducible factor are transitively permuted over \(\mathbf k(r)\); rationality of \(p\) forces them all to contain it. The property persists for the descended geometric generic plane curve. No generic smoothness along \(C\) is required.

Let \(s\) count the points on the disjoint normalization of the projective plane components above \(P=[0:0:1]\) in coordinates \([Z:U:V]\). At every other point at infinity \(U\ne0\), the common leading term \(U^b\) makes the ratios regular with value one. All their possible divisor support is therefore among those \(s\) branches.

**If any ratio is not a scalar on the curve, then \(s\ge n\).** More precisely the permutation field of those branches must contain the splitting field of \(H(X)-t\).

Indeed the sheet group is \(S_n\), the classical example of [Serre, *Topics in Galois Theory*, §4.4, p. 42](https://www.ms.uky.edu/~sohum/ma561/notes/workspace/books/serre_galois_theory.pdf#page=57) of an extension with ramification type \((n,n-1,2)\). For \(n>2\) it is transitive, with an \((n-1)\)-cycle fixing one letter from recurrence and a transposition from the simple interior ramification. The first two properties give double transitivity, so the conjugates of the transposition generate \(S_n\). Degree two is immediate. These cycle types follow from the displayed polynomial in characteristic zero.

In a common Galois closure the subgroup fixing all branches has normal image in \(S_n\). If this image is nontrivial, it acts transitively by primitivity. Then each branch has the same order of \(g_i\) for every sheet. The ratios have zero divisor on every complete normalized component and are constants there, by properness. These constants coincide at the shared mark because the ratios are regular units on the original curve. Reducedness then makes the ratio that single scalar on the entire curve. Thus a nonconstant ratio forces the subgroup to act trivially on the sheets. The claimed field containment follows, and \(n!\le s!\). In particular the branch-label splitting field must detect the simple ramification at the stationary value.

Since \(s\le l\), a nonconstant ratio requires \(k/d\le l\). When \(s<n\) and there is also a point at infinity with \(U\ne0\), every ratio is exactly one. If \(P\) is the only point at infinity, this argument does not force the scalar to be one.

## 5. The resultant measures the scalar and constrains the remaining case

Eliminate \(y\) from \(F(1,r,y,w),G(1,r,y,w)\). The second is monic in \(y\). Multiplication by the first in its free rank-\(b\) quotient has determinant a constant times \((w-r^4)^m\). Indeed the cokernel has sole support on the graph \(w=r^4\), and its length at the generic point of that graph is \(m\). Substitution and removal of the factor \(r^u\) in \(F\) give, up to a single nonzero constant,
\[
 \boxed{\operatorname{Res}_U(g_r,f_{h(r)})=r^{b(a-u)}(V-1)^m.}       \tag{1}
\]
Here the first input is monic; the formula is an identity over the punctured base, with the exponent allowed to be negative. For two sheets with parameters \(r,r'\), if \(g_r/g_{r'}=c\) is scalar modulo the common \(f_t\), taking the product over its \(U\)-roots yields
\[
 c^{\deg_U f_t}=(r/r')^{b(a-u)}.
\]
We use generic \(V\). If \(f_t\) is independent of \(U\), (1) itself forces \(u=a\) by comparing sheets. In particular if all the ratios equal one, then \(u=a\), since no nonzero power of \(r\) descends through a map identifying zero and one.

**Exact scalar ratios.** Suppose all ratios are scalars and \(L=\deg_U f_t>0\). Write \(A=b(a-u)\); (1) is invariant under \(\mu_d\), hence \(d\mid A\). On the rational [off-diagonal coincidence curve](longitudinal_recurrence_and_sheet_descent.md#2-an-exact-test-with-both-rows) with \(Y=\lambda X\), the scalar ratio belongs to \(\mathbf k(\lambda)\): proportional nonzero vectors defined over a field have a scalar in that field. Its \(L\)-th power is \(\lambda^{-A/d}\) by (1). The valuation at \(\lambda=0\) forces \(N=A/(dL)\in\mathbf Z\), so the ratio is \(\zeta\lambda^{-N}\) for a constant \(\zeta^L=1\). At its stationary diagonal point \(X=Y=(n-1)/n\), both mate rows and \((X/Y)^N\) are regular. The quotient by the primitive row \(f_H\) has no base torsion there: reduction of \(f_H\) modulo the local uniformizer is nonzero in the polynomial domain. Generic equality therefore extends to the diagonal, giving \((1-\zeta)[g_c]=0\). This mate class is nonzero because the actual plane intersection is finite of positive length, so \(\zeta=1\). Thus all scalar ratios are exactly \((X/Y)^N\). The twisted class \(X^{-N}[g_X]\) descends over \(\mathbf k(t)\) and has a regular representative near \(t=0\) on the simple branch \(X=1\); pulling back extends it at \(X=0\) by the same torsion-free argument below. This does not force \(N=0\). If \(F\) contains the other tangent line \(y=w=0\), evaluating the unit there gives \(c=(r/r')^{-2b}\) and thus \(u=a+2L\). This forces \(F|_{w=0}\) to be proportional to \(x^{a-L}y^L\), since this is the only allowed monomial of weight at least \(a+2L\) with \(y\)-exponent at most \(L\).

**Suppose now all the ratios equal one.** The class of \(g_r\) modulo \(f_t\) descends and is regular at \(r=0\) in the normalized coordinates. To verify this last assertion, use the simple root \(X=1\) over \(t=0\). On this branch a regular representative exists, giving a representative over \(\mathbf k[[t]]\) by formal inversion. Pull it back near \(r=0\). The equality extends after clearing Laurent denominators since \(f_0\ne0\) and the quotient by \(f_{h(r)}\) has no base torsion.

The term \(x^a\) must occur in \(F\). Otherwise, since \(u=a\), it vanishes on \(y=w=0\), and the mate restricts there to a nonzero multiple of \(x^b\). Evaluation at \(U=V=0\) would give a pole \(r^{-2b}\) in the regular class just obtained.

Let \(F_a^{\rm wt}\) denote the lowest weight piece, of weight \(a\). **It must be divisible by \(x\).** Otherwise \(F_a^{\rm wt}\) has neither \(x\) nor \(z\) as a factor, the latter by the \(x^a\) term. If \(G\) has lowest weight \(v<3b\), regularity of \(r^{-3b}G\bmod f_{h(r)}\) forces its coefficient at \(v\) to be divisible by \(f_0\) in \(\mathbf k[U,V]\). On the open \(zx\ne0\) this says \(F_a^{\rm wt}\mid G_v^{\rm wt}\). Coprimality with \(zx\) makes this global. Subtract the corresponding homogeneous multiple of \(F\), preserving both regularity and the restriction \(y^b\) on \(V(z,x)\). Iterate until the mate has minimum weight \(3b\). Both first normal coefficients then vanish on \(V(z,w)\), since the sole possible term \(wy^{b-1}\) was excluded by the tangent-line restriction. The critical residue gives a contradiction.

At recurrence \(f_0\) therefore has all its monomials \(U^i V^j\) satisfying \(3i+4j\le a-1\). Put \(l_0=\deg f_0\). The recurrent mate still has leading term \(U^b\), so \(l_0 b\ge m\). If \(l_0=a/4\), the missing term \(V^{l_0}\) forces an intersection at infinity in addition to the full affine Bézout count, impossible. Hence
\[
 \boxed{\frac a4<l_0\le\left\lfloor\frac{a-1}{3}\right\rfloor .}
\]
For example, \(a=6,8,9,12\) leave no integer in this interval. These exclusions require the equal-ratio conclusion, not merely projective descent of the smaller equation.

## 6. What this resolves

The degree threshold recovers one plane equation. For the indicated \(R=d\) cover, either the second equation can vary through units, which requires a sufficiently large branch permutation field in the geometrically reduced case with shared mark, or one faces scalar ratios. Formula (1) tests those scalars. If the ratios are one the recurrent curve has the strict degree interval above. Nonreduced generic plane curves can have nilpotent units not detected by branch divisors, and a single point at infinity may leave a nontrivial scalar. Even the strict interval is nonempty for many degrees.

These are restrictions on existence within a prescribed cover. They do not bound all local Cartier indices or force a smaller section to descend on a generically singular surface. Nor do they exclude a presentation on a different surface of smaller degrees. No proof or counterexample to the general proposed degree reduction follows here.

## Provenance and review

December 22–23 consolidation of `STCI-large-degree-and-plane-units.md`. The two-row recurrence test and the orientation limitation are retained in the [companion descent argument](longitudinal_recurrence_and_sheet_descent.md). Independent reconstruction checked factor lifting, generic lengths, branch permutations, the resultant, and homogeneous cancellation. The creative and constructive reviews extended the branch argument to squarefree carriers and used the stationary diagonal to remove the scalar root-of-unity ambiguity; fresh correctness review reconstructed both extensions. No claim of a universal degree-ratio bound or of novelty is made.
