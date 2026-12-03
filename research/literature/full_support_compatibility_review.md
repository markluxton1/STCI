# Literature and repository review: full support and marked jets

**Scope, November 30, 2026.** The target is the necessary implication
actual homogeneous CI with entire translated cycle \(\Rightarrow M_1=0\),
equivalently vanishing of its actual first-jet class \([ps-qr]\).
This review examines two routes: complete cofactor compatibility and
geometric control of the marked jets. Primary texts were checked at the
locations below. New deductions were independently reconstructed in their
linked proof owners. The later [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md) gives an actual \((4,5)\)
cycle of profile \((3,2)\) with \(M_1=1\). The exact memberships and
jet comparisons below retain their proved scopes.

## Full cofactor compatibility

The [exact support system](../arguments/torus/full_translated_support_compatibility.md#exact-support-recognition-without-multiplicity-powers)
uses \(K_s(xy,zw)D\in(F,G)\) and
\(\Delta=xyD-2zwM\in(F,G)\), where \(D\) is the relative Jacobian.
The issue is the zero locus of these **complete** memberships, not another
formula for the residue.

### Chardin: remove auxiliary cofactors by complete remainders

[Chardin, *Multivariate Subresultants*, §III, Theorem 1 and corollary](https://webusers.imj-prg.fr/~marc.chardin/publications/textes/07.MultSub.pdf#page=5)
gives universal relations and exact normal forms on a nonvanishing
subresultant chart. The monomial set has the CI Hilbert-function
cardinality; singular specializations require other charts.

The [new Koszul comparison](../arguments/torus/full_translated_support_compatibility.md#removing-cofactors-without-discarding-compatibility)
shows that the full cofactor incidence is a locally trivial affine bundle
over the zero locus of the two complete remainder sections. Its rank is
\(\binom{2s+1}{3}+1\), the dimension of the two Koszul cofactor kernels.
This holds scheme-theoretically after central-resultant localization and
arbitrary coefficient-base change. Therefore the radical-containment
target for \(\Theta=\operatorname{Res}(ps-qr)\) can be studied directly
on the actual equation-and-mark space, with all memberships retained.

This simplifies the source incidence. The full incidence is not
contained in \(V(\Theta)\) by [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md), which has \(\Theta=2\).
Complete remainders still retain the source conditions when restricting
to subloci where cancellation could hold.

### Residual approximation: an exact complex with the actual equations

[Hassanzadeh--Naéliton, *Residual Intersections and the Annihilator of
Koszul Homologies*, Theorem 4.4 and Corollary 4.5](https://arxiv.org/pdf/1405.4586#page=20)
apply to the specified enlarged sequence \((D,F,G)\). Its positive
homologies are shifted copies of \(D H_i(F,G)\), hence zero, while
zeroth homology is \(S/((F,G):D)=S/I_{Y_{\mathrm{red}}}\).
The [application](../arguments/torus/full_translated_support_compatibility.md#which-residual-intersection-complex-applies)
requires no sliding-depth or CM hypothesis on \((F,G,D)\).
Its terms are Koszul-cycle modules, not necessarily free or perfectly paired.

The [subsequent marked comparison](../arguments/torus/marked_residual_complex_comparison.md)
contracts this actual-equation complex to the colon presentation and
constructs a global support homotopy. Its central multiplier annihilates
the target socle automatically. The canonical map to the original
Koszul complex, the central Tor correction and the actual mixed
cofactor identity are now explicit; none of these displayed comparisons
yet forces the first-jet class to vanish.

[Bouça--Hassanzadeh, *Residual Intersections are Koszul--Fitting Ideals*,
Propositions 5.9 and 5.11](https://arxiv.org/pdf/1810.05134#page=30)
give related low-residual-codimension constructions. The repository already
uses Proposition 5.9 for the
[skew-line link](../arguments/linkage/supported_linkage_operations.md#classical-residual-operations-on-the-skew-line-link).
That earlier application returns the non-ACM quartic; it does not establish
the new marked compatibility. The specific principal-quotient application
above is the more direct input here.

### Eisenbud--Ulrich: distinguish valid socle input from unavailable duality

[Eisenbud--Ulrich, *Duality and Socle Generators for Residual Intersections*,
Appendix A, §1 and Theorem 2.2](https://www.math.purdue.edu/~bulrich/papers/published%20version%20of%20Duality%20for%20Residual%20Intersections.pdf)
already supports the repository's Jacobian-socle and colon arguments.
Its Strong Hypothesis at \(t=0\) requires a CM enlarged-ideal quotient.

For \(J'=(F,G,D)\), some generically nonreduced support, and
\(e=\deg Y_{\mathrm{red}}>1\), the
[new rank calculation](../arguments/torus/full_translated_support_compatibility.md#which-residual-intersection-complex-applies)
gives generic projection rank \(ab-e\) but central length \(ab-1\).
Consequently \(S/J'\) is not CM. This is a demonstrated failure of that
natural strong-duality application, not an assertion that the whole paper
is inapplicable. It explains the preference for the exact cycle complex
above over an unjustified perfect-pairing argument.

The repo also already has the full paired Chow cofactor/norm incidence in
[the pullback envelope](../arguments/torus/full_transverse_chow_pullback_envelope.md).
Its norm condition fixes multiplicities when that is required. The
[polar interpolation account](../arguments/torus/spectral_interpolation_and_polar_saturation.md)
proves that the opposite chain and first-polar Euler syzygy do not add an
independent constraint. Those identities should not be proposed again as
a new compatibility theorem.

## Geometric control of the actual marked jets

### A boundary model that meets the actual endpoint

[Bottacin, Proposition 3.1 and Lemma 3.2](https://www.math.unipd.it/users/~bottacin/papers/hilbert.pdf)
give the Hilbert Poisson structure and its ideal/boundary-Tor anchor.
[Matviichuk--Pym--Schedler, *Holonomic Poisson Geometry of Hilbert Schemes*,
Theorem 1.1 and §3.2](https://arxiv.org/pdf/2212.14763)
retain derived boundary restriction, allowing nonreduced anticanonical
divisors. Their shifted Lagrangian restriction morphism classifies classical
leaves; it does not make an arbitrary actual-source image isotropic.

The [specified residual-plane comparison](../arguments/torus/residual_plane_poisson_boundary.md)
makes this literature relevant to actual endpoint data: on
\(\Pi=V(x_1-x_0)\), with homogeneous residual coordinates \([w:u:v]\),
the paired form has polar divisor \(D=(w=0)+2(v=0)\). The actual plane
CI has a length-\(m\) torus piece and a length-\(3m\) endpoint piece,
and misses \(v=0\). The endpoint calculation is consequently at a
smooth reduced local boundary, where the local normal-form tools apply.

However the reviewed plane-family control in that owner has constant
derived boundary data and the correct length split, but paired form
\(-d\alpha\wedge d\lambda\ne0\). Thus even that strengthened single-plane
condition is insufficient. The missing comparison must use the same
global equations throughout the longitudinal pencil. The
[plane-pencil equation bundles](../arguments/torus/plane_pencil_equation_bundles.md)
already specify these degree bounds and frames; its broader geometric
claims retain their provisional review status. Its first-jet cofactor
torsor is already the target residue, not a new vanishing proof.

For shifted restriction, [Calaque, §3.2](https://arxiv.org/pdf/1306.3235)
uses a smooth boundary in that example. The nonreduced global divisor
here is instead supported by MPS's formulation and
[Brav--Dyckerhoff, *Relative Calabi--Yau Structures II*, Corollary 6.2](https://arxiv.org/html/1812.11913v1#S6.SS1).
Neither statement changes the direction-of-implication limitation.

### Mumford and reciprocity: a genuine sufficient input still needs a modulus

[Zhu, *A1-equivalence of Zero Cycles on Surfaces*, Theorem 3.3](https://math-zhu.github.io/papers/log_mumford.pdf)
annihilates induced logarithmic forms on a family of A1-equivalent cycles.
Our \(\omega\) has a double pole on \(v=0\), so it is not one of those
logarithmic forms on the reduced boundary. Ordinary rational equivalence
of plane-CI zero cycles is insufficient for this meromorphic form.

[Kahn--Saito--Yamazaki, *Reciprocity Sheaves I*, Appendix A, Theorem A.3](https://webusers.imj-prg.fr/~bruno.kahn/preprints/rec-7.1.pdf)
supplies transfer and reciprocity for differential forms with a sufficiently
thick modulus. For instance \(\omega\) extends to
\(\Omega^2_{\mathbf P^2}(2Y_0)\), \(Y_0=L_w+L_v\); the proof's
\((n+1)Y_0\) bound gives \(3Y_0\) as a sufficient, not claimed minimal,
modulus. An explicit family of admissible relations with that modulus
would annihilate the transferred form. No such source-derived relation
has been established. The
[existing spectral boundary norm](../arguments/torus/spectral_boundary_modulus.md)
already explains the same distinction in one dimension: ordinary
principality is available for every actual source, while the normalized
first boundary jet remains exactly the moment to be cancelled.

## Reusable parallel repository work and its provenance

The following proof owners were read in the sibling source checkout
`/Users/l6zy/Projects/STCI`, at HEAD `4052e8d2` **plus its uncommitted
November 30, 2026 working changes**. They are not imported into this
worktree by this review. Their written independent-review records support
the stated scopes; a later integration must retain those owning files and
dependencies. Paths in this table are below `research/arguments/torus/`
in that source checkout.

| Existing work | Reusable consequence | Exact remaining limitation |
| --- | --- | --- |
| `chow_realization_moment_separation.md`, multiple-support continuation | Every actual \((3,b)\) source with at least two supports has \(M_1=0\), arbitrary multiplicities | Together with the inherited sole-support exclusion, cubic generators need not be reopened |
| `quartic_three_support_vanishing.md` | Every \((4,b)\), \(b\ge4\), source with at least three supports has \(M_1=0\), arbitrary multiplicities | Two-support quartic cases remain; one-support is separately excluded |
| `marked_pairing_rao_socle.md` | In the square-zero regime, vanishing of the relevant signed socle piece, or cyclicity of the marked classes, kills the actual determinant | Not a theorem that those sufficient conditions always hold; higher nilpotence has the demonstrated descent error |
| `marked_jet_degree_constraints.md` | If \(\mathcal N^\nu=0\), \(\nu(a-1)<b\), and the smaller central form is squarefree, an actual sign-eigen generator follows, hence \(M_1=0\) | Strict degree inequality and actual central roots matter; arbitrary higher multiplicity is not covered |
| Same degree-constraint owner | Square-zero sources with \(b\ge2a-2\) and at most one central root defect have zero marked determinant | These are central binary roots, not spectral roots |
| `relative_chow_source_jets.md`, `relative_chow_collision_control.md` | Actual marked residue specializes without a correction term; new jets of the special reduced support are separately tracked | No theorem that every repeated source lies in a known balanced family |
| `self_linkage_spectral_pairing.md` | Actual residue duality preserves spectral weights and retains marked presentation data | Abstract self-duality does not pair opposite spectral values or force cancellation |

## Consequence for the next investigation

The complete-remainder source model removes auxiliary cofactors rigorously,
including infinitesimal parameter structure. The residual-approximation
comparison has now been carried out in the
[marked complex owner](../arguments/torus/marked_residual_complex_comparison.md):
the natural support homotopy kills \(K_0P\), and the canonical Koszul
map multiplies by \(J_{f,g}\). Both products vanish automatically in the central socle. The
explicit mixed cofactor correction (MC9) is \(2P\), so its residue
is \(4\) on [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md). The central Tor comparison still preserves
the actual cofactor data for studying restricted vanishing.

For the geometric alternative, compare the whole degree-labelled plane
pencil with the boundary deformation complex, retaining its actual global
frames. The acceptance test is the single paired-scaling contraction,
not an unnecessary assertion of full isotropy. A proposed map must
distinguish an actual projective source from the new constant-boundary
plane control. Existing generator triviality or a symplectic-leaf label
cannot do this.

For \((4,5)\) the whole-support profile \((3,2)\) can have nonzero
moment, while the existing one-character cuts cover a restricted
configuration. The exact remainder and marked cofactor constructions
can compare those source loci.
