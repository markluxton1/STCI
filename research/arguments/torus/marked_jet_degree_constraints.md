# Nilpotent degree constraints on the marked first jets

**Scoped independent reconstruction (November 30, 2026).** Proof review checked
the actual nilpotence input, associated-graded passage, binary divisibility,
least-base-order argument, critical-degree case and square-zero deduction.
The first-jet residue identity retains its linked independent review.

The [sign-linkage theorem](marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
now gives vanishing on the whole \(b\ge2a-2\) simple/double locus.
The degree argument here still describes the individual first jets,
works with the stated nilpotence exponents, and explains which
central root conditions force a sign eigen-generator.

## Actual source and central roots

Work over an algebraically closed field of characteristic zero. Let
\(S=k[z,w,x,y]\), \(B=k[z,w]\), and \(\mathfrak m=(z,w)\), with all
variables of degree one. Fix a proper homogeneous CI \(J=(F_a,G_b)\),
\(a\le b\), whose entire cycle is a sum of translated quartics. Its
projection center \(V(z,w)\) is disjoint from the support, so
\(A=S/J\) is finite graded free over \(B\). Write
\[
 F=f+zp+wq+O(\mathfrak m^2),\qquad
 G=g+zr+ws+O(\mathfrak m^2).
\]
Here \(f,g\in k[x,y]\) are a regular sequence of degrees \(a,b\),
and \(p,q\) have degree \(a-1\), while \(r,s\) have degree \(b-1\).
Put \(D=\operatorname{Nil}(A)\) and
\(\bar A=k[x,y]/(f,g)\). Let \(\tau\) fix \(z,w\) and negate \(x,y\).
The marked classes
\[
 F_{\rm op}=\tfrac12(F-(-1)^a\tau F),\qquad
 G_{\rm op}=\tfrac12(G-(-1)^b\tau G)
\]
lie in \(D\cap\mathfrak mA\): the reduced translated support is
\(\tau\)-invariant. Their effective first jets are \(zp+wq\) and
\(zr+ws\), with coefficients in \(\bar A\). The
[marked Serre pairing](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
is
\[
                 2M_1=\operatorname{Res}_{f,g}(ps-qr).       \tag{ND1}
\]
Factor the **actual smaller central form** as
\(f=\prod_L L^{e_L}\), up to a nonzero scalar. These are binary roots
on the disjoint projection line, not the spectral marks of the Chow cycle.
No squarefreeness or generic position of this central form is assumed.

## A nilpotence exponent gives a root-degree filter

Assume the actual ideal satisfies \(D^\nu=0\), with \(\nu\ge1\), and
\[
                         \nu(a-1)<b.                        \tag{ND2}
\]
Then, as ordinary binary polynomials,
\[
 h_\nu:=\prod_L L^{\lceil e_L/\nu\rceil}\ \mid\ p,q.
                                                               \tag{ND3}
\]
Indeed \(F_{\rm op}^\nu=0\) in \(A\). Freeness over \(B\) gives
\(\operatorname{gr}_{\mathfrak m}A\simeq\bar A[z,w]\), so
\((zp+wq)^\nu=0\) there. Its extreme coefficients say
\(p^\nu,q^\nu\in(f,g)\). They have degree \(\nu(a-1)<b\),
so their homogeneous membership involves only \(f\). Thus
\(f\mid p^\nu,q^\nu\), and unique factorization proves (ND3).

Set \(\sigma_\nu=a-\deg h_\nu\). The degree-\((a-1)\) space allowed
by (ND3) has dimension \(\sigma_\nu\) when \(\sigma_\nu\ge1\), and
is zero when \(\sigma_\nu=0\). This filter restricts the two marked
first coefficients using actual nilpotence. It does not identify the
binary root multiplicities with component multiplicities. At equality
in (ND2), the larger central equation can contribute and this proof does
not give (ND3).

An actual generic Loewy bound supplies the global nilpotence hypothesis.
At each minimal prime of \(A\), localize to its Artinian local algebra.
If its maximal ideal has \(\nu\)-th power zero at every such prime,
then \(D^\nu=0\): a CI has no embedded associated primes and injects
into its minimal-prime localizations. In particular one may take
\(\nu=\max_i n_i\), where \(n_i\) are the component multiplicities.
An Artinian local algebra of length \(n_i\) has maximal ideal power
\(n_i\) zero. A smaller verified Loewy exponent can be used instead.

## Squarefree center forces an actual sign-eigen generator

Under (ND2), if \(f\) is squarefree then
\[
                   F_{\rm op}=0,\qquad \tau F=(-1)^aF.       \tag{ND4}
\]
The first-jet assertion follows already from (ND3), since \(\deg f=a\).
For the full assertion, suppose the polynomial \(F_{\rm op}\) is nonzero
and take its least positive base order \(j\). Its initial polynomial
\(U\) has fiber degree \(a-j<a\). No coefficient can belong nontrivially
to \((f,g)\) in that degree, so this is also its nonzero initial class
in \(\operatorname{gr}_{\mathfrak m}A\). Nilpotence gives
\(U^\nu\in(f,g)k[x,y,z,w]\). Its fiber degree is
\(\nu(a-j)\le\nu(a-1)<b\), hence \(f\mid U^\nu\).
Squarefreeness forces \(f\mid U\), impossible at fiber degree below
\(a\). This proves (ND4). The
[one-sign-eigen-equation theorem](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient)
therefore gives \(M_1=0\).

## Square-zero sources with at most one central root defect

Suppose every actual component multiplicity is at most two and
\[
 b\ge2a-2,\qquad \sigma_2=\sum_L\lfloor e_L/2\rfloor\le1.
                                                               \tag{ND5}
\]
Then \(M_1=0\). The generic-length argument above gives \(D^2=0\).
For \(b>2a-2\), (ND3) makes \(p,q\) linearly dependent over \(k\).
At the critical degree \(b=2a-2\), work in \(C=k[x,y]/(f)\).
The relations from \(F_{\rm op}^2=0\) have the form
\[
 p^2=\alpha g,\qquad pq=\beta g,\qquad q^2=\gamma g,
 \qquad \alpha,\beta,\gamma\in k.
\]
The regular sequence makes \(g\) a nonzerodivisor in \(C\), so
\(p^2q^2=(pq)^2\) implies \(\alpha\gamma=\beta^2\).
If \(\alpha\ne0\), then \(p\) is a nonzerodivisor and
\(p(q-(\beta/\alpha)p)=0\), hence \(q=(\beta/\alpha)p\) in
\(C\). Degree \(a-1<a\) makes this an equality of polynomials.
The case \(\gamma\ne0\) is symmetric. Otherwise \(\beta=0\),
so \(f\mid p^2,q^2\) and the same \(h_2\)-divisibility argument
gives dependence because \(\sigma_2\le1\).

Now \(F_{\rm op}G_{\rm op}=0\); its second associated-graded layer gives
\[
                 pr=0,\qquad ps+qr=0,\qquad qs=0
                 \quad\text{in }\bar A.                     \tag{ND6}
\]
If \(p\ne0\), write \(q=\lambda p\). Then \(pr=0\) implies
\(qr=0\), and the middle relation implies \(ps=0\). If \(p=0\),
the middle relation directly gives \(qr=0\). Thus \(ps-qr=0\) in
either case, and (ND1) proves the claim. The mixed product is essential:
the symmetric coefficient \(ps+qr\) alone does not kill the alternating
determinant without the dependence and other relations in (ND6).

Consequently, under the multiplicity and degree hypotheses of (ND5),
nonzero moment requires \(\sum_L\lfloor e_L/2\rfloor\ge2\).
This can mean one root of multiplicity at least four, or two distinct
repeated roots; it need not mean two distinct repeated spectral marks.
For type \((4,6)\), nonzero moment with multiplicities at most two
therefore requires the actual central quartic \(f\) to be a perfect
square up to scalar. At the critical degree, even squarefree \(f\)
gives only the stated moment conclusion here; (ND4) retains its strict bound.

## Relation to the source pairing and remaining scope

The [Rao-socle formulation](marked_pairing_rao_socle.md) retains the same
marked determinant through the actual parity-generated inclusion. Here
central degree and nilpotence force that scalar to vanish. Neither proof
requires the whole Rao module to vanish or every available jet image to
be isotropic. The squarefree branch reaches the existing eigen-generator
mechanism; (ND5) only needs vanishing of the marked alternating pairing.

Existing [residual-speciality criteria](chow_moment_residual_speciality.md)
cover one doubled component in every degree and several-double classes
with the stated conductor bounds. Their support conditions differ from
the present central-root filter. The new criterion asserts no existence
of an otherwise uncovered source satisfying it. It does not cover general
central forms, the complementary degree range, or arbitrary higher
nilpotence. The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) has nonzero moment on a repeated translated cycle.

## Square-zero movement versus square-zero nilradical (source comparison)

**December 23 chat fragments, recovered in the December 24 follow-up
review.** A separate argument about a movement ideal \(J_1\) reports
\(J_1^2=0\) iff \(I_Y^2\subseteq I_Z\), with \(Y\) described as the
intersection of the family. This formulation requires identifying the
two schemes and the actual ideal \(J_1=I_Y/I_Z\) in their common
ambient algebra. It must not be read as the whole-nilradical
hypothesis \(D^2=0\) in ND2–ND6. For the generic transverse slice the
[accepted positive-coefficient-ideal identification](orbit_positive_summand_bound.md)
is \(L=JA=(B_{\ge1})_\eta\); the fixed quotient has length \(d=m-P\),
where \(P\) is the positive-summand count, not a signed polynomial.
The existing [Gorenstein rank bound](orbit_positive_summand_bound.md#rank-and-multiplicity-bounds)
contains the square-zero length comparison \(L\subseteq\operatorname{Ann}(L)\),
hence \(m\le2d\) when \(L^2=0\). The fixed quotient need not be reduced.
In particular that comparison alone neither implies \(D^2=0\) nor
supplies a strict half-turn bound on the actual common quotient.
The separate [provisional overlap argument](orbit_positive_summand_bound.md#the-provisional-sign-comparison)
compares two actual conjugate algebras by a global pairing.

The recovered chat also reports a first-jet determinant
\(ps-qr=2M_1\) and products of the opposite-parity/half-turn
rows. In the actual graded algebra the scalar equality is ND1,
**after** applying the central residue; the mixed row products in
ND6 follow from square-zero of the relevant marked classes. To
transfer this argument to movement square-zero one must first
place the actual marked classes in that square-zero ideal, with a
proof identifying their first jets. See the
[higher-nilpotent pairing criterion](higher_nilpotent_marked_pairing.md#4-marked-criteria-and-the-square-zero-strengthening)
for the established hypotheses, which are not supplied by the
length comparison.

Another reported route is \(P_{\rm op}^2=UF+VG\) for a degree-\(a\)
opposite-parity polynomial, with \(\deg V=2a-b\). At \(b=2a-3\)
this degree is three, and at \(b=2a-4\) it is four; it is not
automatically excluded by degree. Even when the degree is zero or
one, a vanishing assertion needs additional information. The
recovered fragment does not supply the parity and actual-source
constraints on \(V\), nor the claimed rank-one boundary argument.
The established result is the
[simple/double vanishing range \(b\ge2a-2\)](marked_pairing_rao_socle.md#the-square-zero-range-bge2a-2)
for the whole translated cycle. The proposed extension to
square-zero motion at \(b\ge2a-3\), and the rank-one boundary
at \(b=2a-4\), remain unverified. No result for larger normal layers
is inferred here.
