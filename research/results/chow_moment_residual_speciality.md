---
id: STCI-R-0083
type: result
title: Residual cohomology and marked jets force first-moment vanishing on repeated arrangements
scope: "#scope"
statement: "#statement"
proofs:
  - name: low-degree linkage symmetry and conormal filtration
    at: "research/arguments/torus/chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: paired endpoints for mixed residual multiplicities
    at: "research/arguments/torus/paired_residual_endpoint_bound.md#the-residual-conductor-estimate"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: paired conormal separation of residual pieces
    at: "research/arguments/torus/paired_conormal_endpoint_separation.md#the-uniform-estimate"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: coupled conormal jet evaluation at the endpoints
    at: "research/arguments/torus/tilted_endpoint_conormal_jets.md#two-degree-eight-consequences"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: square-zero marked determinant and signed Rao socles
    at: "research/arguments/torus/marked_pairing_rao_socle.md#2-the-determinant-descends-before-taking-residue"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: actual nilpotence and central-root degree constraints
    at: "research/arguments/torus/marked_jet_degree_constraints.md#a-nilpotence-exponent-gives-a-root-degree-filter"
    using: [STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: sign linkage and the cyclic pairing at the critical mate degree
    at: "research/arguments/torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair"
    using: [STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: annihilator transfer and the Rao socle-to-head map
    at: "research/arguments/torus/higher_nilpotent_marked_pairing.md#2-the-annihilator-cross-pairing-is-a-head--socle-map"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Residual speciality and first-moment vanishing

## Scope

Over an algebraically closed field \(k\), let \(J=(F_a,G_b)\), \(a\le b\),
define a proper complete intersection in \(\mathbf P^3_k\) whose reduced
support \(Y\) is preserved by a diagonal torus action. Let \(R\) be residual
to \(Y\) in \(V(J)\). The translated-quartic consequences require characteristic
different from two, with all positive cycle multiplicities interpreted in
the field. The unrestricted target remains characteristic zero.

## Statement

If \(H^1(\mathcal O_R(b-4))=0\), linkage gives \((I_Y)_a=J_a\).
More precisely its dimension is \(\dim(I_Y)_a-\dim J_a\), so the
criterion is exactly exhaustion of the lowest equation space of the
reduced support.
Consequently the smaller generator is an eigenform if \(a<b\), and
the ideal is invariant if \(a=b\). This symmetry criterion is valid in
every characteristic.

For the entire translated-cycle hypothesis in characteristic different
from two, put \(r=\dim J_a\), equal to one for \(a<b\) and two for
\(a=b\). A nonzero moment requires
\[
 J_a\cap(I_Y)_a^\pm=0,\qquad
 \dim(I_Y)_a^\pm\ge r,\qquad
 h^1(\mathcal O_R(b-4))\ge r.
\]
Indeed a sign-eigen member of \(J_a\) is an actual generator and the
one-equation norm criterion forces moment zero. The two parity projections
of \(J_a\) must therefore be injective. In equal degrees the required
residual speciality is at least two; for unequal degrees the smaller
equation must have both parities. This refines the same source-postulation
identity, rather than introducing a second cohomological budget.

For an entire translated-quartic cycle, the criterion implies
\(M_1=\sum_i n_i u_i/v_i=0\). If exactly one component has multiplicity
\(n\ge2\) and all other components are simple, the sufficient bound is
\(4b\ge7n+1\). In particular, exactly one double component and any
number of simple components satisfy the moment relation in every degree;
one triple component and simple companions satisfy it for \(b\ge6\).
In characteristic zero the one-triple class is covered in every degree:
the remaining \((4,5)\) case follows from residual genus, endpoint ranks
and an irreducible extreme component of the actual quartic generator.

For a translated component with homogeneous mark \([w_i:u_i:v_i]\),
put \(U_i=u_i/w_i\) and \(V_i=v_i/w_i\). Its affine endpoint marks
are \((U_i,V_i)\) and \((V_i^2/U_i^3,V_i^3/U_i^4)\). If every
multiplicity is at most two, the residual is the reduced union \(D\)
of doubled components. The endpoint separators have orders
\[
 \alpha_i=\sum_{j\ne i}(3+[U_i=U_j]),\qquad
 \beta_i=\sum_{j\ne i}(3+[V_i^2/U_i^3=V_j^2/U_j^3]),
\]
where \(j\) runs over the doubled components and brackets denote integer
indicators. For nonempty \(D\), the inequality
\(4(b-4)\ge\max_i(\alpha_i+\beta_i)-1\) suffices for \(M_1=0\).
For two doubled components,
\[
 h^1(\mathcal O_D(1))
 =[U_1=U_2]+[V_1^2/U_1^3=V_2^2/U_2^3]
              +[U_1^2/V_1=U_2^2/V_2].
\]
The proof states the configuration-sensitive orders and uniform degree
consequences; this is a sufficient source criterion, not a converse.
For quartic generators in characteristic zero, the later
[three-support theorem](quartic_three_support_vanishing.md) gives all-mate
coverage when multiplicities are at most two, independently of these
conductor inequalities.

[Proof and precise boundaries](../arguments/torus/chow_moment_residual_speciality.md).

### Paired residual endpoint bounds in characteristic zero

For an entire translated-quartic cycle with nonempty residual, allow
arbitrary mixed residual multiplicities and write \(d_i\) for the
generic nilpotence index on each residual primary piece. The multiplicity
bound \(d_i\le n_i-1\) permits using \(n_i-1\) in place of \(d_i\)
throughout. Sum over the residual pieces and put
\[
 \alpha_i=\sum_{j\ne i}d_j(3+[U_i=U_j]),\qquad
 \beta_i=\sum_{j\ne i}d_j(3+[V_i^2/U_i^3=V_j^2/U_j^3]).
\]
Then \(4(b-4)\ge\max_i\{\alpha_i+\beta_i+7(d_i-1)\}-1\)
implies the residual-cohomology vanishing and forces symmetry of the
original smallest-degree equation space. In particular it suffices that
\(b\ge8\) and the spectral collision excess is at most three.
See [the paired endpoint bound](../arguments/torus/paired_residual_endpoint_bound.md).

The [paired conormal separation](../arguments/torus/paired_conormal_endpoint_separation.md)
also gives a uniform sufficient condition using \(d=\sum_i d_i\):
\(4(b-4)\ge7(d-1)-1\) for nonempty residual. It absorbs the
extra cost of opposite partners by using the two conormal directions
of their shared cubic. For spectral collision excess at most \(e\),
it suffices that \(4b\ge7e+8\), in particular \(b\ge9\) for \(e=4\).
The same proof gives a stage-dependent bound for matching cubic
groups, and weighted separators lower the bound further on the
stated noncollinear mixed-multiplicity loci.

For an actual \((6,8)\) source whose entire translated cycle has seven
supports of multiplicities one or two, five are doubled. If neither
endpoint has four collinear affine marks among those five, \(M_1=0\) by the
[five-branch residual estimate](../arguments/torus/paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68).

For \(b=8\), two repeated supports of multiplicities \((4,2)\)
or \((3,3)\), with simple companions and distinct cubic
parameters at both ends, have residual speciality at most one.
It vanishes off the paired jet-rank locus stated in the proof.
Thus the moment vanishes off that locus and throughout the
distinct-cubic locus if \(a=b=8\), by the source-parity criterion.
The same jet proof gives a separate higher-index range with
one reduced neighboring residual piece.
See [the tilted endpoint calculation](../arguments/torus/tilted_endpoint_conormal_jets.md).

### Marked pairing refinements in characteristic zero

For the entire translated cycle with every multiplicity at most two, put
\(S=k[z,w,x,y]\), \(A=S/(F_a,G_b)\), \(B=k[z,w]\), \(\mathfrak m=(z,w)\),
\(C=S/I_Y\), and \(Q_Y=C_B^{**}/C\). The nilradical \(D=\operatorname{Nil}(A)\)
satisfies \(D^2=0\).
The [marked determinant](../arguments/torus/marked_pairing_rao_socle.md)
descends to an alternating \(\bar A\)-bilinear map of degree \(-2\),
\[
 \beta:\bigwedge^2_{\bar A}T\longrightarrow\bar A,
 \qquad T=\operatorname{Tor}_1^B(C,k)
       =\operatorname{soc}_{\mathfrak m}(Q_Y)(-2),
 \qquad 2M_1=\operatorname{Res}_{f,g}\beta(t_F,t_G).
\]
Here \(\bar A=k[x,y]/(f_a,g_b)\) is the actual binary center. The marked
classes have degrees \(a,b\) and signs \((-1)^{a-1},(-1)^{b-1}\).
Either corresponding signed socle being zero forces vanishing. In equal
degrees, dimension at most one suffices. More generally the two marked
classes lying in one cyclic \(\bar A\)-submodule suffices. The support
determines \(T\); the pairing and markings retain the actual source.
This can apply while residual cohomology is nonzero.

The [annihilator comparison](../arguments/torus/higher_nilpotent_marked_pairing.md)
strengthens the support test: it suffices that either indicated signed
socle be contained in \(\mathfrak mQ_Y\). In equal degrees, rank at
most one of the signed socle-to-head map suffices. A nonzero pairing
therefore requires surviving socle-to-head classes in both degrees,
equivalently corresponding direct \(k\)-summands as graded \(B\)-modules.
Their presence is not sufficient for a nonzero moment or a realization.

For arbitrary nilpotence put \(L=\operatorname{Ann}_A D\).
The determinant descends on \(T_L\times T_D\), where
\(T_I=(I\cap\mathfrak mA)/\mathfrak mI\). Its residue factors through
the natural socle-to-head map of \(Q_Y\) on the \(T_D\) argument.
An actual row adjustment
\(G\mapsto G-HF\), \(H\in S_{b-a}\), puts the mate's marking in \(L\)
exactly when
\[
 [G_{\rm op}]=0\quad\text{in}\quad
 D_b/\bigl((D\cap L)_b+S_{b-a}F_{\rm op}\bigr).
\]
Once this holds, vanishing follows if the signed socle-to-head map kills
the marked \(F\) class; in particular \(F_{\rm op}\in\mathfrak mD\)
suffices. Together the row-transfer and module conditions are sufficient
for balance. Without an annihilating-ideal
transfer, the exact failure of scalar descent is a contraction of the
restricted products \(D_{a-1}(D\cap\mathfrak mA)_b\) and its counterpart
in degree \(a+b-1\); higher nilpotence alone does not kill them.
The [whole-cycle cofactor comparison](whole_cycle_cofactor_and_spectral_comparison.md)
factors the scalar through the actual marked row defect under the zero-head-image
hypothesis, and relates its extension to an explicit residual colon ideal.
A balanced actual source can fail full interpolation. The value of
the same functional is \(2\) in the nonzero-moment source of
[R-0089](quartic_quintic_nonzero_first_moment.md).

The separate [degree filter](../arguments/torus/marked_jet_degree_constraints.md)
uses actual nilpotence \(D^\nu=0\). If \(\nu(a-1)<b\) and the smaller
central form \(f\) is squarefree, the smaller generator is an actual
sign eigenform. If all multiplicities are at most two,
\(b\ge2a-2\), and \(f=\prod L^{e_L}\) satisfies
\(\sum_L\lfloor e_L/2\rfloor\le1\), the marked determinant vanishes.
These are roots of the binary central form, not spectral marks.

In characteristic zero, the
[sign-linkage argument](../arguments/torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
gives vanishing for every actual simple/double translated source with
\(b\ge2a-2\). If \(F\) and its sign conjugate are coprime, their auxiliary
residual to the reduced support meets the projection line in length \(a\).
The degree comparison forces \(b=2a-2\) and every support to be doubled
in this case. The length equals the residual degree, so plane sections
through the line produce one global ratio. The two graded links transport
the marked Rao socles to degrees \(0,a-2\) on this residual and the
ratio either kills the smaller socle or makes the two marks cyclic.
Factoring the smaller generator extends the conclusion to reducible
carriers. In particular every actual simple/double source of smaller
degree at most five has zero first moment. The stronger
[quintic support theorem](../arguments/torus/chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
makes the simple/double locus empty in smaller degree five.

## Limitations

Nonzero residual cohomology does not imply a nonzero moment or a realizable
counterexample. Higher residual structures cannot be replaced by their
reduction. The sufficient single-component bound gives no new sole-support
exclusion in smaller-generator degree at least three. [R-0089](quartic_quintic_nonzero_first_moment.md)
refutes unrestricted first-moment vanishing with multiplicities \(3,2\).
It lies outside the simple/double and the one-triple-with-simple-companions
hypotheses above. Unrestricted characteristic-zero sole support remains
open.
The new pairing criteria do not assert generic vanishing of the signed
socle-to-head images on every actual incidence component. The original
square-zero descent does not extend to higher nilpotence without the
additional annihilator or restricted-product condition above.

The [largest constant subscheme criterion](../arguments/torus/full_finite_fiber_descent.md) applies this residual comparison to the pure closure defined by all longitudinal coefficients. Balance of an invariant sub-CI alone does not give balance of the total cycle.

## Review

A repeated-structure researcher derived the linkage and conormal-filtration
criteria. A distinct Sol/max correctness reviewer independently reconstructed
the residual identification, ideal-sheaf duality, saturation, all-characteristic
torus representation argument, and filtration including possible torsion
layers on November 23, 2026. The source-algebra lead supplied the conductor
bound and exact two-component cohomology formula; the same distinct reviewer
reconstructed those proofs and their written formulations. The existing moment theorem and R-0020 are
inherited inputs. That reviewer also checked the written argument and its
characteristic qualifications. The final six-perspective review and
cross-framework synthesis accepted the resulting coverage and explicit gaps;
the affected current accounts were reconciled in the same contribution.
The characteristic-zero one-triple closure and the exact source-space
dimension identity were independently reconstructed by the separate
algebraic-geometry reviewer; the latter also received a generalizations
check. The proof retains inherited low-degree and regular-initial inputs.
The source-parity dimension consequence was independently reconstructed
in the current contribution, including the one- and two-dimensional
actual generator spaces and the use of the inherited source identity.

Independent review of the mixed-multiplicity extension reconstructed
the pure primary closures, the thick endpoint separators and the
conormal filtration after its Cartier twists. The same reconstruction
checked the nilpotence-index version and the uniform small-excess range.
Separate independent reviews reconstructed the complementary conormal
frames, the twisted monomial maps into the actual kernel layers, and
the reduced remainder argument. The weighted polynomial separators
and the two mixed-multiplicity applications were checked separately.
The tilted jet proof received independent reconstruction of its
actual source-lattice comparison, common degree-eight blocks, zero
tilts and higher-index simple-neighbor sufficiency.

On November 30 a distinct extension reviewer independently reconstructed
the written square-zero determinant, signed Koszul/Rao identifications,
cyclic-submodule criterion and equation-space formula, including the
nonzero-residual-cohomology control. A separate degree reviewer and that
extension reviewer reconstructed the nilpotence/root filter, full
sign-eigen conclusion, and the central-root filter at \(b=2a-2\).
These reviews cover the new proof routes and rely on the inherited inputs.

On December 1, the correctness and geometry reviewers independently
reconstructed the sign-linkage length and degree comparison, the two
graded Rao dualities, and the plane-ratio proof of cyclicity, including
the double-root case and the factor reduction. No parity equivariance
of the two linkage isomorphisms is asserted.

The November 30 extension reviewer also reconstructed the annihilating-ideal
determinant, the residue comparison including its factor and orientation,
the actual row-change formula, restricted-product correction and equal-degree
rank refinement. Written-state checking retained the lack of a universal
transfer theorem. A distinct synthesis reviewer checked the generality,
connections and stopping boundary of the two-support application.
