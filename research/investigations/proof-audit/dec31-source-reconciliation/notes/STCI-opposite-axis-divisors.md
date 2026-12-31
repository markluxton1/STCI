# Opposite axis divisors on a carrier of the rational quartic

30 December 2026 · Research note · Algebraically closed field of characteristic zero

## What survives comparison

There are two distinct questions. The spaces of relations on the two axes need not correspond. They can both be nonzero and give orthogonal subspaces of the intersection lattice, even on a smooth surface containing the quartic. But corrections arising from actual marked plane equations must give **the same class with the same scale**. Intersections along the joining lines measure whether that is possible.

There is a stronger restriction on the particular class of interest. On a smooth carrier of degree \(a\ge3\) containing neither axis, even **one** of the two full generic plane equations is impossible in every positive degree. The proof below counts the intersections of components of reducible members and uses the three fixed endpoint intersections. A version for normal carriers separates the role of singularities on \(C\) from singularities at intersections of components.

These are deductions for the endpoint pencils. No literature priority is claimed. They do not exclude the general singular carriers in the STCI problem.

## 1. Setting and established inputs

Let \(X=V(F_a)\) be an integral normal hypersurface in \(\mathbf P^3_{z,x,y,w}\), with hyperplane class \(H\). Use the notation
\[
 C=[s^4:s^3t:st^3:t^4],\qquad
 B=V(z,x),\quad A=V(y,w)
\]
and assume that \(X\) contains \(C\) and neither axis. Write \(u=x/z,\ v=w/y\). The \(u\)-planes pass through \(B\), the \(v\)-planes through \(A\). A full marked equation of degree \(b\) cuts its actual generic plane curve at the moving point with colength \(m\) and the fixed endpoint with colength \(3m\), where \(ab=4m\). No other zeros are allowed. For \(u\) the endpoint is \(E=p_\infty\).

The [plane-bundle discussion](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/plane_pencil_equation_bundles.md) explains the distinction between a full generic cut and a global presentation. [Laface–Ugaglia, Proposition 2.1](https://iris.unipa.it/retrieve/2f62da9e-79b3-4556-919f-fa1ef64fa25a/1708.02797.pdf) gives the kernel of restriction on classes to a generic fiber of a proper map of normal varieties in their setting. On a smooth resolved surface, the intersection matrix of a connected fiber is negative semidefinite with radical spanned by the full fiber, by [Zariski's lemma, §4.5](https://www-fourier.univ-grenoble-alpes.fr/~peters/Books/QuadraticForms/QuadForms.pdf). Neither result identifies the kernels for two different maps. The standard theory of [completely reducible hypersurfaces in a pencil](https://w3.impa.br/~jvp/py-ren2.pdf) addresses different incidence hypotheses.

On normal surfaces all numerical products below use [Mumford pullback, §2.1](https://link.springer.com/article/10.1007/s10231-024-01460-0). On a resolution add the unique rational exceptional combination orthogonalizing the strict transform against the exceptional curves. Distinct primes have nonnegative products, and Cartier intersections agree with ordinary local lengths. The recent [degree bound, Theorem 1.1 and §2](https://hexagonmath.org/pdf/2612.05475v1) concerns global mates and also uses local adjunction corrections. The issue here is how much of a hyperplane-class discrepancy a single pencil can hide.

## 2. The part of a relation that measures the moving point

Write the members and axis divisors of the first pencil as
\[
 H_t=\sum_i e_{ti}D_{ti},\qquad d_{ti}=\deg D_{ti},\qquad
 Z_{ti}=D_{ti}|_B,\quad \sum_i e_{ti} Z_{ti}=Z=X\cap B.
\]
Restriction to \(B\) takes place inside the individual plane. Regard \(Z_{ti}\) as actual divisors on the line, retaining every multiplicity. A generic equation gives a rational section \(g\) on \(X\) and
\[
 \mathrm{div}(g)/m=C+\sum c_{ti}D_{ti},\qquad
 \sum c_{ti} Z_{ti}=0.                                      \tag{1}
\]
Indeed the off-axis generic fiber sees every horizontal prime. Cutting by a second generic plane of the same pencil and subtracting the fixed contribution of \(3E\) gives the last equality point by point. Locally one cuts a numerator and denominator separately and subtracts their proper intersection lengths.

Replace \(c_{ti}\) by \(e_{ti} f_{ti}\) after subtracting the whole-member multiple \(\lambda_t H_t\), where \(\lambda_t=\sum_i d_{ti}c_{ti}/a\). Then \(\sum_t\lambda_t=0\) by (1), so the new expression has the same rational equivalence class and still balances. Put
\[
 U=\sum e_{ti} f_{ti}D_{ti},\qquad
 \sum_i e_{ti}d_{ti} f_{ti}=0,\qquad
 U\sim_{\mathbf Q} D=\frac4aH-C.                           \tag{2}
\]
Only reducible supports can contribute. Only finitely many occur since the generic off-axis fiber is integral with a smooth rational moving point, and there is no fixed curve.

For the rest of this section assume \(X\) smooth at the fixed endpoint. Put \(r=Z(E)\ge3\). Then the numbers
\[
 p_{ti}=e_{ti}\left(C\cdot D_{ti}-\frac3r Z_{ti}(E)\right)
\]
are **nonnegative and sum to one in every plane**. The sum follows from \(H\cdot C=4\). To see nonnegativity, \(B\cap C\) is the length-three subscheme at \(E\), contained in \(Z\) and in \(C\). Locally cut by an equation of \(D_{ti}\) on the smooth surface. Its intersection length with this subscheme is \(\min(3,Z_{ti}(E))\), since \(Z\) is curvilinear. This is at least \(3Z_{ti}(E)/r\). Any further local contributions are nonnegative.

By (1) the fixed terms drop out on pairing with \(U\). Thus a marked equation forces
\[
 \boxed{\quad \Delta:=\frac{16}{a}-C^2=-U^2=C\cdot U
                  =\sum_{t,i}p_{ti} f_{ti}.\quad}           \tag{3}
\]
In particular, if \(N\) members have reducible support and \(S=\sum e_{ti}d_{ti} f_{ti}^2\), centering gives
\[
 \Delta^2\le S\sum_t\left(\sum_i\frac{p_{ti}^2}{e_{ti}d_{ti}}-\frac1a\right)
              \le S N(1-1/a).                              \tag{4}
\]
In the middle expression sum over reducible members only. This is Cauchy–Schwarz with weights \(e_{ti}d_{ti}\), subtracting the degree distribution from \(p_t\). The estimate is independent of the mate degree. In particular the contact of order three has not been charged three times to each member.

## 3. How large can the vertical correction be?

Assume \(X\) smooth along \(Z\). For \(q\in Z\) put \(r_q=Z(q)\) and
\[
 \beta_{tq}=r_q^{-1}\sum_i e_{ti} f_{ti} Z_{ti}(q).
\]
Two distinct members meet only at the axis. At \(q\) at most one plane is tangent to \(X\), so in one of the two members the unique component through \(q\) is smooth of multiplicity one and accounts for the whole of \(r_q\). Intersecting with this component amounts locally to cutting by the whole plane. Consequently the product of the two weighted parts at \(q\) is \(r_q\beta_{tq}\beta_{sq}\). Summing across different members gives \(-\sum r_q\beta_{tq}^2\) in \(U^2\), by (1).

Within a member expand the square using \(D_{ti}\cdot H_t=d_{ti}\). Combining the two computations gives
\[
 -U^2=
 \sum_{t,i<j}e_{ti}e_{tj}(D_{ti}\cdot D_{tj})(f_{ti}-f_{tj})^2
 -S+\sum_{t,q} r_q\beta_{tq}^2 .                            \tag{5}
\]
If \(X\) is smooth wherever two components of the same member meet, their product is \(d_{ti}d_{tj}\). Indeed their intersection scheme in the plane is also their intersection scheme on the smooth surface. Weighted variance in (5) gives the exact formula
\[
             -U^2=(a-1)S+\sum_{t,q}r_q\beta_{tq}^2.         \tag{6}
\]
For arbitrary singular crossings replace the right side by that expression minus
\[
 T=\sum_{t,i<j}e_{ti}e_{tj}
       (d_{ti}d_{tj}-D_{ti}\cdot D_{tj})(f_{ti}-f_{tj})^2. \tag{7}
\]
Only singular crossings affect the difference. No sign assumption on the individual differences is needed.

### Counting the reducible members without a genericity assumption

Suppose all members are reduced and \(X\) is smooth along \(Z\). The polar scheme
\[
                        V(F,F_y,F_w)
\]
has length \(a(a-1)^2\). Off \(B\) it is supported at singular points of plane members, by Euler's identity. The general member is smooth off \(B\) by generic smoothness away from the finitely many singularities of \(X\). Every special member has only finitely many singular points by reducedness. On \(B\) the support is finite. Thus this is a proper complete intersection.

For each reducible member factor its plane equation as \(IJ\) with \(I,J\) relatively prime of positive degrees. The scheme \(I=J=0\) in that plane lies in the polar scheme, since both derivatives in the axis directions vanish modulo \((I,J)\). It has length at least \(a-1\). Schemes from different planes are disjoint even on \(B\), since a singular plane cut there has to be the unique tangent plane. Hence
\[
                              N\le a(a-1).                 \tag{8}
\]
For smooth hypersurfaces in characteristic zero reducedness is automatic. A repeated plane component would make the whole plane gradient vanish along it. The remaining normal derivative, of positive degree, has a zero on that projective curve, giving a singular point of \(X\).

### Consequences for the marked class

By (3), (4), (6) and (8), when the axis and all same-plane component crossings are smooth on \(X\) and members are reduced,
\[
                    0\le\Delta\le N/a\le a-1.               \tag{9}
\]
If \(X\) is smooth along \(C\), adjunction gives \(C^2=14-4a\). Then
\[
           \Delta-(a-1)=3a-13+16/a>0,
\]
since the quadratic \(3a^2-13a+16\) has negative discriminant. This proves the smooth-carrier assertion. It also excludes a full generic equation if all the smoothness just used holds but \(X\) has unrelated isolated singularities. The opposite pencil has the same proof.

When there are singular crossings, keep the other hypotheses of (8). If \(\Delta>0\) then \(S>0\) and (3)–(5) give the quantitative replacement
\[
                 \frac{T}{S}\ \ge\ a-1-\frac{N(1-1/a)}{\Delta}.       \tag{10}
\]
For \(X\) smooth along \(C\) this is strictly positive by (8). Thus any failure of the smooth calculation must use components with **different coefficients at singular crossings**. Singular points on just one component do not change (6). If both full generic equations exist and the two axes are in the smooth locus with all members reduced, (10) applies independently on both sides with the same \(\Delta\). The two sets of singular crossings need not coincide.

## 4. What the shared carrier forces across the two axes

Let \(W=\sum h_{sj}g_{sj}E_{sj}\) denote the centered correction for the opposite pencil, with component multiplicities \(h_{sj}\) and degrees \(d'_{sj}\). Use \(S_v=\sum h_{sj}d'_{sj}g_{sj}^2\) and \(S_u=S\). For every pair of members form the matrix
\[
        P^{ts}_{ij}=e_{ti}h_{sj}(D_{ti}\cdot E_{sj}).
\]
Its row and column sums are \(e_{ti}d_{ti}\) and \(h_{sj}d'_{sj}\) because both members represent \(H\). If there is no common component, entries are nonnegative and come from the intersections over the joining line of those planes. At a smooth point with reduced transverse cuts this just assigns each of the \(a\) intersections to a pair of components. At singular points use numerical intersections, allowing rational entries. A common component is necessarily the joining line itself. In that case the exact identity below still holds with the actual self-intersection, but the nonnegative matrix estimate need not hold.

The two actual marked equations imply \(U\sim_{\mathbf Q}W\sim_{\mathbf Q}D\). Thus
\[
 \boxed{
     -\sum_{t,s,i,j}P^{ts}_{ij} f_{ti} g_{sj}
          =-U^2=-W^2=\Delta .}                              \tag{11}
\]
The same equality of classes gives the stronger linear identity \(U\cdot U'=W\cdot U'\) against every test combination \(U'\) of components on the first side, and likewise on the second side. In particular the cross products determine the inner products with every balanced direction. Nothing about an arbitrary vector satisfying (1) on one axis implies these identities on the other.

**A direct lifting result.** Assume the axes and the same-plane component crossings are in the smooth locus of \(X\). Assume no line is shared by a pair of contributing members. Let \(N_u,N_v\) count the reducible members used on each side, or just bound these counts. Then
\[
 \begin{split}
 \Delta&\le\sqrt{N_uN_v}\sqrt{S_u S_v},\\
 \Delta&\ge(a-1)\sqrt{S_u S_v}.
 \end{split}
\]
For the first line use the two marginals and Cauchy–Schwarz in every matrix, then sum over the pairs of planes. The second follows from (6) on both sides. This calculation permits arbitrary component multiplicities.

Consequently \(N_uN_v<(a-1)^2\) forces **both centered corrections to vanish**. The same proof works with any upper bound smaller than \(a-1\) for the absolute mixed pairing on vectors of weighted norm one. In particular the actual joining-line incidences can improve the estimate even with many reducible planes. When singular crossings intervene, replace \((a-1)^2\) in the product comparison by the product of positive lower bounds for \(-U^2/S_u\) and \(-W^2/S_v\), obtained from (5) on the balanced spaces. No implication is drawn from a nonpositive lower bound.

For the lift, return to the original divisor of \(g_u\), before division by \(m\). Vanishing of the centered correction says that it is \(mC+\sum_t k_t H_t\), where \(\sum k_t=0\). If the multiplicities in each member have gcd one then \(k_t\) are integers. Thus
\[
                   g_u\prod_t\ell_t^{-k_t}
\]
has divisor \(mC\), is regular by normality, and has degree \(b\). If the gcd condition fails, take a power clearing the denominators. The same operation on the other side gives a proportional section in a common degree. Writing the corrected section as \(M_0/D_0\) in homogeneous coordinates, one obtains a polynomial \(G\) by solving \(M_0=D_0G+FJ\) in the indicated degrees. Solvability follows from the hypersurface sequence and \(H^1(\mathbf P^3,\mathcal O(k))=0\). For the original reduced-member situation this gives a lift in the original degree. This conclusion is conditional on existence of both full generic equations.

## 5. Independent dependencies on the very same smooth surface

Here is a construction for every \(a\ge11\). The lower limit makes the interpolation argument simple and is not asserted sharp.

Choose a general point \(q\in B\), a general point \(p\in A\), and four distinct general nonendpoint marks on \(C\). Join \(q\) to the first two by lines \(L_1,L_2\) and \(p\) to the other two by \(M_1,M_2\). Each line meets \(C\) simply in its chosen mark, misses the opposite axis, and the two pairs are skew across pairs. For the last assertion, projection from \(\overline{pq}\) gives a nonconstant pencil on \(C\), so general marks have different images. In each pair the lines belong to different planes of the indicated pencil. Write \(Y\) for the union of \(C\) and the four lines.

A general degree-\(a\) surface through \(Y\) is smooth and has exactly two reducible members in each pencil, each a chosen line plus an integral residual curve. Here are details to ensure the example controls the full relation spaces.

* The ideal of \(C\) is generated in degrees at most three, by the quadric and the degree-three lifts obtained by multiplying its equation on the quadric by the three opposite binary quadratics. Products with one linear form through each chosen line therefore give a basepoint-free system off \(Y\) in degree seven. For \(a\ge8\) it separates points and tangent directions there by multiplication by extra forms.
* For \(k\ge6\), restrictions from \(\mathbf P^3\) to \(Y\) in degree \(k\) are surjective. Start with \(C\), since products of the four coordinate monomials span every binary form of degree \(4k\) for \(k\ge2\). Add the lines in order. On a new line the restrictions of forms vanishing on \(C\) span the degree-\(j\) forms vanishing at the chosen mark for \(j\ge3\). Indeed \(Q\) cuts the mark and the axis point simply and there is a cubic through \(C\) nonzero at the axis point. Multiply by one plane through each previously added line. A skew line gives all binary linear forms on the new line, and a meeting line gives the factor vanishing at the common point. These products span exactly the corrections required at each step.
* Thus \(H^1(\mathcal I_Y(k))=0\) for \(k\ge6\). Also \(H^1(Y,\mathcal O_Y(5))=0\) by the same successive unions (each new line attaches at at most two points). Together with \(H^3(\mathcal I_Y(4))=0\) this gives 7-regularity, so \(\mathcal I_Y(7)\) is generated by global sections. Along the smooth parts of \(Y\) singularity at a point imposes two independent first-derivative conditions, and at its finitely many transverse double points at least one. Bertini off \(Y\) and this dimension count give smoothness.
* For a pencil plane containing none of the four lines the restriction of the system is all forms through the length-eight plane section of \(Y\), by \(H^1(\mathcal I_Y(a-1))=0\). The reducible locus among plane degree-\(a\) forms has codimension \(a-1\), by maximizing the dimension of the images of the product maps. In the restricted system it has codimension at least \(a-9\ge2\). Varying the plane costs one dimension. Thus all these members are integral for a general surface. For each of the four specified planes, remove the forced line. The products above give an immersion off the remaining finite base set after division by the line (a plane through that line restricts to its equation). Bertini gives an integral residual curve. Neither axis is contained since it is not in the base set.

On the first axis the two line components both cut \([q]\), and both residual curves cut \(Z-[q]\). After removing whole members, the entire balanced space is the line generated by \(L_1-L_2\). On the other side it is generated by \(M_1-M_2\). Adjunction on the smooth surface and the ordinary line intersections give
\[
 (L_1-L_2)^2=(M_1-M_2)^2=2-2a,\qquad
 (L_1-L_2)\cdot(M_1-M_2)=0.
\]
Thus both configurations have genuine dependencies and their nonzero classes cannot agree, even after rational rescaling. All four chosen lines meet \(C\). These are dependencies of the axis divisors, not a pair of marked equations.

## 6. What remains

The common carrier gives a mixed intersection pairing with specified marginals. The marked quartic selects one vector on each side, whose required squared length and mixed product are both \(16/a-C^2\) with the negative intersection form. The three fixed endpoint intersections disappear in (3). This is more restrictive than arbitrary dependence among the partitions.

For a normal carrier singular on an axis, the two-member local calculation in (5) can fail. For a singularity of \(X\) on \(C\), adjunction on a smooth neighborhood no longer computes \(C^2\). For singular crossings the correction (7) must be controlled. The full mixed identity (11) still holds for normal \(X\). No universal assertion that these remaining corrections vanish is made. For a nonnormal carrier one must retain the inverse branches and conductor as in the [fixed-carrier result](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/fixed_carrier_conductor_criterion.md). Numerical intersection identities alone do not give that descent.

Additional standard references include [Bertini smoothness](https://stacks.math.columbia.edu/tag/0FD6), [Bertini irreducibility](https://stacks.math.columbia.edu/tag/0G4F), [Castelnuovo–Mumford regularity](https://stacks.math.columbia.edu/tag/08A2), and [intersection products](https://stacks.math.columbia.edu/tag/0B08).
