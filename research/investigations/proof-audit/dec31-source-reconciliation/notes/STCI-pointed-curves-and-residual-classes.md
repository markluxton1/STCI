# Recognizing the pointed curves and comparing the residual divisors

Work over an algebraically closed field \(k\) of characteristic zero. Fix the identification \(K=k(C)=k(u)\) and the map
\[
 c([s:t])=[s^4:s^3t:st^3:t^4],\qquad u=t/s .
\]
We study the seven-point construction of *One rational point over \(k(C)\)*. This is a recognition result for that construction. A different rational extension of \(u\) to the ambient space may give a different curve.

**Main conclusions.** The affine pointed curve determines the surface degree for a general auxiliary pencil. A test using linear series on its intrinsic completion detects whether one constant equation over \(k\) gives all the cuts. The six special systems have only three full divisor classes. Their residual classes detect the local equation removed at the mark. For the opposite quartic pencils with a general matched tangent, the difference of the residual classes has infinite order as soon as the marked multiplicity reaches three.

## 1. Hypotheses and existing results

For an integral \(S=V(F_a)\) containing \(C\), take a general binary septic \(D\) and quadratic lifts \(A|_C=sD,\ B|_C=tD\). Put
\[
 M_u=V(B-uA),\quad X=S_K\cap M_u,\quad
 Y=X\setminus\{p_1,\ldots,p_7\},\quad P=c([1:u]),
\]
where \(p_i\) are the images of the roots of \(D\). Write \(H\) for the hyperplane class, specifying the curve or surface when necessary. Then \(R=\mathcal O_{Y,P}=\mathcal O_{S,\eta_C}\) by the graph of \(B/A\). Write \(r=e(R)\) for the multiplicity, \(\bar R\) for the semilocal normalization, \(\delta=\dim_K(\bar R/R)\), and \(h\) for the number of **geometric** branches at \(P\).

We use the general choices established in the previous note. All the pencil members on \(S\) are integral and reduced. The generic auxiliary quadric is smooth, and the seven fixed points have distinct parameters in linear general position in \(\mathbf P^3\). We also take the roots in the good locus for normalization described below. These choices impose no generality on \(S\). Smoothness of \(M_u\) follows since, with the parameter and septic varying, the quadrics sweep a dense open in the space of quadrics. General position follows from nondegeneracy of \(C\).

Three existing results are particularly relevant.

* [Cools, D'Adderio, Jensen and Panizzut, Theorem 26 and Lemma 27](https://arxiv.org/pdf/1709.07254#page=15) treat generalized divisors on an irreducible curve of bidegree \((m,n)\) on a split smooth quadric, for rank at least zero and degree at most \(2(mn-m-n)\). Apply this over \(\bar K\). For \(a\ge3\) this bounds the degree of a pencil below by \(a\). Below we also identify the equality pencils for actual morphisms.
* [Benoist, §0.1](https://arxiv.org/pdf/1212.4862) gives the parameter bundle for a codimension-two complete intersection of unequal degrees. The higher equation is defined modulo the lower one. For a curve over \(K\), descent to a constant higher equation is an additional question.
* [Hartshorne–Polini, §§2–4](https://arxiv.org/pdf/1301.3222) describe almost-Cartier classes and normalization. The [existing pencil proof](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/curve.tex) computes a related group for a general pencil. Here we remove the seven fixed points of \(C\) from the generic curve. This changes the group.

The arguments below adapt those inputs to this particular marking and compare the [six torus systems](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/single_orbit_hilbert_surface.md). They do not decide STCI existence or claim literature priority.

## 2. Recover the degree before choosing an embedding

Let \(Z\) be the projective completion of \(Y\) regular at the added points. It is intrinsic. Take any projective completion and normalize only over its boundary, retaining the actual local rings of \(Y\). Uniqueness follows from the unique regular model at the missing valuations.

For the general construction one has
\[
 \boxed{\quad \#(Z\setminus Y)=7h,\qquad
                 (a-1)^2=p_a(Z)+7\delta .\quad}                 \tag{1}
\]
The boundary points on \(Z\) are \(K\)-rational. The use of arithmetic genus keeps singularities inside \(Y\) in the formula.

**Proof.** Normalize \(S\) by \(\nu:S^\nu\to S\). Above a general point of \(C\), the normal surface is smooth and the reduced inverse curves are disjoint, smooth and étale over \(C\). Their degrees sum to \(h\). The restriction of \(B-uA\) to \(C_K\) is \((t-us)D\), with a simple zero at each fixed mark. The cut upstairs is therefore smooth at all the inverse points of each mark and gives the local normalization there. These points come from \(k\)-points above a fixed \(k\)-point.

To check the colength, filter \(\nu_*\mathcal O_{S^\nu}/\mathcal O_S\) by powers of \(I_C\) near the general part of \(C\). Its graded pieces are locally free there on \(C\), of total rank \(\delta\). This follows by shrinking away the other components of the support and applying generic freeness to the finitely many pieces. The cut is a nonzerodivisor on every piece and has length one on \(C\) at each mark. Restricting the filtration thus gives length \(\delta\) at each deleted point. The quotient between \(Z\) and \(X\) has total length \(7\delta\). Adjunction for the \((2,a)\) complete intersection gives \(p_a(X)=(a-1)^2\). This proves (1).

For \(a>2\) there is a useful bound on the search for the hyperplane bundle \(L\) on \(Z\). For \(\rho:Z\to X\) the partial normalization, \(L=\rho^*\mathcal O_X(1)\) satisfies
\[
              L^{a-2}=\omega_Z(E),\qquad
              E\ge0,\quad \operatorname{Supp}E\subset Z\setminus Y,
              \quad \deg E=14\delta .                            \tag{2}
\]
Indeed finite duality identifies \(\omega_Z\) with the pullback of \(\omega_X\) times the conductor, since \(X\) is Gorenstein. The conductor is invertible on \(Z\) and equals \(\mathcal O_Z(-E)\). Comparing degrees gives the formula. Thus there are finitely many possible divisors \(E\), and finitely many roots for each over \(\bar K\) in characteristic zero, by finiteness of fixed-order torsion on the generalized Jacobian. The choice of four sections can still vary. See [finite duality](https://stacks.math.columbia.edu/tag/0AU3) and [the conductor discussion in Gorenstein curve singularities of genus three](https://doi.org/10.1007/s11565-024-00495-8).

## 3. An intrinsic recognition test

Here is a test with the pointed affine \(K\)-curve as input. For general pencils start with (1), and optionally (2). The following three steps also characterize realization for any proposed degree and the stated position and smoothness conditions without assuming (1) in advance.

1. **Linear series.** On \(Z\), seek a base-point-free four-dimensional \(K\)-space of sections of a degree-\(2a\) line bundle. Its map must identify \(Y\) isomorphically with the complement of exactly seven distinct rational points on its integral image \(X\), sending the whole boundary to those points. Require that \(X\) lie on a smooth quadric and have bidegree \((a,a)\) over \(\bar K\). Equivalently, over \(\bar K\) use two degree-\(a\) maps to \(\mathbf P^1\) whose product has that image and descends under the Segre embedding. The two individual rulings can be conjugate.
2. **Constant coordinates.** Use five boundary images forming a projective frame to place them at the standard frame. Require the remaining two to be constant over \(k\). All such coordinate choices now differ by \(\operatorname{PGL}_4(k)\). In these coordinates require the trajectory of \(P\) to be \(k\)-projectively equivalent to \(c([1:u])\) with the specified parameter, with all seven points on that same quartic. This fixes coordinates uniquely because fixing the entire parametrized curve fixes a frame. Read \(D\) off the seven parameters up to scalar.
3. **Equations over the two fields.** In this frame test the quadratic relations for one of the form \(B-uA\) with \(A,B\) constant and restrictions \(sD,tD\). Require this to be a smooth quadric containing the image. For \(a>2\) it is the only quadric up to scalar. Finally test whether the line of higher equations has degree zero as described below. If the version needed is the pencil with the lifting property, also require every member on the recovered surface to be integral and a base point to lie off \(C\). These last properties hold on the general locus of the construction. The additional general-position properties used in (1) and §4 can likewise be checked on this realization.

To see the last test geometrically, put \(S_j=k[z,x,y,w]_j\) and form on the parameter line
\[
 0\longrightarrow S_{a-2}\otimes\mathcal O(-1)
 \xrightarrow{\ sB-tA\ } S_a\otimes\mathcal O
 \longrightarrow \mathcal V_a\longrightarrow0 .
\]
On \(M_u\) the image \(X\) is a divisor of class \(aH\). Over \(\bar K\) this follows from bidegree, and the one-dimensional kernel defining the divisor descends by linear algebra. Its defining line in the generic fiber of \(\mathcal V_a\) extends by saturation to a line subbundle \(\Lambda\). Then
\[
 \boxed{\ \deg\Lambda=0
  \ \Longleftrightarrow\
  \ker(S_a\longrightarrow H^0(Z,L^a))\ne0.\ }                  \tag{3}
\]
The map on the right uses **constant** polynomials. Indeed \(H^0(\mathcal V_a)=S_a\) since \(H^0\) and \(H^1\) of \(\mathcal O(-1)\) vanish. A degree-zero line has a nowhere vanishing section, giving a constant equation \(F\). Conversely a nonzero constant relation restricts nontrivially on the moving quadric since no fixed polynomial is divisible by all its distinct integral general members. Its restriction cuts exactly \(X\), by degree. Thus \(F\) is irreducible, since a proper factorization would give a sum of nonempty positive divisors on the quadric. It contains \(C\) because it vanishes at \(P\). It cannot have a whole pencil member as a factor, including when \(a=2\) since no member contains \(C\). Its class in \(\mathcal V_a\) therefore never vanishes. This proves (3), the sufficiency of the test and uniqueness of the recovered surface for a fixed valid frame. In degree two the constant equation must be the unique quadric of \(C\).

**How much choice is real?** On a fixed valid \(X_{\bar K}\), for \(a\ge3\) the only morphisms to \(\mathbf P^1\) of degree at most \(a\), up to target coordinates, are the two rulings. Indeed a general fiber of a nonconstant map of degree \(d\) consists of \(d\) distinct smooth points in characteristic zero. It imposes at most \(d-1\) conditions on \(\omega_X=\mathcal O_X(a-2)\) by [Gorenstein Riemann–Roch](https://stacks.math.columbia.edu/tag/0BS6). For \(d<a\), products of \(d-1\) planes separate the points. For \(d=a\), if the points are noncollinear, for each of them two of the others span a line missing it. One plane through that line and \(a-3\) further planes separate the chosen point. Thus the fiber lies on a line, necessarily a ruling since it meets the quadric in at least three points. The family uses one ruling by irreducibility, and its fibers exhaust that pencil.

Consequently for \(a>2\) the actual completion \(X\) determines the hyperplane system by multiplying the two ruling pencils. When \(P\) is smooth, (1) gives \(X=Z\) in the general construction. In this case the abstract pointed affine curve recovers the surface uniquely. When \(P\) is singular we have an existence criterion using linear series on \(Z\). The image supplies the missing local rings. We have not proved that all successful series give the same completion.

**Why descent matters.** For \(a\ge3\) fix a good auxiliary pencil and take general \(F_0,F_1\in I_C(a)\). The curve cut on \(M_u\) by \(F_0+uF_1\) has the same eight marks and bidegree. It is smooth for a general choice. The ideal of \(C\) is generated through degree three, since on the fixed quadric the degree-three equations modulo its equation are the graph equation of type \((1,3)\) times all sections of \(\mathcal O(2,0)\). Hence the restricted system has precisely eight simple base points, with differentials spanning the cotangent space there. Bertini handles the complement. Smoothness and the connectedness of an ample \((a,a)\) cut give geometric integrality. The section \(sF_0+tF_1\) of \(\mathcal V_a(1)\) is nowhere zero for general choices. For fixed parameter the image of \(I_C(a)\) modulo the member contains a space of dimension at least two, using multiples of the fixed quadric of \(C\), coprime to that member. Thus vanishing costs at least two conditions and the parameter varies in dimension one. Here \(\Lambda=\mathcal O(-1)\). Even with the correct geometric curve, frame and marks, descent can fail.

## 4. The ambient and local parts of the Picard group

Throughout, \(\operatorname{Pic}(Y)\) means line bundles on the actual \(K\)-curve. For a general auxiliary pencil the remaining base points \(b_j\) on \(S\) are smooth and simple. Their number is \(N=4a-7r\), and
\[
 \boxed{\operatorname{Pic}(Y)\simeq
 \big(\operatorname{APic}(S)\oplus\textstyle\bigoplus_{j=1}^{N}\mathbf Z[b_j]\big)
 /\langle 2H-\textstyle\sum_j[b_j]\rangle .}                    \tag{4}
\]
Here \(\operatorname{APic}\) denotes Cartier classes after allowing deletion of finitely many points. In particular this group of surface classes injects, with free cokernel of rank \(N-1\).

**Base points.** On the fixed quadric \(Q=V(zw-xy)\) use \([z:x:y:w]=[1:v:y:vy]\). Write
\(D(1,v)=D_0(v^3)+vD_1(v^3)+v^2D_2(v^3)\).
On this chart the restrictions of \(A,B\) satisfy
\[
 A=D_0(y)+vD_1(y)+v^2D_2(y),\qquad B-vA=(y-v^3)D_2(y).
\]
The eighth intersection on \(Q\), in addition to the seven roots, is the point with \(D_2(y)=0,\ v=-D_0(y)/D_1(y)\). It is simple and varies densely on \(Q\), so it avoids a fixed \(S\ne Q\). The intersection has length eight, so all seven roots are simple there as well. Varying the two multiples of \(zw-xy\) in the lifts gives arbitrary tangent directions for \(V(A,B)\) transverse to \(Q\) at each root. General choices avoid the tangent cone to \(S\) there, so each root costs \(r\). Off \(Q\), the base points form a general fiber of the two ratios of fixed lifts to \(zw-xy\) on \(S\setminus Q\). This fiber is reduced and in the smooth locus by generic smoothness in characteristic zero, or empty if the map is not dominant. Bézout gives \(N\). For \(S=Q\) the eighth point gives \(N=1\). Otherwise \(S|_Q\ge rC\) gives \(3r\le a\), so \(N>0\).

**Class groups.** Delete the seven fixed points from \(S\), which leaves \(\operatorname{APic}\) unchanged, and blow up the \(N\) remaining smooth base points. This adds the free exceptional classes since these points are locally factorial. The generic fiber of the resulting morphism is \(Y\). In the presentation of almost-Cartier classes by rational equations at codimension-one points modulo local units and global rational functions, restricting to the generic fiber discards exactly the vertical terms. Indeed the horizontal local rings are unchanged and are the local rings at the closed points of \(Y\). Every vertical prime is an entire reduced member, hence has a DVR at its generic point and common class \(2H-\sum_j[b_j]\). This proves (4). Compare [Ulmer, §4.1](https://math.stanford.edu/~conrad/BSDseminar/refs/Ulmer.pdf) for the horizontal and vertical argument on regular models. As a check, on \(S=Q\) equation (4) gives \(\mathbf Z^2\), with \(H=(1,1)\) and \([P]=(1,3)\) in suitable order.

**The local unit group really survives on this affine curve.** Let \(\partial_P(f)\) be the class of the Cartier divisor with local equation \(f\in K(Y)^\times\) at \(P\) and trivial equation elsewhere. Then
\[
              \bar R^\times/R^\times
                  \ \lhook\joinrel\longrightarrow\ \operatorname{Pic}(Y)
                 \quad\text{via }\partial_P .                    \tag{5}
\]
Its image disappears upon normalizing \(P\).

To prove injectivity we need \(\Gamma(Y^\nu,\mathcal O^\times)=K^\times\). A unit upstairs is a rational function on the normalization \(S^\nu\) with order zero at all horizontal primes. Every vertical prime of \(S\) stays a single prime with the same multiplicity upstairs, since the normalization is finite and the generic ring there is a DVR. Divide by the fiber equations to their signed orders \(m_\lambda\). The result has zero divisor as a rational section of the pullback of \(\mathcal O_S(-2\sum m_\lambda)\). Normality makes it a trivialization and ampleness forces \(\sum m_\lambda=0\). Projectivity then makes the corrected function constant. Undoing the division only introduces a rational function of \(B/A=u\). Now a principal Cartier divisor representing a class on the left of (5) would come from just such a unit on \(Y^\nu\), hence from \(K^\times\), proving (5).

## 5. The six systems as divisors

At \(P\), use the characters
\[
 q=\frac{xy}{zw},\qquad \eta=\frac{zy^2}{x^2w},\qquad
 \xi=q-1,\quad\zeta=\eta-1,\qquad
 U=\eta/q,\ V=\eta/q^2,\ U'=1/(q\eta),\ V'=1/(q^2\eta).
\]
The characters \(q,\eta\) with \(x/z\) give coordinates on the dense torus. The auxiliary quadric meets \(C\) simply at \(P\), so \(\xi,\zeta\) are parameters on \(M_u\) there. Their images generate the maximal ideal of \(R\). In particular \(r\) is the multiplicity of a plane curve germ.

The table divides each system by its first monomial, a unit in a local frame at \(P\). The last column records the members through \(C\) on the projective line of normal directions, with slope \(\lambda=\zeta/\xi\).

| System | Ordered monomials | Local ratios | Full class | Slope |
|---|---|---|---|---|
| Quadric | \(zw,xy\) | \(1,q\) | \(2H\) | \(\infty\) |
| First cubic | \(x^3,z^2y\) | \(1,U\) | \(3H\) | \(1\) |
| Middle cubic | \(x^2w,zy^2\) | \(1,\eta\) | \(3H\) | \(0\) |
| Opposite cubic | \(y^3,xw^2\) | \(1,U'\) | \(3H\) | \(-1\) |
| First quartic net | \(x^4,z^2xy,z^3w\) | \(1,U,V\) | \(4H\) | all |
| Opposite quartic net | \(y^4,w^2xy,w^3z\) | \(1,U',V'\) | \(4H\) | all |

A member of a net contains \(C\) exactly when its coefficients sum to zero. The quadric and the three cubic directions form a harmonic quadruple, ordered as \((\infty,0;1,-1)\). This is a statement in the normal plane before passage to the tangent space of a smooth \(Y\).

For a degree-\(d\) member \(T\) with nonzero restriction, split its zero Cartier divisor into the part at \(P\) and the residual divisor \(R_T\) away from \(P\). Then
\[
                [R_T]=dH-\partial_P(T).                        \tag{6}
\]
Here \(T\) in the local term means a local equation in any frame. When \(P\) is regular this term is just \(\operatorname{ord}_P(T)[P]\). When \(P\) is singular, forms of the same order on every normalized branch can give different residual classes. Equation (5) identifies their difference with the local ratio modulo \(R^\times\). If a member is identically zero on the carrier it supplies a relation among sections and has no divisor of this kind.

For a fixed proper probe through \(C\), with colength \(e\) at \(P\), general choices of the auxiliary pencil give \(\deg R_T=2ad-8e\) on \(Y\). Indeed the cycle on \(S\) has coefficient \(e\) along \(C\) and its other components avoid the seven general fixed points. This degree statement concerns the actual residual cycle. It need not hold simultaneously for all probes chosen after fixing the seven points. Formula (6) always holds.

## 6. Compare the two quartic pencils at the same direction

A useful feature of the nets is that one can compare their residual classes without choosing a branch. For finite \(\lambda\) use the following local equations, up to units,
\[
 L_+=q^2-\eta(1+(2-\lambda)\xi),\qquad
 L_-=q^2\eta-1-(2+\lambda)\xi.
\]
They come from the table by clearing invertible monomials. Both have tangent \(\zeta=\lambda\xi\). This compares equal tangents. Literal endpoint reversal takes \(\lambda\) to \(-\lambda\).

Suppose this direction is transverse to every geometric branch of \(Y\) at \(P\). Then both colengths are \(r\), and the ratio \(-L_-/L_+\) is a unit on the normalization with residue one at every branch. By (5)–(6),
\[
 [R_+]=[R_-]\quad\Longleftrightarrow\quad
 L_-/L_+\in R^\times
 \quad\Longleftrightarrow\quad L_-=0\text{ in }R/(L_+).
\]
The last implication back to a unit uses equal colengths. The smooth transverse section \(L_+=0\) gives \(R/(L_+)=K[\xi]/(\xi^r)\), as one sees equally after completion. Eliminating \(\eta\) gives
\[
 L_-\bmod L_+
 =\frac{(1+\xi)^4-(1+(2-\lambda)\xi)(1+(2+\lambda)\xi)}
             {1+(2-\lambda)\xi}
 =\frac{\xi^2(\lambda^2+2+4\xi+\xi^2)}
             {1+(2-\lambda)\xi}.
\]
Thus the uniform test is divisibility of this numerator by \(\xi^r\). The matched residual classes agree precisely for \(r\le2\), or for \(r=3\) with \(\lambda^2=-2\). At infinity both local equations are associates of \(\xi\), whenever nonzero.

Whenever the finite transverse comparison gives a nonzero difference, that class has infinite order. Indeed the ratio with sign chosen above is a principal unit at all branches. Modulo the conductor the logarithm identifies such units with an additive space in characteristic zero, and the subgroup from \(R\) with a linear subspace. The quotient is torsion free. This also explains why normalization loses the difference.

### What the shared tangent detects

For a nontangent linear equation \(\ell\), set \(R_1=R[\mathfrak m/\ell]\), the semilocal ring over \(P\) of the first blowup, and \(\Delta=\operatorname{Proj}\operatorname{gr}_{\mathfrak m}R\). This is the length-\(r\) tangent scheme in the line of directions. Ratios of transverse cuts lie in \(R_1^\times\), so their differences in (5) belong to a subgroup with a natural quotient
\[
 R_1^\times/R^\times\twoheadrightarrow
  \Gamma(\Delta,\mathcal O_\Delta)^\times/K^\times .
\]
This follows by reduction modulo \(\mathfrak mR_1\). Units lift in the semilocal ring. The quotient is the generalized Jacobian of the direction line with modulus \(\Delta\), by the usual rigidified description on \(\mathbf P^1\). In it the comparison of two directions is the ratio of their linear equations on \(\Delta\). Both quartic pencils give the same map there. The calculation above measures exactly when two matched members already differ in the kernel of this quotient. See Serre, *Algebraic Groups and Class Fields*, Chapter V.

## 7. What the full quartic net adds with a trivialization

Here the input is stronger than the classes in (6). Put \(Z_n=\operatorname{Spec}(R/\mathfrak m^{n+1})\). A section nonzero at \(P\) trivializes its line bundle there. Keep this trivialization as the section varies. The kernel of the forgetful map for line bundles trivialized on \(Z_n\) is
\[
 \ker\big(\operatorname{Pic}(Y,Z_n)\to\operatorname{Pic}(Y)\big)
  =(R/\mathfrak m^{n+1})^\times/K^\times .
\]
Indeed two trivializations differ by a unit on \(Z_n\), up to a unit on \(Y\), and the latter are constants by §4. This is an elementary statement about groups of line bundles. Compare [Achet, §3.2](https://arxiv.org/pdf/1610.02240#page=17) for the proper rigidified Picard functor.

Write \(f=U-1,\ g=V-1\). These generate \(\mathfrak m\) since the exponent change from \(q,\eta\) is unimodular. Comparing a general first-net section of value one with the first monomial gives the family
\[
                       1+\alpha f+\beta g .
\]
Use the characteristic-zero vector group structure on the principal units, or explicitly use the terminating logarithm. Its coefficient of \(\alpha^i\beta^j\), for \(1\le i+j\le n\), is
\[
                (-1)^{i+j-1}\frac{(i+j-1)!}{i!j!}f^i g^j.
\]
Consequently the linear relations among the rescaled coefficient vectors give exactly the relations of the monomials in the truncated ring. Taking the quotient of \(K[F,G]/(F,G)^{n+1}\) by these relations recovers \(R/\mathfrak m^{n+1}\) with multiplication and distinguished generators. The opposite net has the same property. This uses the parametrized family in the rigidified group with its linear structure. An abstract group of classes alone does not supply that input.

There is a finite consequence for an actual realization with its auxiliary pencil known. Put \(n=\lfloor a^2/4\rfloor\). In the recovered ring solve
\[
 (B-uA)(1,v,v^3(1+f),v^4(1+g))=0,\qquad v\equiv u\bmod\mathfrak m .
\]
There is a unique lift since the derivative on the reduced curve is \(D(1,u)\ne0\). Evaluate degree-\(a\) forms over \(k\) in those four coordinates. The kernel is \(kF_a\). Any independent form would cut \(S\) properly with generic length along \(C\) at least \(\operatorname{length}(R/\mathfrak m^{n+1})\ge n+1\). This contradicts \(4(n+1)>a^2\) by Bézout. Compare the [finite normal-jet argument](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/finite_normal_jets.md).

The distinction is useful. The ordinary residual classes see a discrepancy between two transverse sections with the same tangent. The parametrized trivializations recover their entire finite local algebra. Neither assertion by itself decides whether a positive multiple of \(H\) has a representative supported just at \(P\).
