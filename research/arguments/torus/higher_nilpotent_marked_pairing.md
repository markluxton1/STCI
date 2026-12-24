# Annihilator transfer for the higher-nilpotent marked pairing

**Review scope (November 30, 2026).** Independent extension review
reconstructed the annihilating-ideal determinant, the residue head--socle
comparison including its factor and orientation, and the restricted
product correction below, then checked the written account and the
equal-degree rank refinement.
The linked residue, duality and quartic-symbol inputs retain their reviews.
The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
realizes the \((3,2)\) profile and has nonzero marked scalar.

## 1. Annihilating ideals replace square-zero descent

Work over an algebraically closed field of characteristic zero. Fix an
actual proper homogeneous CI \(A=S/(F_a,G_b)\), \(a\le b\), with entire
cycle a sum of translated quartics. Set
\[
 S=k[z,w,x,y],\ B=k[z,w],\ \mathfrak m=(z,w),\ e=a+b-2,
 \quad D=\operatorname{Nil}(A),\ C=A/D,\ L=\operatorname{Ann}_A(D).
\]
The algebra \(A\) is finite graded free over \(B\). Both \(C\) and
\(A/L\) are \(B\)-torsion-free; the latter follows by cancelling any
nonzero base element in an annihilation relation in \(A\). The kernel
\(D\) is graded free, by the depth argument in the
[residue-duality owner](self_linkage_spectral_pairing.md#1-a-global-residue-map-with-its-finite-cokernel).
No assertion that powers of \(D\) are free or saturated is made.

For any homogeneous ideal \(I\subset A\), write
\[
 V_I=I\cap\mathfrak mA,\qquad
 T_I=V_I/\mathfrak mI\simeq\operatorname{Tor}_1^B(A/I,k).
 \tag{HP1}
\]
The Tor identification follows from freeness of \(A\). If \(IJ=0\),
the first-jet determinant gives a degree-\(-2\), \(\bar A\)-bilinear map
\[
 \beta_{I,J}:T_I\otimes_{\bar A}T_J\to\bar A,
 \qquad \bar A=A/\mathfrak mA,
 \qquad ((p,q),(r,s))\longmapsto ps-qr.
 \tag{HP2}
\]
It changes sign when the arguments and ideals are interchanged.
Indeed if \(\delta=z i_0+w i_1\in\mathfrak mI\) and \(\epsilon\in V_J\),
then \(i_\nu\epsilon=0\). Its first normal coefficients annihilate the
determinant, exactly as in the
[square-zero proof](marked_pairing_rao_socle.md#2-the-determinant-descends-before-taking-residue).
Multiplication by \(h\in A\) multiplies a first jet by \(\bar h\), and
changing a lift changes the class by \(\mathfrak mI\). This proves
linearity and representative independence without any condition on \(A/I\).

In particular (HP2) applies to \((L,D)\), to
\((\operatorname{Ann}D^j,D^j)\), and to \((D^i,D^j)\) when
\(D^{i+j}=0\). A general marked opposite-parity equation lies in \(D\),
not automatically in one of its higher powers or in \(L\).

## 2. The annihilator cross-pairing is a head--socle map

Let \(\lambda:A\to B(-e)\) be the ordered relative CI residue, and set
\(Q_Y=C_B^{**}/C\), the finite reduced-support section/Rao module. The
[global duality sequence](self_linkage_spectral_pairing.md#1-a-global-residue-map-with-its-finite-cokernel)
is
\[
 0\to L\to A\xrightarrow\rho D_B^*(-e)\to E\to0,
 \quad\rho(u)(d)=\lambda(ud),\qquad E\simeq Q_Y^{\vee_k}(2-e).
 \tag{HP3}
\]
Here \(\vee_k\) is graded vector-space dual. Modulo \(\mathfrak m\),
duality of the map \(D/\mathfrak mD\to A/\mathfrak mA\) gives a perfect
pairing
\[
 (E/\mathfrak mE)_{a-2}\times(T_D)_b\to k.
 \tag{HP4}
\]
The shifts use \((a-2)+b=e\). Also
\(T_L\simeq\operatorname{Tor}_2^B(E,k)
\simeq\operatorname{soc}_{\mathfrak m}(E)(-2)\), by splitting (HP3)
at \(A/L\) and using that \(D_B^*(-e)\) is free.

Take \(\delta\in(V_L)_a\), \(\epsilon\in(V_D)_b\), and choose full
decompositions \(\delta=z a_0+w a_1\), \(\epsilon=z b_0+w b_1\) in \(A\).
Since \(\rho(\delta)=0\), the free module \(D_B^*(-e)\) contains a unique
\(h\) such that
\[
                 \rho(a_0)=w h,\qquad\rho(a_1)=-z h.
 \tag{HP5}
\]
Its class belongs to \(\operatorname{soc}(E)_{a-2}\). This fixes our
orientation; a standard Koszul convention can instead identify \(\delta\)
with \(-[h]\).

The identity \(\delta\epsilon=0\), followed by residue, gives
\[
 \lambda(a_0b_0)=\lambda(a_1b_1)=0,\qquad
 \lambda(a_0b_1)=-\lambda(a_1b_0).
\]
These values are constants, since the products have degree \(e\).
Evaluating (HP5) at \(\epsilon\) therefore proves
\[
 \boxed{\quad
 \operatorname{Res}_{f,g}\beta_{L,D}([\delta],[\epsilon])
   =2h(\epsilon).
 \quad}                                                   \tag{HP6}
\]
Here \((f,g)\) is the actual binary central CI. Changing a lift of
\([h]\in E\) adds \(\rho(u)\); its evaluation on \(\epsilon\in\mathfrak mA\)
has residue zero in the critical degree. Thus (HP6) is precisely twice
the natural map \(\operatorname{soc}(E)_{a-2}\to(E/\mathfrak mE)_{a-2}\)
followed by (HP4).

Dually, it is controlled by
\[
 \iota_{b-2}:\operatorname{soc}(Q_Y)_{b-2}
                    \longrightarrow(Q_Y/\mathfrak mQ_Y)_{b-2}.
 \tag{HP7}
\]
Under \((T_D)_b\simeq\operatorname{soc}(Q_Y)_{b-2}\), if \(\iota_{b-2}\)
kills the class of \(\epsilon\), (HP6) vanishes for every such \(\delta\).
This is a source pairing with a support-theoretic target, not a claim
that the actual marked equation belongs to \(L\).

## 3. Actual generator adjustment into the annihilator

Put \(c=b-a\). An allowed row change \(G'=G-HF\), with one actual
\(H\in S_c\), preserves the ideal and entire cycle. In \(A\),
\[
 (HF)_{\rm op}=(-1)^c\tau(H)F_{\rm op},\qquad
 G'_{\rm op}=G_{\rm op}-(-1)^c\tau(H)F_{\rm op}.
 \tag{HP13}
\]
Indeed \(\tau F=-2(-1)^aF_{\rm op}\) modulo \(J\). Since
\(H\mapsto(-1)^c\tau(H)\) is a bijection of \(S_c\), an adjustment
with \(G'_{\rm op}\in L\) exists exactly when
\[
 [G_{\rm op}]=0\quad\text{in}\quad
 D_b/\bigl[(L\cap D)_b+S_cF_{\rm op}\bigr].
 \tag{HP14}
\]
This retains the actual ambient equation space, rather than independent
rational multipliers on the components.

The marked scalar is unchanged. On the projection line \(\ell=V(z,w)\),
write \(h=H|_\ell\), \(h_z=H_z|_\ell,h_w=H_w|_\ell\).
The central equation becomes \(g'=g-hf\),
and its determinant numerator becomes
\[
 (ps-qr)'=(ps-qr)+f(qh_z-ph_w).
 \tag{HP15}
\]
Triangular residue transformation and the vanishing of the added ideal
term prove the assertion. With (HP14), apply (HP6) with the equations
interchanged: it suffices that \(\iota_{a-2}\) kill the marked \(F\) class.
A support-only sufficient condition is
\(\operatorname{soc}(Q_Y)_{a-2}^{(-1)^{a-1}}\subset\mathfrak mQ_Y\).
The natural Ext/Tor evaluation used here is compatible with the support
involution; no involution on the actual CI source is required.

The [general cofactor comparison](whole_cycle_cofactor_transfer.md)
now identifies a canonical critical functional on the marked part of
(HP14) whenever the \(F\) class has zero Rao head image. It is enough
for that functional to kill the actual mate class; vanishing of the whole
cofactor class is stronger. The same owner proves generic divisibility
and an exact two-stage extension test under separate carrier hypotheses.

For the curvilinear \((3,2)\) profile this adjustment must kill the first
nilpotent coefficient on the triple component; the double component adds
no condition. For \((4,1)\), it must kill the first two coefficients on
the quadruple component. A fixed actual \(H\) satisfies annihilator
membership globally exactly when it does so at every generic component,
by CI purity. Producing that same ambient \(H\in S_1\) is the global
problem; independently solvable local interpolation does not supply it.

## 4. Marked criteria and the square-zero strengthening

The full polynomial opposite-parity parts \(F_{\rm op},G_{\rm op}\) give
classes in \((V_D)_a,(V_D)_b\). Their determinant residue is \(2M_1\),
the same coefficient of
\(\prod_i(v_iA_2-u_iB_2)^{n_i}\) in homogeneous paired Chow coordinates
\([w_i:u_i:v_i]\), by the
[first-jet theorem](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets).
If \(F_{\rm op}\in L\), it therefore suffices that (HP7) kill the marked
\(G_{\rm op}\) class. Interchanging the equations gives the other criterion.

When \(D^2=0\), both marked classes already lie in \(L\). The signed
Koszul identification in the
[marked pairing owner](marked_pairing_rao_socle.md#3-the-marked-classes-occupy-specific-signed-socles)
places the \(G\) class in
\(\operatorname{soc}(Q_Y)_{b-2}^{(-1)^{b-1}}\). Thus a weaker sufficient
module condition than a missing signed socle piece is
\[
 \operatorname{soc}(Q_Y)_{b-2}^{(-1)^{b-1}}
                         \subset\mathfrak mQ_Y,
 \tag{HP8}
\]
or its counterpart in degree \(a-2\). No equivariance of the actual CI
residue frame is needed: (HP7) is tested on the other marked class, not
on a presumed sign of \([h]\).

A nonzero image of socle in head is equivalent to a graded direct summand
\(k(-d)\) of \(Q_Y\) as a **\(B\)-module**: choose a homogeneous socle
element surviving in the head and split the corresponding head functional.
Conversely a split summand survives. This is not an algebra decomposition.
Thus in the square-zero case nonzero marked moment requires such surviving
classes in both relevant degrees; absence of these summands suffices for
vanishing. Presence alone supplies neither a nonzero pairing nor a source.

In equal degrees \(a=b\), it suffices more generally that the restriction
of \(\iota_{a-2}\) to
\(W=\operatorname{soc}(Q_Y)_{a-2}^{(-1)^{a-1}}\) have rank at most one.
Indeed (HP6) makes its kernel a radical of the scalar pairing on
\(W\times W\) in either argument. The alternating pairing descends to
\(\operatorname{im}(\iota|_W)\), so it vanishes when that image has
dimension at most one. Only the signed location of the markings is used;
the source pairing itself need not be equivariant.

## 5. The exact failure for general marked nilpotents

Put \(V_d=(D\cap\mathfrak mA)_d\). For
\(\delta=z d_0+w d_1\in(\mathfrak mD)_a\), \(\epsilon\in V_b\),
\[
 \boxed{\quad\Omega(\delta,\epsilon)
 =[w]\lambda(d_0\epsilon)-[z]\lambda(d_1\epsilon).\quad}
 \tag{HP9}
\]
The products belong to \(D^2_{e+1}\). Residue there has degree one and
reads their complete first normal classes in
\[
 (\mathfrak mA/\mathfrak m^2A)_{e+1}
       \simeq\bar A_e\otimes\langle z,w\rangle,
 \tag{HP10}
\]
a two-dimensional space. For example \([w]\lambda(d_0\epsilon)\) is
the central residue of \(\bar d_0\) times the \(w\)-coefficient of
\(j(\epsilon)\). This proves (HP9), independently of the chosen decomposition.

Consequently descent of the critical scalar to \((T_D)_a\times(T_D)_b\)
is equivalent to vanishing of these contractions, and their counterparts
with \(a,b\) interchanged. They sample only
\[
                    D_{a-1}V_b\quad\text{and}\quad D_{b-1}V_a.
 \tag{HP11}
\]
Descent itself does not force the surviving marked scalar to vanish.
Replacing (HP11) by all of \(D^2_{e+1}\) imposes a stronger condition.
In fact, for any homogeneous ideal \(I\subset A\),
\[
                  \lambda(I_{e+1})=0\iff I\subset\mathfrak m^2A.
 \tag{HP12}
\]
If a central coefficient is nonzero, perfect binary duality multiplies
it to the socle in degree \(e\), and then multiplication by \(z\) detects
it in degree \(e+1\). If the central coefficient is zero but a first
coefficient is nonzero, multiply that coefficient to the socle directly.
The converse follows by homogeneity and \(B\)-linearity. Thus the large
condition \(\lambda(D^2_{e+1})=0\) is exactly \(D^2\subset\mathfrak m^2A\),
not an unexplained smaller scalar test or an established new covered class.

## 6. What the two-support quartic--quintic profiles can test

The [partition account](chow_quintic_mate_partitions.md) proves irreducibility
of the actual quartic carrier in the \((4,1)\) and \((3,2)\)
profiles. The [quartic-symbol calculation](../quartic_specialization_and_symbols.md#4-which-symmetric-algebra-sections-come-from-quartics)
gives \(H^0(\mathcal I_C^2(4))=kQ_C^2\). Smoothness of the reduced quartic
identifies generic double vanishing with this sheaf square. An irreducible
quartic therefore has a nonzero first symbol along each component, so the
generic local CI algebras here are curvilinear.

For \((4,1)\), \(D^4=0\) and generically \(D^3\) is the socle layer on
the length-four component, with \(D^3D=0\). For \((3,2)\), \(D^3=0\),
and generically \(D^2\) is the socle layer on the triple component, with
\(D^2D=0\). These generic
vanishings extend by CI purity. Duality retains the same spectral value
on each layer; it introduces no opposite eigenvalue for cancellation.

The critical degree in (HP9)--(HP11) is eight. In the actual \((3,2)\)
counterexample, the quartic marking is
\(\alpha=zH_U-wH_h\in\mathfrak mD\), since both cubics vanish on the
reduced support. The
[cofactor functional](../../results/whole_cycle_cofactor_and_spectral_comparison.md#the-cofactor-defect-has-a-critical-functional)
evaluates on the marked mate class to \(\Theta=2\). A degree-one
ambient row change transferring the mate marking into \(L\) would
kill this pairing, so no such row change exists on this source.
The [local calculation](../../results/whole_cycle_cofactor_and_spectral_comparison.md#what-the-whole-cycle-mate-condition-supplies)
also finds the first-stage cofactor defect on the once-residual
scheme at a point where the conjugate carrier is singular.

The [simple-contact comparison](two_support_overlap_quadric_residual.md#quintic-mates-with-simple-contact)
excludes the \((4,1)\) profile on the stated open with ten simple
contact points away from the endpoints. [R-0118](../../results/quartic_quintic_cycle_image.md)
excludes that profile with arbitrary contact. The generic nilpotence orders describe
the local layers; flatness, saturation, and specialization of higher
power quotients require separate conditions.


The [first-loss complementary pairing](first_loss_complementary_pairing.md)
uses the prescribed Jacobian-derived class, not an arbitrary marked
annihilator, to time divisibility and recover the five leading quartic
multiples. Its several-translate formulation requires a shared fifth
section and distinguishes the unweighted multiplicity class from the
weighted moment; it does not force the marked pairing to vanish.
