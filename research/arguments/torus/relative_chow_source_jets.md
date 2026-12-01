# Relative Chow sources: reduction, first jets and specialization

**Review scope (November 30, 2026).** Independent proof review reconstructed
the universal parity lemma, the DVR correction sequences and the marked
residue specialization, and checked this written account. The review
retained both flatness and base-change compatibility of the ambient first
layer in the generalized statement. The fixed-fiber linkage and residue
inputs retain their linked reviews. These comparisons add no UM1 coverage.

There are two ideals with different roles: \(\mathfrak m=(z,w)\) measures
normal order at the **disjoint projection line**, whereas an ideal of a
translated curve measures intrinsic normal order along that curve. The
first-layer lemma below concerns only \(\mathfrak m\). The
[collision control](relative_chow_collision_control.md) retains both
filtrations; failure of its higher intrinsic filtration is not a failure
of the universal first-layer lemma.

## 1. A universal first-layer parity lemma

Let \(R\) be any ring with \(2\) invertible, and let
\[
 C=R[z,w,x,y]/I,\qquad \mathfrak m=(z,w),
\]
where \(I\) is homogeneous for the standard grading and invariant under
\(\tau(z,w,x,y)=(z,w,-x,-y)\). The involution fixes \(R\).
There is a canonical isomorphism, for every ring map \(R\to R'\),
\[
 \boxed{\quad
 (\operatorname{gr}^1_{\mathfrak m}C)\otimes_RR'
 \simeq\operatorname{gr}^1_{\mathfrak m}(C\otimes_RR').\quad}
 \tag{RJ1}
\]
Neither flatness nor reducedness is required.

**Proof.** In ordinary degree \(d\), consider
\[
 0\to(\mathfrak mC/\mathfrak m^2C)_d
 \to(C/\mathfrak m^2C)_d\to(C/\mathfrak mC)_d\to0.
 \tag{RJ2}
\]
The right term is a quotient of \(R[x,y]_d\), so has sign \((-1)^d\).
The left term is a quotient of
\(\langle z,w\rangle\otimes_R(C/\mathfrak mC)_{d-1}\), so has the
opposite sign \((-1)^{d-1}\). Hence it is precisely that eigensummand
of the middle term, and (RJ2) splits degreewise over \(R\). Quotients
by \(\mathfrak m^2\), and the eigensummands defined by \((1\pm\tau)/2\),
commute with arbitrary coefficient base change. Apply the same description
after base change to obtain (RJ1). \(\square\)

This argument does not extend formally to higher layers: normal orders
two apart have the same sign. It also requires an actual involution on
\(C\); an involution on its reduced support alone is insufficient.

## 2. The flat closure of generic reduction

Now let \(R\) be a DVR with uniformizer \(t\), fraction field \(K\), and
residue field \(k\), with characteristic-zero fibers. Put \(B=R[z,w]\).
Fix an actual homogeneous CI family
\[
 A=R[z,w,x,y]/J,\qquad J=(F_a,G_b),
\]
finite graded free over \(B\). Assume its geometric generic reduced
support is a union of translated quartics. Define the flat closure of
generic reduction by
\[
 D=A\cap\operatorname{Nil}(A_K),\qquad C=A/D,
 \tag{RJ3}
\]
where the intersection is inside \(A_K=A\otimes_RK\). Equivalently the
homogeneous ideal of this closure is the contraction of \(\sqrt{J_K}\).
Thus \(C\) is \(R\)-torsion-free, hence \(R\)-flat, and
\[
 D=\operatorname{Nil}(A).
 \tag{RJ4}
\]
Indeed a generically nilpotent element has a power zero after inverting
\(t\); torsion-freeness of \(A\) makes that power zero already in \(A\).
Conversely every nilpotent specializes to a generic nilpotent. Noetherianity
makes this ideal nilpotent. Generic support invariance and contraction
make \(C\) genuinely \(\tau\)-invariant. No involution on \(A\) is asserted.

Write \(A_0=A/tA\), \(C_0=C/tC\). Flatness of \(C\) identifies
\(\bar D=D/tD\) with an ideal in \(A_0\). With
\(N_0=\operatorname{Nil}(A_0)\) and \(H=\operatorname{Nil}(C_0)\),
\[
 0\to\bar D\to N_0\to H\to0.
 \tag{RJ5}
\]
This follows because \(\bar D\) is nilpotent and \(A_0/\bar D=C_0\).
In particular the flat closure and special reduced support have the same
underlying support, but \(\bar D=N_0\) holds exactly when \(C_0\) is reduced.

## 3. Two corrections for filtered specialization

For \(q\ge1\), set
\[
 K_q=D\cap\mathfrak m^qA,\quad
 L_q=\bar D\cap\mathfrak m^qA_0,\quad
 U_q=\operatorname{Tor}_1^R(C/\mathfrak m^qC,k).
\]
There are two successive exact comparisons:
\[
 \boxed{0\to K_q/tK_q\to L_q\to U_q\to0,}
 \tag{RJ6}
\]
\[
 \boxed{0\to L_q\to N_0\cap\mathfrak m^qA_0
 \to H\cap\mathfrak m^qC_0\to0.}
 \tag{RJ7}
\]
The first is filtration specialization for the flat-support module; the
second is the change from that module to special reduction.

**Proof.** In
\(0\to K_q\to\mathfrak m^qA\to\mathfrak m^qC\to0\), the last term is
\(R\)-flat as a submodule of \(C\). Tensoring is therefore left exact.
Freeness of \(A/B\) identifies the reduction of \(\mathfrak m^qA\) with
\(\mathfrak m^qA_0\). The sequence for
\(0\to\mathfrak m^qC\to C\to C/\mathfrak m^qC\to0\) identifies the
kernel of \((\mathfrak m^qC)\otimes_Rk\to C_0\) with \(U_q\).
Its inverse image proves (RJ6). For (RJ7), lift an element of
\(H\cap\mathfrak m^qC_0\) through \(\mathfrak m^qA_0\). Its lift is
nilpotent because its image and the kernel \(\bar D\) are nilpotent.
This proves surjectivity and identifies the kernel. \(\square\)

## 4. Parity removes the new first-image cokernel

Use the induced filtrations and write
\[
 J_1(D)=K_1/K_2,\qquad J_1(\bar D)=L_1/L_2.
\]
The general comparison from (RJ6) is
\[
 0\to\ker(U_2\to U_1)\to J_1(D)\otimes_Rk
 \to J_1(\bar D)\to\operatorname{coker}(U_2\to U_1)\to0.
 \tag{RJ8}
\]
But (RJ2) splits, so \(U_2\to U_1\) is surjective. More precisely,
\[
 \boxed{0\to\operatorname{Tor}_1^R(\operatorname{gr}^1_{\mathfrak m}C,k)
 \to J_1(D)\otimes_Rk\to J_1(\bar D)\to0.}
 \tag{RJ9}
\]
For a direct proof, induced filtrations give
\(0\to J_1(D)\to\operatorname{gr}^1_{\mathfrak m}A
\to\operatorname{gr}^1_{\mathfrak m}C\to0\). Its middle term is
\(R\)-flat. Tensor this sequence and use (RJ1) and the corresponding
exact sequence for \(A_0\to C_0\); the kernel there is \(J_1(\bar D)\).
This proves (RJ9).

Thus no new effective first-jet image of \(\bar D\) appears, although
classes can disappear through the Tor kernel. The same proof only needs
an exact homogeneous quotient \(A\to C\) with \(C\) and
\(\operatorname{gr}^1_{\mathfrak m}A\) \(R\)-flat, \(C\) as in §1, and
\(\operatorname{gr}^1_{\mathfrak m}A\otimes_Rk\simeq
\operatorname{gr}^1_{\mathfrak m}A_0\). Freeness over \(B\) supplies the
last condition here; flatness of the graded piece alone would not.
Nilradicals and complete intersections enter the geometric interpretation.

The new special-reduction directions remain:
\[
 0\to J_1(\bar D)\to J_1(N_0)
 \to\frac{H\cap\mathfrak mC_0}{H\cap\mathfrak m^2C_0}\to0.
 \tag{RJ10}
\]
Indeed (RJ7) is strict for these induced filtrations. Whole translated
support and sign symmetry do not remove \(H\): the covered actual
[quartic collision](relative_chow_collision_control.md) has \(D=0\) and
\(C=A\) but nonreduced \(C_0\), even while all Tor terms vanish.

## 5. Marked equation jets and their residue

Expand \(F=f+zp+wq+O(\mathfrak m^2)\) and
\(G=g+zr+ws+O(\mathfrak m^2)\). The marked classes
\[
 F_{\rm op}=\tfrac12(F-(-1)^a\tau F),\qquad
 G_{\rm op}=\tfrac12(G-(-1)^b\tau G)
\]
belong to \(K_1\): the equations and their conjugates vanish on generic
reduced support and therefore on its closure. Their ambient first jets are
\(([p],[q])\), \(([r],[s])\) in
\(\operatorname{gr}^1_{\mathfrak m}A
\simeq (R[x,y]/(f,g))\otimes_R\langle z,w\rangle\).
The binary resultant is a unit, and relative CI residue commutes with
specialization. Homogeneity therefore gives
\[
 \Theta=\operatorname{Res}_{f,g}(ps-qr)\in R,
 \qquad \Theta\bmod t=
 \operatorname{Res}_{f_0,g_0}(p_0s_0-q_0r_0).
 \tag{RJ11}
\]
The marking and ordered residue orientation are retained. If **both**
generic and special entire cycles are translated quartic cycles, the
[first-jet theorem](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
identifies their scalars with \(2M_1\). A special cycle lacking that
hypothesis has the residue in (RJ11), without this moment interpretation.

Neither correction adds a term to the marked scalar: kernel classes in
(RJ9) have zero ambient jets; new classes in (RJ10) are not the marked
classes of this family. In particular generic zero residue specializes
to zero. This does not constrain every special source by a chosen family.

## 6. Linkage scope and the remaining question

For each fixed fiber with its **own reduced support** \(Y_i\), the
[filtered linkage comparison](sign_symmetry_and_actual_sources.md#linkage-and-the-filtered-parity-generated-inclusion)
identifies \((I_{Y_i}/J_i)_d\) with the dual of residual
\(H^1(\mathcal O_{R_i}(a+b-4-d))\). In the special fiber that module is
\(N_0\), not automatically \(\bar D\). No relative colon, dualizing
module or cohomology base-change assertion is being substituted for (RJ5).
The [existing source-specialization account](../normal-geometry/source_specialization_and_linkage.md)
separately retains the relevant colon/Ext and section/local-cohomology
corrections; the sign-union defect is another construction again.

The gain is a surjective specialization comparison for the effective
flat-support first images, with the kernel and additional special-reduction
image separated. It neither proves the marked image
isotropic nor eliminates its nilradical. The substantive unknown remains
the alternating residue condition on actual homogeneous source incidence;
these sequences describe its specialization without supplying new
universal first-moment vanishing.
