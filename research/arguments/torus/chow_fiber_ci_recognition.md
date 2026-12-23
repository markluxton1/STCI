# Recognizing homogeneous complete intersections inside Chow fibers

This note gives constructive necessary and sufficient tests for a **specified
embedded scheme** in the [full-Chow](full_chow_scheme_fibers.md) or
[spectral](spectral_chow_fibers.md) fiber. In characteristic zero the
successful lifts are classified through total translated multiplicity five.
At multiplicity five the only generator degrees are \((4,5)\), and each
realized full cycle has a smooth one-parameter torus of proper CI ideals.
[Low-degree families](low_degree_ci_chow_fibers.md) · [Multiplicity-five fiber](../../results/quartic_quintic_ideal_fiber.md)

Work over an algebraically closed field. The recognition arguments are
characteristic-independent. The translated quartics are
\(C_{[w:u:v]}=[ws^4:ws^3t:ust^3:vt^4]\), with \(wuv\ne0\).
Write \(D=4m\) for the degree of their entire cycle of total multiplicity
\(m\). Embedded schemes and all equations refer to the fixed ambient
\(\mathbf P^3\); no ambient-symmetry quotient is taken.

## The central length and socle criterion

In the full-Chow classification, first discard every nonzero point-defect
quotient \(\mathcal I_Y\twoheadrightarrow Q\): a proper homogeneous CI
is pure. Let \(Y\) be the pure curve obtained by contracting the chosen
embedded generic primary ideals, and let \(I=I_Y\) be its saturated
homogeneous ideal.

Put \(z=x_0,w=x_3,x=x_1,y=x_2\), and
\[
 S=k[z,w,x,y],\quad B=k[z,w],\quad R=S/I,\quad
 A=R/(z,w)R=k[x,y]/J.
\]
The line \(V(z,w)\) misses every translated support curve, so \(R\)
is finite over \(B\) and \(A\) is a finite-dimensional graded algebra.
Define
\[
 \delta=\dim_k A,\qquad
 \sigma=\dim_k\operatorname{Soc}(A),\qquad
 \operatorname{Soc}(A)=\{a\in A:xa=ya=0\}.
\]
Then
\[
 \boxed{Y\text{ is a homogeneous CI}\quad\Longleftrightarrow\quad
                  \delta=D\ \text{ and }\ \sigma=1.} \tag{CI1}
\]
The length equality tests arithmetic Cohen--Macaulayness; once it holds,
the socle tests whether the global ideal has exactly two generators.
The algebra \(A\) is the graded Artin reduction of the saturated homogeneous
coordinate ring. Do **not** saturate \(J\) after reduction: the projective
intersection with the line is empty, and saturation would erase this
finite algebra. It is not reconstructed from the Chow coefficients alone.

### Proof of the length equality

The empty projective intersection with \(V(z,w)\) means that
\(S/(I,z,w)\) has finite length. Lift a homogeneous basis of this quotient;
induction on degree shows that these lifts generate \(R\) over \(B\).
The \(B\)-rank of \(R\) is \(D\): by Hilbert growth a shifted free
rank-one \(B\)-module contributes leading coefficient one, and
\(B\)-torsion has smaller-dimensional growth.

A homogeneous basis of \(A\), of degrees \(d_1,\ldots,d_\delta\),
therefore gives a surjection
\[
 \bigoplus_{j=1}^\delta B(-d_j)\twoheadrightarrow R,
 \qquad \delta\ge D.
\]
If \(\delta=D\), its kernel is a rank-zero submodule of a free module
over the domain \(B\), hence zero. Conversely graded freeness gives
\(\delta=D\). Thus the equality is equivalent to graded \(B\)-freeness,
and to \(R\) being Cohen--Macaulay: in the reverse direction the
homogeneous system of parameters \(z,w\) of a CM ring is regular,
and its graded Artin reduction has length \(D\).
This sharpens the [existing finite-projection mechanism](chow_acm_parity_vanishing.md)
to an equality test, without assuming freeness beforehand.

### Proof of the socle criterion and recovery of equations

Under \(\delta=D\), tensoring \(0\to I\to S\to R\to0\) over \(B\)
with \(B/(z,w)\) is exact, since \(R\) is \(B\)-free. Hence
\[
                  J\simeq I/(z,w)I. \tag{CI2}
\]
For the Artin quotient \(A=k[x,y]/J\), write \(\beta_1,\beta_2\)
for the ranks in its minimal free resolution over \(k[x,y]\).
Hilbert syzygy and rank Euler characteristic give
\(\beta_1=\beta_2+1\). The two-variable Koszul resolution identifies
\(\operatorname{Tor}_2^{k[x,y]}(A,k)\) with
\(\operatorname{Soc}(A)(-2)\), so
\[
                         \mu(J)=1+\sigma. \tag{CI3}
\]
If \(\sigma=1\), take the two homogeneous generators \(f_0,g_0\)
of \(J\), and lift them by (CI2) to \(F,G\in I\). Graded Nakayama,
or induction on degree in \(I/(F,G)=(z,w)(I/(F,G))\), gives
\(I=(F,G)\). Its height is two, so this is a regular sequence.

Conversely, a homogeneous CI has CM coordinate ring. Reducing its regular
sequence along the regular parameters \(z,w\) gives an Artin binary CI,
of length \(D\) and with one-dimensional socle. This proves (CI1).

The proof works for any projective curve with a disjoint line center,
not just this translated family. The fixed center supplies a common test
throughout our fibers. It also explains the classical equivalence between
codimension-two arithmetic Gorensteinness and a homogeneous CI, already
recorded in [P-035](../equations/global_equations_and_constructions.md#p-035-arithmetically-gorenstein-thickening-criterion).
The [Stacks Project Gorenstein results](https://stacks.math.columbia.edu/tag/0DW6)
give the corresponding CM and regular-sequence implications. The binary
argument above proves the particular generator statement directly.

## Reading the test and the CI locus

For a finite basis of \(A\), multiplication gives two matrices \(M_x,M_y\).
The second test is
\[
          \dim\ker\begin{pmatrix}M_x\\M_y\end{pmatrix}=1.
\]
On a parameter chart where the actual central algebras form a vector
bundle of rank \(D\), the CI condition is the rank-\((D-1)\) condition
on this stacked multiplication map. It is the open condition that some
\((D-1)\)-minor be nonzero. Its rank cannot be \(D\), since every
nonzero graded Artin algebra has a nonzero socle. This is a description
on such a chart, not an assertion that arbitrary generic-ideal parameters
already form a flat family or that their central algebras have rank \(D\).

The complete decision for a scheme in either fiber is therefore:

1. Its point-defect quotient must vanish.
2. Contract its embedded generic ideals and form the actual central algebra.
3. Require \(\delta=4m\) and \(\sigma=1\); then lift the two binary
   generators to recover its defining homogeneous forms.

Generic local Gorensteinness is a preliminary necessary condition: each
\(\mathcal O_{Y,\eta_i}\) must be an Artin complete intersection in a
regular local ring of dimension two. It does not replace either global
test. Nor does symmetry of the Hilbert function or a numerical genus
match replace the socle calculation; the latter uses multiplication.

If the test passes and the binary generators have degrees \(a\le b\),
then their lifts have the same degrees and
\[
 ab=D,\qquad H_A(t)=\frac{(1-t^a)(1-t^b)}{(1-t)^2},\qquad
 \operatorname{socdeg} A=a+b-2.
\]
In particular a fixed full Chow or spectral fiber allows only finitely
many CI degree pairs, despite admitting pure curves with unbounded
Hilbert polynomials. The actual scheme still has to pass (CI1).

The [fixed-mark dualizing-section criterion](marked_apolar_realization.md)
starts instead from the union of bounded thickenings at the marks, without
a chosen embedded ideal. Full central binary rank and upper bounds on the
generic cyclic pairing rank force equality of lengths, graded freeness
and the two homogeneous generators simultaneously. This describes a
finite rank locus on geometric points for each prescribed bidegree.

## Arbitrary multiplicity and the first-moment question

Now assume characteristic zero and retain the **entire** translated-cycle
hypothesis. Write its homogeneous spectral polynomial as
\[
 H(A,B)=\prod_i(v_iA-u_iB)^{n_i}
       =h_0A^m+h_1A^{m-1}B+\cdots,
 \qquad h_0=\prod_i v_i^{n_i}\ne0.
\]
Then \(h_1=-h_0M_1\), where \(M_1=\sum_i n_i u_i/v_i\).
By (CI1), the proposed implication
\[
       \delta=4m,\quad\sigma=1\quad\Longrightarrow\quad M_1=0
                                                               \tag{CI5}
\]
is **exactly UM1**, for arbitrary total multiplicity. The central tests
do not impose an additional hypothesis beyond being an actual homogeneous
CI in this fiber. Since \(\delta\ge4m\) and \(\sigma\ge1\), its
equivalent contrapositive is
\[
       M_1\ne0\quad\Longrightarrow\quad
       \delta>4m\ \text{ or }\ \sigma>1.                       \tag{CI6}
\]
The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) refutes both assertions with
\(m=5,\delta=20,\sigma=1,M_1=1\).

The [first-jet residue bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
identifies the exact missing class. If the central tests pass, take the
lifted ordered equations and expand locally at the disjoint center:
\[
 F=f+zp+wq+O((z,w)^2),\qquad
 G=g+zr+ws+O((z,w)^2).
\]
Here \(\deg f=a,\deg g=b\), \(ab=4m\), and
\(A=k[x,y]/(f,g)\) has top degree \(a+b-2\). Put
\(J_{f,g}=f_xg_y-f_yg_x\), using residue orientation
\(dx\wedge dy\). Its class generates the socle, and
\(\operatorname{Res}_{f,g}(J_{f,g})=ab\). Consequently
\[
 [ps-qr]=c[J_{f,g}],\qquad
 2M_1=\operatorname{Res}_{f,g}(ps-qr)=4mc,
 \qquad h_1=-2mc\,h_0.                                      \tag{CI7}
\]
Thus the vanishing condition is precisely
\(ps-qr\in(f,g)\). One-dimensionality of the socle supplies the
scalar \(c\); it does not make that scalar zero. The class uses the
actual first normal variations, which the central algebra alone does
not specify.

The existing [uniform second-layer compatibility theorem](second_layer_source_compatibility.md#5-uniform-compatibility-on-every-binary-ci-center)
makes this limitation concrete. On every fixed ordered binary CI center
with \(a,b\ge5\), every scalar \(c\) occurs in actual homogeneous
pairs containing the marked quartic, even with the stated linear and
quadratic trace conditions and the leading spectral--Jacobian condition.
That theorem leaves the residual support uncontrolled. Its separate
[explicit sextic control](second_layer_source_compatibility.md#6-full-support-benchmark-an-explicit-residual-control-and-scope)
certifies a residual outside the translated family. These are controls on
weaker hypotheses, not counterexamples to (CI5). The full
[spectral and Jacobian memberships](spectral_jacobian_first_jet_bridge.md#3-a-direct-algebraic-recognition-criterion-for-translated-support)
remain essential; their compatibility with the actual equations is not
replaced by a central or truncated test.

The [full-support compatibility account](full_translated_support_compatibility.md)
replaces spectral multiplicity powers by an exact Jacobian-weighted
squarefree test, gives a finite coefficient cutoff in each bidegree, and
shows why reduced-support Tor classes lose the marked determinant at
higher multiplicity. The counterexample belongs to the actual-source
incidence with these equations and has a nonzero pairing.

For the normalized quartic–quintic pair, the associated finite-flat
Hilbert family has the same nonzero pairing. The Hilbert-image cover
over a sole-support cycle is known conditionally on existence of such
a lift. [The realized two-support family](chow_hilbert_symplectic_form.md#3-the-additional-full-support-condition)
· [Sole-support cycle cover](chow_hilbert_source_geometry.md#4-why-a-hypothetical-lift-need-not-be-a-symplectic-resolution)

## A finite equation-space alternative

For the same pure curve let
\[
 V_d=\{F\in S_d:F_{\eta_i}\in J_i\text{ for all }i\}=I_d,
 \qquad a=\min\{d:V_d\ne0\}.
\]
These are linear spaces obtained directly from the embedded generic ideals.
The greatest common divisor of a vector space means the gcd of any of
its bases, up to scalar. There is a second exact recognition criterion:
\[
 \boxed{Y\text{ is a homogeneous CI}\quad\Longleftrightarrow\quad
   a^2\le D,\quad a\mid D,\quad
   \gcd V_{D/a}=1.} \tag{CI4}
\]
It requires searching for \(a\) only through \(\lfloor\sqrt D\rfloor\);
if none is found, the test has already failed. All degrees inspected are
at most \(D\). This is a finite recognition statement for given ideals,
not a bound on the complexity of representing arbitrary rational generic
coefficients.

**Proof.** For a CI of type \((a,b)\), \(a\) is its least equation
degree, \(ab=D\), and \(I_b\) contains \(G\) and all multiples
\(F S_{b-a}\). Their common gcd is one, including when \(a=b\).
Conversely put \(b=D/a\). Choose any nonzero \(F\in V_a\).
None of its finitely many irreducible factors divides every member of
\(V_b\), because the latter's gcd is one. Over the infinite field \(k\),
choose \(G\in V_b\) outside the corresponding finite union of proper
linear subspaces. Then \(F,G\) are coprime. Their CI contains \(Y\)
and has the same degree \(ab=D\); the accepted
[pure-curve degree-exhaustion lemma](../../results/pure_curve_degree_exhaustion.md)
gives equality as schemes. This is the same coprime-selection mechanism
as the [reduced-cycle evaluation criterion](../equations/chow_polytope_rigidity.md#realization-of-a-reduced-chow-matched-cycle),
now using actual generic ideals rather than only reduced support.

Both tests construct equations. In the translated family the support is
nonplanar, so \(a\ge2\) and the degrees needed are at most \(D/2=2m\).
The stronger [quadric-generator exclusion](low_degree_ci_chow_fibers.md#why-these-are-complete-low-degree-classifications)
allows immediate rejection when \(a=2\) and bounds \(b\le\lfloor D/3\rfloor\)
for successful candidates.

## What is now decided and what remains geometric

(CI1) and (CI4) are exact tests for every specified embedded lift, and
(CI1) constructs the defining equations when successful. A full Chow
polynomial supplies the support and generic lengths, but not the
contracted ideal or its central multiplication algebra. A spectrum also
leaves the full factors free. Applying the tests universally to those
parameters remains different from having explicit formulas for all
successful points; the low-degree companion performs that elimination
where the existing classifications make it possible.

The central-length test isolates global section failure; the socle test
isolates the remaining global generator failure. This connects the fiber
description to the established ACM, embedded-quotient and homogeneous-source
frameworks. Understanding how these two tests vary over actual lift
families is a concrete alternative to classifying abstract generic Artin
algebras, which alone cannot decide either test. The existing full Chow
cofactor/norm incidence remains an exact complementary formulation when
the equations, rather than the generic ideals, are the starting data.
Both formulations accept the quartic–quintic pair with \(h_1/h_0=-1\).

## Review scope

Independent correctness review on November 30, 2026 reconstructed the
finite-projection rank and length argument, the equivalence with graded
freeness/ACMness, Tor exactness in (CI2), the binary socle calculation,
equation lifting and the gcd/degree-exhaustion criterion. It checked the
rank-minor interpretation on its stated actual-algebra charts and identified
the distinction between the graded Artin reduction and its empty projective
sheaf restriction. The proof of (CI1) works over any field with the disjoint
center; (CI4)'s selection proof needs an infinite field. Purity is needed
for recovery from generic ideals, while the algebraic (CI1) argument itself
also covers a one-dimensional scheme with its entire support disjoint from
the center. The low-degree and quadric assertions have their separate
review in the companion. No complete all-degree parametrization is asserted.
The arbitrary-multiplicity extension was separately checked against the
first-jet bridge, including the factor \(M_1=2mc\), the exact UM1
equivalence, and the distinction between the uniform uncontrolled residual
and the explicit certified residual outside the translated family.
