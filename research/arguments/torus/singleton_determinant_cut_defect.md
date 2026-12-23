# A singleton determinant triple and the exact common-cut discrepancy

**Scope.** Let \(k\) be algebraically closed of characteristic zero and suppose
\(Z=V(F_a,G_b)\subset\mathbf P^3_{[z:x:y:w]}\) is an actual proper homogeneous
CI with sole reduced support \(C=[s^4:s^3t:st^3:t^4]\).
Set \(S=k[z,x,y,w]\), \(A=S/(F,G)\), \(B=k[z,w]\),
\(e=a+b-2\), \(d=e-2\), \(T=S/I_C\), and \(D=\operatorname{Ann}_A(I_C A)\).
No assumption is made about generic curvilinearity or the weights of the
equations. This calculation is conditional on an actual source, or on
a successful instance of the marked apolar rank criterion.

**Prior theory.** The nested-regular-sequence determinant lemma
([Kuhn–Mallory–Thatte–Wickelgren, Lemma 2.1](https://arxiv.org/pdf/2111.06848#page=2))
identifies the local determinant with the annihilator of the larger ideal.
Classical CI linkage gives \(D^{\sim}(d)=\omega_C\), so the degree-\(d+1\)
determinant triple is a basis of \(H^0(\mathbf P^1,\mathcal O(2))\).
The complementary Rao module under liaison is already explained by the
[higher endpoint restriction account](endpoint_log_adjoint_gluing.md) (and classically by Rao's module duality).
The new comparison below computes the embedded two-cut kernel directly
from the finite relative pairing, shows which member of the triple
generates it, and makes its entire degree shift explicit. It needs no
moduli-flatness theorem.

## 1. The fixed reduced module and the actual perfect pairing

The projection centre \(V(z,w)\) misses \(C\) and hence \(Z\). Thus \(A\)
is graded free over \(B\), and its relative dualizing functional
\(\lambda:A\to B\) of degree \(-e\) gives a perfect multiplication pairing.
This is the pairing in the [exact marked apolar realization theorem](marked_apolar_realization.md).
Normalize \(\lambda\) up to scalar. The map
\[
 D\longrightarrow T^*(-e),\qquad
 h\longmapsto (f\mapsto\lambda(h\widehat f)),\qquad
 T^*=\operatorname{Hom}_B(T,B)
\]
is an isomorphism, where \(\widehat f\) is any lift in \(A\).
Indeed, under the perfect pairing on \(A\), a functional factors through
\(T\) exactly when its preimage annihilates \(I_CA\): the converse uses
\(\lambda(hjg)=0\) for all \(j\in I_CA,\ g\in A\), hence \(hj=0\).
The map is \(T\)-linear for the multiplication action on the dual.

As a \(B\)-module the **fixed reduced coordinate ring** is
\[
 T \simeq B\cdot1\oplus B\cdot x\oplus B\cdot y
 \oplus \frac{B\cdot x^2\oplus B\cdot y^2}{B(w x^2-z y^2)}.
\]
Here the degrees of the five displayed generators are \(0,1,1,2,2\).
The relations \(xy=zw,\ x^3=z^2y,\ y^3=w^2x\) generate a reduction to
these five generators. On normalization, their classes have distinct
exponents of \(t\) modulo four except \(x^2,y^2\), which equal
\((s^2t^2)z,(s^2t^2)w\). The relation between them is therefore exactly
the displayed one, because \(z,w\) are relatively prime in \(B\).

Consequently \(T^*\) is \(B\)-free on \(\phi_0,\phi_y,\phi_2,\phi_x\), where
\(\phi_0(1)=1,\ \phi_y(y)=1,\ \phi_x(x)=1\), and
\[
 \phi_2(x^2)=z,\qquad \phi_2(y^2)=w.
\]
All other values on the five generators vanish.
Their degrees are \(0,-1,-1,-1\), respectively.
Let \(S_0,R_0,R_1,R_2\) be their inverse images in \(D\). They have
degrees \(e,e-1,e-1,e-1\); in particular \(D\) has a free basis independent
in size and grading of both the transverse Hilbert function and the
specific two equations. The embedded basis vectors do depend on the
actual perfect pairing.

This is precisely the determinant triple up to a common scale.
On \(z=1\) put \(Y=y-x^3,\ W=w-x^4\), and write \((F,G)^t=M(Y,W)^t\)
in the affine chart. The two nested sequences are regular: \(Y,W\) define
the smooth affine quartic and \(F,G\) its local CI thickening of height
two. The determinant lemma identifies \(\Delta=\det M\) as a generator
of \(D|_{z=1}\) as a \(k[x]\)-module. Here \(T|_{z=1}=k[x]\) is free
over \(k[w]\) on \(1,x,x^2,x^3\), with \(w=x^4,\ y=x^3\).
The restriction of \(\phi_y\) is the coefficient-of-\(x^3\) functional;
its multiplication pairing is perfect (the standard monic quartic
basis has unit anti-diagonal determinant). Hence \(R_0|_{z=1}\) and
\(\Delta\) are both basis elements of the same rank-one \(k[x]\)-module.
They differ by a nonzero scalar since \(k[x]^\times=k^\times\).
Moreover on \(z=1\), \(x\phi_y=\phi_2,\ x\phi_2=\phi_x\).
Thus after a single common normalization
\[
 (R_0,R_1,R_2)|_{z=1}=\Delta(1,x,x^2),
\]
the [determinant triple](endpoint_determinant_triples.md).
Since \(z\) is a nonzerodivisor on \(A\), these affine equalities
determine the homogeneous classes. This argument also constructs the
global triple from the relative pairing without choosing affine lifts
of its middle member.

For example the dual multiplication relations give
\[
 xR_0=zR_1,\quad xR_1=zR_2,\quad yR_0=xR_2=S_0,
 \quad wR_0=yR_1,\quad wR_1=yR_2.
\]
These are the five linear relations of the [computed triple](endpoint_determinant_triples.md)
at \(u=v=1\), together with the definition of the top generator.
They are thus identities of a fixed canonical module embedded into a
source via its perfect pairing, rather than independent constraints
on the rank locus.

## 2. The exact discrepancy between two common cuts

Take positive \(r,s\) and \(J=(w^r,z^s)\subset B\). Then
\[
 \boxed{\ (D\cap JA)/JD
 = k\,[z^{s-1}w^{r-1}R_1],\quad
 \deg [z^{s-1}w^{r-1}R_1]=d+r+s-1.\ }\tag{*}
\]
In particular the quotient has dimension one, concentrated in that
degree. Proof: by perfectness of the pairing on the free \(B\)-module
\(A\), a class \(h\in D\) is in \(JA\) exactly when the associated
functional on \(A\) has image in \(J\). As \(A\twoheadrightarrow T\),
this is exactly the condition for the corresponding functional on \(T\)
to take all five generators into \(J\). For an element
\(p_0\phi_0+p_y\phi_y+p_2\phi_2+p_x\phi_x\) this means
\[
 p_0,p_y,p_x\in J,\qquad zp_2,wp_2\in J.
\]
Thus the kernel modulo \(JD\) is the socle of \(B/J\) in the
\(\phi_2\) slot: the joint annihilator of \(z,w\) is
\(k\cdot z^{s-1}w^{r-1}\), as checked on the monomial basis.
The shift is \((s-1)+(r-1)+(e-1)=d+r+s-1\). This proves (*).

To interpret (*), first note
\(D\cap w^rA=w^rD,\ D\cap z^s A=z^s D\).
Indeed if \(w^r h\in D\), then \(w^r h\,I_CA=0\), and since \(w\)
is a nonzerodivisor on \(A\), \(h\in D\); similarly for \(z\).
Hence restrictions from \(D\) to each actual endpoint graded coordinate
ring are intrinsically the reductions of \(D\) by the corresponding power.
An individually liftable pair of such restrictions, represented by
\(u,v\in D\), has a common homogeneous lift in \(A\) exactly when
\(u-v\in JA\), and has a common lift in \(D\) exactly when
\(u-v\in JD\). These are the elementary two-congruence conditions
in the two respective modules. The difference is well defined in
\((D\cap JA)/JD\), and all classes of this kernel occur as discrepancies
(take \(v=0\)). No uniqueness of an ambient lift is asserted.

At the first cuts \(r=s=1\), the missing common measurement is exactly
the middle determinant section \(R_1\): its pair of endpoint classes
\((R_1\bmod w A,0\bmod z A)\) has an ambient homogeneous lift of degree
\(d+1\) but **no common determinant-module lift**. For an explicit
existence argument write \(R_1=wP+zQ\) in \(A\), as supplied by the
kernel condition (*); then \(zQ\) is an ambient lift. Neither
restriction of \(R_1\) itself on an individual first cut vanishes,
since \(D\) is free and \(D\cap w A=wD\), etc. The same defect is
carried at higher cuts by \(z^{s-1}w^{r-1}R_1\).

This agrees with the classical unique Rao defect of the reduced
rational quartic: the extra normalization section of degree one is
\(s^2t^2\), and its \(z,w\) multiples are \(x^2,y^2\). The
degree-\(d+r+s-1\) ambiguity is dual to this degree-one defect
via the residual in complementary degree \(d-1\):
\(T^{**}/T\) is one copy of \(k(-1)\) from the \((z,w)\) summand
above, while linkage identifies the once-residual section defect in
degree \(d-1\). More precisely the exact sequence \(0\to D\to A\to A/D\to0\) over \(B\), with \(A\) free, identifies (*) with \(\operatorname{Tor}_1^B(A/D,B/J)\). For a discrepancy representative \(u\), choose \(h\) lifting \((u\bmod w^r,0\bmod z^s)\). Restriction to the residual \(R=Z:C\) followed by division by \(w^rz^s\) defines a class in \(H^1(\mathcal I_R(d-1))\): changing the lift changes it by an ambient section. Changing \(u\) by \(JD\) does not change this class. It vanishes precisely when one can subtract a product multiple to obtain a lift in \(D\); this is the same linkage mechanism as in the general log adjoint comparison. Both spaces are one-dimensional, so this map is an isomorphism in the stated degree. The explicit congruence calculation needs neither
linkage nor a choice of residual embedding to establish (*).

## 3. Consequence for the realization question

The higher balanced-log restriction spaces of a singleton are zero
in degree \(d\), so they do not detect this defect at any split
\(r,s\ge1\). In degree \(d+1\), however, the determinant triple
recovers the entire unique common-cut discrepancy at the first split:
it is the dual of the missing degree-one normalization section,
not an unexplained additional invariant. Its higher-cut prolongations
are specified by (*). The proof gives the precise bridge with the
marked apolar exact realization criterion: whenever that criterion
succeeds, inverse Gram images of the four fixed \(B\)-dual functionals
produce the determinant triple and the defect. Conversely knowing
the abstract triple, its five relations, or the one-dimensional
discrepancy does not supply a perfect multiplication pairing or
ensure that a given cap is realized. All of them are automatic once
the full rank and generic local length conditions hold. There is
no new existence/nonexistence conclusion for the open singleton,
nor does the proof assume that its hypothetical source has an
invariant or curvilinear transverse algebra.

This identifies a concrete useful connection, and a stopping point:
rather than add singleton moment constraints in degree \(d\), which
have no coefficients, the first central jets themselves are fixed by the central binary pairing: if \(R_1=wP+zQ\), then for binary degree-two \(f\), the central functional applied to \(Pf\) reads the \(y^2\) coefficient of \(f\) and to \(Qf\) the \(x^2\) coefficient. This follows by taking the linear \(z,w\) coefficients of \(\lambda(R_1x^2)=z,\lambda(R_1y^2)=w,\lambda(R_1xy)=0\). A further condition would need higher embedded coefficients or a relation with the actual equations, not just abstract syzygies or first-jet dimensions. The abstract defect cannot distinguish
successful and unsuccessful rank candidates.
