# Spectral realization in cubic and quartic carrier degrees

**Status: independently reconstructed degree tests, 2026-11-30.** Independent correctness review covers the invariant-generator reduction, quartic-mate eliminant and projective resultant, its strictness, the exact (4,6) spectral image, and the (3,4k) balanced construction, including the coordinate-boundary checks. The [exact invariant quartic image](invariant_quartic_spectral_image.md) owns the general \(b\ge6\) inverse and the stronger resultant. The [conversation record](../../investigations/nov30-spectral-closure-chat/chronology.md) preserves the exploratory discussion. Work over an algebraically closed field of characteristic zero, with the slice coordinate used for elimination of the spectral projection of the full Chow form.

## Existing theory and repository boundary

Read [AGENTS](../../../AGENTS.md), [first-moment proof boundary](universal_first_moment_proof_boundary.md), [realization/moment separation](chow_realization_moment_separation.md), [exceptional quartic limits](quartic_hilbert_chow_limits.md), and [sign-invariant ACM result](../../results/chow_acm_parity_vanishing.md). The exceptional actual (4,4) CI cycle 2[C_{1,1}]+2[C_{1,-1}] is outside the **full** invariant realization closure; its toric limits retain the Chow point and CI Hilbert series but acquire embedded endpoint structure. This refutes full fixed-degree distinct-CI density. The depressed quartic spectral surjectivity is already established in the repository; do not claim it as new. Both phenomena explain why a full-Chow nonclosure does not imply spectral nonclosure.

Literature: D'Andrea–Jeronimo, [Rational formulas for traces in zero-dimensional algebras](https://arxiv.org/abs/math/0503721), AAECC 19 (2008), 495–516: multiplication traces in finite-dimensional algebras from generalized Chow forms; sparse-resultant formulas for torus complete intersections. D'Andrea–Sombra, [A Poisson formula for the sparse resultant](https://doi.org/10.1112/plms/pdu069), gives sparse eliminant product formulas with multiplicities. These are the general machinery for the slice; they do not provide an inclusion of arbitrary fixed-cycle CI limits in an invariant realization image. The concrete quartic-mate test below is an elementary consequence of the specific weight support. No exact published version of this test was located in the bounded search.

## A uniform spectral resultant for (4,b)

Let the entire fundamental cycle of a *reduced* proper CI of degrees (4,b) consist of translated quartics. Its ideal is invariant under the intrinsic torus with weights (0,1,3,4). A homogeneous minimal generator basis can be taken semi-invariant by reductivity and graded Nakayama; on the disjoint line V(x0,x3), the two restrictions must be pure powers of opposite variables. After reversing coordinates if necessary (which preserves the spectral parameter q), the degree-four generator is weight 4 and the degree-b generator is weight 3b. Normalize both leading coefficients to 1. The two generators are
\[
 F=x_1^4+A x_0^2x_1x_2+B x_0^3x_3,\quad
 G=\sum_{3i+4j\le b} B_{ij} x_2^{b-3i-4j}x_3^{2i+3j}x_1^ix_0^j,\quad B_{00}=1.
\]
On the slice x0=x3=1, use x=x1,y=x2, q=xy, r=x^4. Then r=L(q)=-Aq-B. Multiplication of the second equation by x^b gives the monic spectral eliminant
\[
 P(T)=T^b+\sum_{i+j>0,\;3i+4j\le b} B_{ij} T^{b-3i-4j} L(T)^{i+j}.
\]
For genuine translates q is nonzero, and at any nonzero root of P, L is nonzero (otherwise P(T)=T^b). On the slice each nonzero q determines r and gives exactly four points counted with multiplicity, by the étale degree-four cover x^4=r. Hence the eliminant is precisely the spectral polynomial, including multiplicities in invariant CI realizations. It has no degree-(b-1) term.

Write R=P-T^b and c_j for the coefficient of T^{b-j}. If L has nonzero slope, let alpha be its root. Then R(alpha)=0. Writing L=lambda(T-alpha), all terms of total index i+j>=2 are divisible by (T-alpha)^2 and have degree at most b-4. The two terms with i+j=1 give
\[
 R\equiv (T-\alpha)(c_2 T^{b-3}+(c_3+\alpha c_2)T^{b-4})
 \pmod{(T-\alpha)^2}.
\]
Consequently
\[
 R'(\alpha)=2c_2\alpha^{b-3}+c_3\alpha^{b-4}.
\]
For b>4, let R_h be the homogenization to degree b-2, and S_h the homogenization to degree b-3 of
\[
 S=R'-2c_2T^{b-3}-c_3T^{b-4}.
\]
The closed equation Res(R_h,S_h)=0 is necessary for every invariant spectral realization. If L is constant, c2=0 and both homogenizations vanish at infinity, so the statement also covers that chart. The resultant is weighted-homogeneous as a vanishing condition under scaling all spectral parameters. It therefore descends to the projective spectral torus and persists on its closure (and after closure in Losev–Manin by taking the strict closure from the torus).

Strictness: choose P=T^b+c2 T^{b-2}+cb with c2 cb nonzero, so S=(b-4)c2 T^{b-3}. The only possible finite common root is zero, where R=cb is nonzero, and infinity is not a root of R_h. This is a balanced spectrum with nonzero constant term excluded by the resultant. Generic such P is squarefree as well. Thus the reduced spectral realization closure of (4,b) is a proper subset of the balanced locus for every b>4, including the empty degree-five type. This also applies to every invariant CI of these degrees, including repeated cycles. For \(b\ge6\) the [opposite-endpoint plane model](invariant_quartic_spectral_image.md#the-conductor-equations-in-spectral-coefficients) determines the exact image and removes the extraneous part of this resultant at infinity. The constant-carrier chart requires both \(c_2=0\) and \(c_5=0\).

## Low-degree checks and extensions of the earlier conversation

(4,6): write L=AT+B (renaming signs). The formula becomes P=T^6-(CT^3+DT^2)L+EL^2. For c6 nonzero the relation
\[
 c_5^4-4c_6c_5^2c_4+8c_6^2c_5c_3-16c_2c_6^3=0
\]
is necessary and sufficient for this invariant spectral realization: normalize B=1, E=c6, A=c5/(2c6), D=EA^2-c4, C=-c3-DA. The relation forces the remaining coefficient c2=-CA. The nonzero constant term ensures the coordinate boundary contains only the two endpoints: F at x1=0 forces x0 x3=0; G at x2=0 is E x1^2 x3^4; on x0=0 or x3=0 the pure leading powers force the remaining interior coordinates to vanish. The common torus roots determine the cycle. The parameter space is irreducible and its squarefree nonempty open is dense (e.g. P=T^6+c6 with c6 nonzero). Thus this is also the exact spectral closure inside the torus.

(3,4k): with the weight-three carrier, r=kappa q for kappa nonzero. Multiply the mate equation by x^{4k}, substitute, and divide q^k. Then
\[
 P(T)=T^{3k}+\sum_{3i+4j\le4k,\;i+j>0}
 B_{ij}\kappa^{i+j}T^{3k-2i-3j}.
\]
Every decrement d=2,...,3k is realizable: choose i=0,1,2 for d congruent to 0,2,1 modulo 3 respectively, and j=(d-2i)/3. The degree constraint follows by checking the largest d in each residue class. In particular the constant term arises at (i,j)=(0,k); nonzero constant ensures the coordinate boundary has no curve (on x0=0 or x3=0 the two equations force the endpoint; on x1=0 or x2=0 the carrier and constant mate term do the same). Each spectrum with c1=0 and cm nonzero is realized, and simple roots are dense. Thus the invariant reduced spectral closure is the entire balanced locus, for m=3k. This extends the known depressed cubic case. No statement about all arbitrary cubic mates follows just from this construction.

## Powered exceptional cycles: full nonclosure and spectral closure

For every \(n\ge1\), the actual type-\((4,4n)\) pair
\((F_\lambda,G_\lambda^n)\) from the
[exceptional quartic pencil](quartic_chow_pencils.md#classification)
has entire cycle
\[
 2n[C_{1,1}]+2n[C_{1,-1}].
\]
This full cycle is outside the Chow closure of reduced translated CIs
of the same type, although its spectral polynomial
\((T^2-1)^{2n}\) belongs to their spectral closure.

**Full Chow nonclosure.** Suppose a trait of such reduced CIs has
this limiting full cycle. After finite base change, label its
\(4n\) generic translated components using the proper product of
degree-four Chow spaces, as in the
[quartic nonclosure proof](quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits).
Positivity and degree force every special label to be exactly one
of the two target quartics: a degree-four effective cycle supported
on their union can only be one of them. Both labels occur. In
particular all labels specialize within the translated interior,
so their full marks \([1:u_i:v_i]\) and spectral values specialize
to \([1:1:\pm1]\) and \(\pm1\), respectively.

Use the invariant-generator reduction above, reversing coordinates
if necessary. Reversal sends \((u,v)\) to
\((v^2/u^3,v^3/u^4)\) and permutes this target pair. Extend the
generic weight-four carrier as a projective coefficient line
\([c:a:b]\) for \(cx^4+az^2xy+bz^3w\). Containment of the two
limiting quartics gives \(c+a+b=c+a-b=0\), hence \(b=0\),
\(a=-c\), and \(c\ne0\). Therefore the normalized coefficients
\(A,B\) are regular on the trait, with \(A\to-1\), \(B\to0\).
The monic generic spectral eliminant \(P\) specializes to
\((T^2-1)^{2n}\). Since every term of \(P-T^{4n}\) is divisible
by \(L(T)=-AT-B\), it satisfies
\[
 P(-B/A)=(-B/A)^{4n}.
\]
The argument \(-B/A\) specializes to zero, giving the contradiction
\(1=0\). This rules out the proposed full Chow approach.

**A same-degree reduced spectral approach.** Choose
\(\alpha\in k\) with \(\alpha^2=1/2\), and distinct nonzero
constants \(c_1,\ldots,c_n\). Keep the carrier
\[
 F=x^4-z^2xy+\alpha z^3w
\]
fixed, and set
\[
 G_j(s)=y^4-2xyw^2+(-2\alpha+c_js)zw^3.
\]
Here \(L(T)=T-\alpha\), and the quartic eliminant is
\[
 P_j(T,s)=T^4+(T-\alpha)(-2T-2\alpha+c_js)
          =(T^2-1)^2+c_js(T-\alpha).
\]
Over \(k((s))\) each \(P_j\) is squarefree: in the pencil
\((T^2-1)^2+v(T-\alpha)\), a repeated root away from \(\alpha\)
must be a critical point of the nonconstant rational function
\((T^2-1)^2/(T-\alpha)\), so only finitely many values of \(v\)
are exceptional in characteristic zero. Two different \(P_j\)
have no common root, since their difference is a nonzero multiple
of \(s(T-\alpha)\), and \(P_j(\alpha,s)=\alpha^4\ne0\).
Their constant coefficients \(1-\alpha c_js\) are units.
Consequently each proper pair \((F,G_j(s))\) has four distinct
interior translated components whose degrees exhaust its degree
sixteen, and the components from different factors are distinct.
The pair \((F,\prod_jG_j(s))\) is thus a reduced translated CI
of type \((4,4n)\) generically. It stays proper at \(s=0\):
the same torus elimination gives the degree-sixteen translated
cycle for \((F,G_j(0))\). Equivalently \(F\) is irreducible
and divides none of these mates. The relative regular sequence
therefore gives a flat family. Its spectral polynomial
\(\prod_jP_j\) specializes to \((T^2-1)^{2n}\), as required.
Its full special cycle is an invariant realization, rather than
the exceptional cycle excluded above.

## The quartic–quintic counterexample also defeats spectral inclusion

The actual [quartic–quintic pair R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
has entire cycle \(3[C_{1,1}]+2[C_{1,-1}]\), with spectral
polynomial \((T-1)^3(T+1)^2\) and \(M_1=1\) in characteristic
zero. It refutes UM1 and universal inclusion of actual spectra in
the same-degree reduced-CI spectral closure. Indeed there is no
invariant entire-translated-cycle CI of type \((4,5)\), and hence
no reduced one: the eliminant above for \(b=5\) is
\[
 P(T)=T^5+B_{10}T^2L(T)+B_{01}TL(T),
\]
which has zero constant coefficient, incompatible with interior
translated support. Equivalently the invariant quintic mate has a
plane factor, as proved in the [partition account](chow_quintic_mate_partitions.md#1-there-is-no-invariant-pair-in-any-characteristic).
Its reduced spectral image and closure are empty. More generally,
every reduced translated CI has \(h_1=0\), a closed condition in
homogeneous spectral coordinates, so any actual nonzero-moment
spectrum lies outside its same-degree reduced spectral closure.
R-0089 has two supports and establishes no sole-supported CI.

## Consequences and next test

The powered exceptional (4,4n) pairs remain outside the full fixed-degree distinct-component Chow closure, while their spectral polynomials \((T^2-1)^{2n}\) belong to the same-degree reduced spectral closure. In type (4,5), R-0089 refutes both spectral inclusion and UM1. For \((4,b)\) with \(b\ge6\), the [exact invariant image and its normalization](invariant_quartic_spectral_image.md#image-normalization-and-comparisons) describe the same-degree reduced spectral closure on the nonzero-root open. By the proper invariant limits of R-0087, this image also determines the [actual spectral and paired Chow images with at least three distinct marks](invariant_quartic_spectral_image.md#scope-and-exact-inverse). The remaining balanced cases that could lie outside the spectral closure have two supports. The [equal opposite-weight test](invariant_quartic_spectral_image.md#equal-weights-at-opposite-spectral-marks) determines when that particular class of two-support spectra lies in the invariant image. The original characteristic-zero sole-support question remains open in unrestricted degrees. The established sign-invariant ACM theorem and its section-defect refinement retain their stated hypotheses.

The endpoint-special Losev–Manin compactification, the uniform matroid tropical hyperplane and the weighted residue condition are intrinsic geometry of the *candidate* balanced locus, not proofs of actual-CI containment. The review of the degree tests does not validate every historical assertion in the conversation record or prove that arbitrary actual-CI spectra lie in an invariant realization closure. Repository checks and cross-framework integration belong to the surrounding integration.
