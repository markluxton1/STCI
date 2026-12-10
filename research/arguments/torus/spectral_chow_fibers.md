# Fibers of the spectral Chow polynomial

Let \(k\) be algebraically closed of characteristic zero. We classify fibers
for schemes whose entire one-cycle is a sum of the project's translated
smooth quartics, in fixed ambient coordinates. The spectral polynomial
here is the [specified Chow restriction](chow_section_spectral_geometry.md),
not an unspecified spectral invariant of arbitrary projective schemes.
Forms are taken up to nonzero scalar; ambient automorphisms are not
quotiented unless stated. The [full-Chow companion](full_chow_scheme_fibers.md)
classifies the embedded schemes over each cycle.

## The two forgetful maps

Put
\[
 T=\{[w:u:v]\in\mathbf P^2:wuv\ne0\},\qquad
 B^\circ=\{[u:v]\in\mathbf P^1:uv\ne0\},\qquad
 \pi([w:u:v])=[u:v].
\]
The residual point \(P=[w:u:v]\) represents
\(C_P=[ws^4:ws^3t:ust^3:vt^4]\). For total multiplicity \(m\), the
forgetful maps on geometric objects are
\[
 \{\text{embedded curve schemes with translated cycle}\}
 \xrightarrow{\text{fundamental cycle}}\operatorname{Sym}^mT
 \xrightarrow{\Phi_m=\operatorname{Sym}^m\pi}
 \operatorname{Sym}^mB^\circ.
\]
The middle space is faithfully encoded by the full residual Chow form
\(\mathcal C=\prod_i(w_iX+u_iY+v_iW)^{n_i}\). The final space is encoded by
\[
 \mathcal H(A,B)=\mathcal C(0,-B,A)
              =\prod_i(v_iA-u_iB)^{n_i}.
\]
The first arrow forgets embedded generic algebras and point defects.
The second forgets positions along the homogeneous projection lines.
A spectral root specifies a carrier quadric
\(V(vx_1x_2-ux_0x_3)\), not an individual quartic or its scheme structure.

## Classification of all cycles with a fixed spectrum

Fix
\[
 D=\sum_{j=1}^r m_j[Q_j],\quad Q_j=[u_j:v_j]\in B^\circ
 \text{ distinct},\quad \sum_jm_j=m,
 \qquad [\mathcal H]=[\prod_j(v_jA-u_jB)^{m_j}].
\]
Write \(L_j^\circ=\pi^{-1}(Q_j)\). This is the punctured homogeneous line
\[
 L_j^\circ=\{[w:u:v]:uv_j-vu_j=0,\ wuv\ne0\}\simeq\mathbf G_m.
\]
Then
\[
 \boxed{(\Phi_m^{-1}(D))_{\mathrm{red}}
       \simeq\prod_{j=1}^r\operatorname{Sym}^{m_j}L_j^\circ
       \simeq\mathbf A^{m-r}\times(\mathbf G_m)^r.} \tag{SF1}
\]
In particular the reduced fiber is smooth, irreducible and rational of
dimension \(m\). To choose a cycle with this spectrum, choose an unordered
multiset of \(m_j\) points on each \(L_j^\circ\), allowing repetitions.
Repeated occurrences of one full point mean a multiple curve in the
cycle; distinct points on one line mean different quartics with the same
spectral root. They are different types of collision.

**Proof.** A full multiset splits uniquely according to the distinct
spectral marks. Conversely these submultisets give exactly the prescribed
divisor. The invariant-ring calculation below verifies the statement
scheme-theoretically after reduction, beyond this bijection of points.
For one line, the elementary symmetric functions in its nonzero positions
give \(k[\operatorname{Sym}^n\mathbf G_m]=k[e_1,\ldots,e_n,e_n^{-1}]\),
which proves the last isomorphism.

More precisely, choose over each \(Q_j\) distinct full factors with
multiplicities \(n_{j,1},\ldots,n_{j,s_j}\), summing to \(m_j\).
The resulting multiplicity stratum has dimension \(\sum_js_j\); factors
carrying the same prescribed multiplicity are unordered. The dense open
stratum has all \(m\) full factors distinct, even when spectral roots repeat.

## The scheme fiber retains nilpotents at repeated spectral roots

Formula (SF1) describes the **reduction**. The scheme-theoretic fiber of
the coefficient morphism \(\Phi_m\) has additional structure. Define
\[
 \mathsf K_n=k[\epsilon_1,\ldots,\epsilon_n]/
                  (e_1(\epsilon),\ldots,e_n(\epsilon)),
 \qquad \dim_k\mathsf K_n=n!.
\]
This is the symmetric-group coinvariant algebra. For this ring calculation
only, use the regular ratios \(t=w/v\), \(q=u/v\) on the allowed interior;
within the \(j\)-th root cluster put \(q_i=q_j+\epsilon_i\). Then
\[
 \boxed{\Phi_m^{-1}(D)\simeq
 \prod_{j=1}^r\operatorname{Spec}\!\left[
 \left( k[t_{j,1}^{\pm1},\ldots,t_{j,m_j}^{\pm1}]
              \otimes_k\mathsf K_{m_j}\right)^{\mathfrak S_{m_j}}\right].}
 \tag{SF2}
\]
The permutation group acts simultaneously on the positions and the
infinitesimal spectral displacements. In particular
\[
 \operatorname{mult}_{\mathrm{generic}}\Phi_m^{-1}(D)
             =\prod_jm_j!,
 \tag{SF3}
\]
and the fiber is reduced exactly when every \(m_j=1\).

**Proof.** The ordered spectral coefficient equations prescribe the
elementary symmetric functions of the \(q_i\). Their finite root-ordering
algebra decomposes according to assignments to the distinct roots \(q_j\).
Within one cluster, translation by \(q_j\) identifies its algebra with
\(\mathsf K_{m_j}\). Distinct-root clusters separate uniquely by coprime
monic factorization, including over nilpotent extensions. The full
symmetric group permutes the assignments transitively; their stabilizer
is \(\prod_j\mathfrak S_{m_j}\). In characteristic zero taking invariants
is exact and commutes with quotient by equations from the invariant base:
Reynolds averaging identifies the invariants of the extended equation ideal
with the ideal generated by those equations in the invariant ring.
This proves (SF2). The standard freeness of the polynomial ring over its
symmetric subring gives length \(n!\) to \(\mathsf K_n\); equivalently
its homogeneous Hilbert series is
\(\prod_{i=1}^n(1+z+\cdots+z^{i-1})\).

The ideal generated by the \(\epsilon_i\) is nilpotent and its quotient
is reduced. Exactness of invariants therefore identifies the reduction
with (SF1). At a generic point the full factors in each cluster are
distinct. Ordering them is an étale cover, on which the transverse fiber
algebra is the tensor product of the coinvariant algebras. Length is unchanged
by this étale localization, proving (SF3). For all simple roots (SF2)
is a torus; any repeated root gives generic multiplicity greater than one.

**Two occurrences over one root.** Put
\(a=t_1+t_2\), \(b=t_1t_2\),
\(c=\epsilon_1+\epsilon_2\), \(d=\epsilon_1\epsilon_2\), and
\(z=(t_1-t_2)(\epsilon_1-\epsilon_2)\).
Before imposing the fixed spectrum, the symmetric-square ring in this
spectral chart is
\[
 k[a,b^{\pm1},c,d,z]/
        (z^2-(a^2-4b)(c^2-4d)),
\]
with the open condition \(q_1q_2\ne0\). Setting \(c=d=0\) gives exactly
\[
                   k[a,b^{\pm1},z]/(z^2). \tag{SF4}
\]
The nilpotent persists where \(a^2-4b\ne0\), which represents **two
distinct quartics**. It belongs to the parameter-space fiber; it does
not mean those component curves, or their reduced union, are nonreduced.
Fixing ordered spectral marks in \(T^m\to(B^\circ)^m\), by contrast,
gives the smooth fiber \((\mathbf G_m)^m\). Passing from marks to their
polynomial is the source of the ramification. Compare the existing
[projected-collision analysis](chow_projection_collision_transfer.md).

## From this cycle classification to all embedded schemes

For every cycle selected in (SF1), apply the
[generic-ideal and finite-quotient classification](full_chow_scheme_fibers.md#exact-classification-by-generic-ideals-and-finite-quotients).
Thus the exact geometric-point classification for a fixed spectrum is:

1. Choose the multisets on the lines \(L_j^\circ\).
2. At each distinct resulting curve, choose its embedded generic primary
   ideal of colength equal to its full-factor multiplicity.
3. Contract and intersect these ideals to get the pure curve; choose a
   finite-length quotient of its ideal if point defects are allowed.

This includes all one-dimensional schemes in the stated translated-cycle
domain. It is not a Cartesian product description of families of schemes:
the ambient local rings in step 2 vary with step 1, and pure hulls can
jump in families. The nilpotents in (SF2) are a separate issue from
nilpotents in the embedded curve schemes of steps 2 and 3.

For a proper homogeneous CI the point-defect quotient is zero, and the
contracted homogeneous ideal must have the two-generator resolution in
the [companion](full_chow_scheme_fibers.md#the-complete-intersection-subproblem).
The [central-length and socle criterion](chow_fiber_ci_recognition.md)
decides this condition from a specified lift and recovers its equations.
The [complete low-degree scheme fibers](low_degree_ci_chow_fibers.md)
give an explicit answer for \(m\le4\). Their invariant quartic source
has its own double-cover ramification, even at simple-root spectra;
this differs from the ambient repeated-root ramification in (SF2).
If the spectral polynomial has simple roots, every full cycle is reduced,
so a given full cycle has at most one CI lift. When roots repeat, even
the pure lift can vary. The known
[(4,4) classification](../../results/quartic_chow_pencil_classification.md)
already exhibits different full cycles with the same spectrum and
different CI schemes over a single full cycle; see
[the degree-four projection comparison](chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44).

## Simultaneous symmetry and the domain boundary

Within the connected diagonal ambient action, modulo the longitudinal
subgroup fixing every full cycle factor, the spectrum-preserving action
is one common scaling
\([w_i:u_i:v_i]\mapsto[\lambda^{-1}w_i:u_i:v_i]\).
For \(\mathcal C=\sum_\ell X^\ell D_\ell(Y,W)\), its block weights are
\(-\ell\), as in the [homogeneous formulation](chow_section_spectral_geometry.md#homogeneous-factors-plücker-restrictions-and-the-special-lines).
The coarse quotient of the reduced fixed-spectrum fiber by this common
\(\mathbf G_m\) has dimension \(m-1\); stabilizers can be finite and
nontrivial. Independent scalings of the individual factors would erase
relative positions and would give a different problem. An additional
finite spectral symmetry \(\{\mu\in\mathbf G_m:\mu D=D\}\) matters if
one also quotients by diagonal ambient transformations scaling the spectral
marks. This is not a quotient by the full ambient automorphism group.
For example, coordinate reversal \([x_0:x_1:x_2:x_3]\mapsto[x_3:x_2:x_1:x_0]\)
induces \([w:u:v]\mapsto[u^4:wuv^2:wv^3]\), fixes \([u:v]\), and gives
an additional involution on the cycle fiber. This follows by reversing
the parametrization and rescaling its two homogeneous parameters.

The interior restriction is substantive. The residual-plane projection
\(\mathbf P^2\setminus\{[1:0:0]\}\to\mathbf P^1\) has affine-line
fibers, but that plane is not the compactified orbit Chow surface.
The spectral map on the latter is rational and requires a specified
resolution at its base points. Neither (SF1) nor (SF2) silently classifies
all boundary schemes. The [orbit-surface fan](chow_quotient_fan_and_blowup_comparison.md#2-explicit-complete-fan-of-the-chow-quotient)
and [marked product boundary](marked_chow_configuration_boundary.md)
retain the separate compactification problem.

## Consequences and remaining realization question

The full-Chow equivalence relation fixes an effective embedded cycle;
the spectral equivalence relation fixes only its weighted quadric divisor.
The latter has the explicit rational cycle fibers (SF1) and the
coinvariant infinitesimal structure (SF2). Repeated spectral roots alone
do not identify repeated full factors or nonreduced curve schemes.

For the quartic–quintic spectrum \(3[q]+2[-q]\), \(q=u/v\ne0\), the
ambient cycle fiber (SF1)–(SF3) has reduction
\(\mathbf A^3\times\mathbf G_m^2\) and generic multiplicity \(3!2!=12\)
where all five full factors are distinct. The actual \((4,5)\) cycles
over this spectrum are exactly those with paired factors
\([w:u:v],[w:u:-v]\) of weights \(3,2\). Their common scale \(w/v\)
parametrizes one \(\mathbf G_m\) of cycles. Pulling the proper-CI space
back to the **reduced orbit of realized full cycles** gives a smooth
\(\mathbf G_m^2\) over this spectrum. Its second parameter varies the
embedded ideal over a fixed full cycle. All these ideals have first
moment \(q\). [Actual cycle image](../../results/quartic_quintic_cycle_image.md)
· [CI fiber and spectral projection](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

## Review scope

Independent correctness review on November 30, 2026 reconstructed
(SF1)--(SF4), invariant base change, the nilpotent root-cluster
decomposition, generic length on the distinct-full-factor locus and
the ordered/unordered comparison. It checked the CI and UM1 implications
and the domain boundary. Review corrected the symmetry claim to the
effective connected diagonal action, supplied the additional
coordinate-reversal involution, and independently verified the corrected
homogeneous formula. The tensor-product and invariant-ring notation was
clarified. The existing homogeneous Chow restriction and product-image
proofs retain their original hypotheses and review scope. A separate
integration pass found the framework and navigation consistent with the
still-open actual CI realization question.
