# Schemes with a fixed full Chow polynomial

Work over an algebraically closed field of characteristic zero in a fixed
\(\mathbf P^3\). Schemes below are closed subschemes of dimension one;
zero-dimensional associated components are allowed unless purity is imposed.
Equality of Chow forms means equality up to a nonzero scalar, not equality
in the Chow group. This is a classification of embedded subschemes, not of
abstract schemes or orbits under ambient automorphisms.

The [spectral companion](spectral_chow_fibers.md) describes the additional
cycle choices after projecting the full Chow polynomial. The classification
below gives exact data for every geometric point of a full-Chow fiber.
It does not assert a product decomposition of its moduli scheme.
The generic-ideal, contraction and finite-quotient arguments work in any
characteristic and do not require smooth components. Characteristic zero
is retained for the common spectral setting and the fixed quartic's
balanced normal-bundle input; the ribbon statement requires smooth support.

## What the full polynomial fixes

For distinct integral curves \(C_i\), write
\[
 Z=\sum_{i=1}^r n_i[C_i],\qquad R_Z=\prod_i R_{C_i}^{n_i}.
\]
The full classical Chow form determines exactly this effective cycle.
Its irreducible incidence divisors recover the component curves, and their
multiplicities recover the integers \(n_i\). For a curve scheme \(X\),
\(n_i=\operatorname{length}_{\mathcal O_{\mathbf P^3,\eta_i}}
\mathcal O_{X,\eta_i}\), where \(\eta_i\) is the generic point of \(C_i\).
The form forgets the embedded Artin algebra at that generic point and all
zero-dimensional structure. It need not determine the Hilbert polynomial.

For the translated-quartic family, the residual plane form
\[
 \mathcal C_Z(X,Y,W)=\prod_i(w_iX+u_iY+v_iW)^{n_i},\quad w_iu_iv_i\ne0,
\]
contains the same cycle information as \(R_Z\). Unique factorization recovers
the unordered homogeneous factors \([w_i:u_i:v_i]\) and their multiplicities;
the [plane-section construction](chow_section_spectral_geometry.md#the-intermediate-plane-zero-cycle-chow-form)
recovers the corresponding curves. This equivalence is specific to that
family and is not a recovery theorem for arbitrary curves from one section.

## Exact classification by generic ideals and finite quotients

Fix \(Z\) as above and put \(A_i=\mathcal O_{\mathbf P^3,\eta_i}\).
This is a regular local ring of dimension two, with residue field \(k(C_i)\).
All schemes with Chow form \([R_Z]\) are classified, without repetitions, by:

1. For each \(i\), an actual ideal \(J_i\subset A_i\) with
   \(\operatorname{length}_{A_i}(A_i/J_i)=n_i\).
2. A finite-length quotient \(\mathcal I_Y\twoheadrightarrow Q\), taken
   up to isomorphism of quotients, where \(\mathcal I_Y\) is the intersection
   of the contractions of the \(J_i\). Set
   \(\mathcal I_X=\ker(\mathcal I_Y\to Q)\).

Here \(Y\) is the unique pure curve with these generic ideals. The zero
quotient is allowed and gives \(X=Y\). Thus pure curves are classified by
step 1 alone; arbitrary one-dimensional schemes require both steps.

**Proof.** On an affine ambient open meeting \(C_i\), contract \(J_i\)
from the localization at its prime. An ideal of finite colength in \(A_i\)
is primary for its maximal ideal, so its contraction is primary for the
prime of \(C_i\). These contractions commute with restriction: if an open
misses \(C_i\), the primary ideal becomes the unit ideal; otherwise every
new denominator avoids its prime. Noetherianity makes the resulting ideal
sheaves coherent. Their intersection has exactly these minimal primary
components and no embedded associated points. At \(\eta_i\), all other
components become units, so localization recovers \(J_i\). This constructs
the pure curve with cycle \(Z\).

Conversely, a pure curve has only its one-dimensional minimal associated
primes. Its isolated primary components are the contractions of its
generic local ideals, so the construction is unique. For any \(X\) with
cycle \(Z\), remove its zero-dimensional primary components to obtain
this \(Y\). The inclusion \(\mathcal I_X\subset\mathcal I_Y\) has quotient
supported at finitely many closed points. Conversely, the kernel of any
finite-length \(\mathcal O_{\mathbf P^3}\)-module quotient of \(\mathcal I_Y\)
is an ideal and agrees with \(\mathcal I_Y\) at all curve generic points.
It therefore has the same cycle and the same pure hull. Kernels identify
quotients precisely up to the stated equivalence. This proves the claim.

The embedded ideals \(J_i\), rather than just the isomorphism classes of
\(A_i/J_i\), are essential: an embedding records normal directions and
their rational variation along \(C_i\). The contraction performs the
extension across closed points and component intersections. There is no
independent pointwise gluing choice for a pure curve once these ideals
are fixed, but specifying them is much stronger than specifying generic
lengths or abstract Artin algebras.

Inside a specified CI this description also [lifts any split into complementary linked subcurves](spectral_subcycle_linkage.md#deletion-inside-a-specified-actual-complete-intersection).
The generic Artin Gorenstein algebras give complementary lengths by
annihilation, and contraction determines both pure schemes. This does
not give a deletion morphism on Chow space or a CI realization of either piece.

There is a useful finite-order containment. If \(D=\bigcup_i C_i\) is
reduced and \(N=\max n_i\), then
\[
                       \mathcal I_D^N\subseteq\mathcal I_Y.
\]
Indeed the maximal ideal of any local Artin ring of length \(n_i\) has
\(n_i\)-th power zero; contract this generic containment. This bounds
normal order, not the Hilbert polynomial or the degrees of the rational
coefficients specifying the \(J_i\).

The [December 28 pure-structure and moment source comparisons](../../investigations/proof-audit/dec28-source-reconciliation/moments/README.md) retain the proposed classifications in multiplicities two through five, the centered inverse-system span, and finite executable checks. Pure translates and arbitrary pure thickenings have different restrictions; these source proposals do not change the established fiber statements below.

## Hilbert fibers and the reduced-cycle case

For fixed \(Y\) and \(e=\operatorname{length}Q\), step 2 is the Quot
scheme \(\operatorname{Quot}_{\mathbf P^3}(\mathcal I_Y,e)\), with universal
kernel giving an embedded flat family. The exact sequence
\[
 0\longrightarrow Q\longrightarrow\mathcal O_X
 \longrightarrow\mathcal O_Y\longrightarrow0
\]
gives \(P_X(t)=P_Y(t)+e\). It allows both embedded point structure on
\(Y\) and isolated points away from \(Y\).

If every \(n_i=1\), the only possible generic ideal is the maximal ideal,
and the unique pure scheme is \(D\) with its reduced structure. Therefore
all geometric points with cycle \([D]\) and Hilbert polynomial \(P_D+e\)
are exactly the quotients of \(\mathcal I_D\) of length \(e\). In
particular a proper homogeneous CI with reduced cycle is the reduced
union itself; there is at most one embedded CI ideal over that full cycle.

At the level of families, pure hulls can jump, so these pointwise
classifications do not identify the full Hilbert--Chow fiber with a
disjoint union or product of Quot schemes as schemes. Over \(\mathbf C\),
for a **smooth** reduced curve \(D\) in a smooth projective ambient variety,
Ricolfi's [Theorem 2 (arXiv v2)](https://arxiv.org/html/1708.07812v2)
identifies the corresponding scheme-theoretic Hilbert--Chow fiber, for
Rydh's Chow functor, with the Quot scheme. No extension of
that theorem to a singular union or a repeated cycle is used here.

## Explicit classification of all pure doubles of the fixed quartic

Let \(C\) be any of the translated smooth quartics. Its conormal bundle is
\(E=\mathcal I_C/\mathcal I_C^2\simeq\mathcal O_{\mathbf P^1}(-7)^2\),
using the [fixed normal-bundle input](../curve/fixed_quartic_geometry.md).
Every pure scheme with cycle \(2[C]\) is a ribbon, and the complete
embedded classification is
\[
 E\twoheadrightarrow L,\qquad
 L\text{ a line bundle on }C,
\]
modulo isomorphism of the target, with
\(\mathcal I_Y=\ker(\mathcal I_C\to E\to L)\).

**Proof.** The generic algebra has length two, so its maximal ideal
squares to zero. Purity kills the finite-support image of
\(\mathcal I_C^2\) in \(\mathcal O_Y\), giving
\(\mathcal I_C^2\subseteq\mathcal I_Y\).
Then \(L=\mathcal I_C/\mathcal I_Y\) is a torsion-free rank-one sheaf
on the smooth curve \(C\), hence a line bundle. Conversely a surjection
to a line bundle gives the square-zero extension
\(0\to L\to\mathcal O_Y\to\mathcal O_C\to0\), which is pure and has
generic length two. This is the embedded quotient construction discussed
by Bayer--Eisenbud, [Theorem 1.8](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf).

After choosing a splitting of \(E\), write \(L=\mathcal O(d-7)\).
Surjectivity is exactly a pair of degree-\(d\) binary forms without a
common zero. Necessarily \(d\ge0\), and for every such \(d\) the fiber
is the open set
\[
 \{[a:b]\in\mathbf P(H^0(\mathcal O(d))^{\oplus2}):
                 a,b\text{ have no common zero}\}
 \subset\mathbf P^{2d+1}.
\]
For \(d=0\) this is \(\mathbf P^1\). These are parameter spaces of
embedded ideals, not a quotient by changes of the ambient normal
directions. As \(\mathcal O_C(1)=\mathcal O_{\mathbf P^1}(4)\),
\[
                     P_Y(t)=8t+d-5,\qquad p_a(Y)=6-d.
\]
Thus even the single full Chow form \(R_C^2\) admits pure schemes with
infinitely many Hilbert polynomials. This explicit case explains why
fixing a Hilbert polynomial is necessary for one bounded Hilbert problem.

## The complete-intersection subproblem

A specified lift can now be decided constructively by the
[central-length and socle theorem](chow_fiber_ci_recognition.md#the-central-length-and-socle-criterion):
its point-defect quotient must be zero, and its actual graded Artin
reduction at the common disjoint projection line must have length
\(\deg Y\) and one-dimensional socle. The proof recovers the defining
equations. The same owner gives a finite equation-space gcd alternative.

A proper homogeneous CI is pure, so it has no quotient \(Q\) in the
classification. Its generic ideals are two-generated regular-sequence
ideals. These local properties do not imply that the global ideal has
two homogeneous generators. For a fixed type \((a,b)\), the additional
exact condition is the homogeneous ideal resolution
\[
 0\longrightarrow S(-a-b)\longrightarrow S(-a)\oplus S(-b)
 \longrightarrow I_Y\longrightarrow0,
 \qquad S=k[x_0,x_1,x_2,x_3].
\]
Together with the fixed-cycle condition this describes the CI locus;
it is not an explicit normal-form classification in arbitrary degrees.
Its Hilbert polynomial is
\(ab\,t-ab(a+b-4)/2\), and \(ab=\deg Z\).

For total translated multiplicity at most four the
[explicit scheme-fiber classification](low_degree_ci_chow_fibers.md)
goes further: multiplicities one and two admit no CI; at multiplicity
three every realizable full cycle has one CI scheme; at multiplicity
four a full cycle has either no CI, a unique invariant CI, or the
classified exceptional \(\mathbf G_m\) family. In particular none of
the pure doubles classified above is a homogeneous CI.

The [quartic-pencil classification](../../results/quartic_chow_pencil_classification.md)
already solves the proper \((4,4)\) case in the translated-cycle family.
Its exceptional cycle has a nonconstant \(\mathbf G_m\) family of
different CI ideals over one full Chow point; its two full Hilbert limits
also illustrate the finite-quotient part of this classification. Their
[proof owner](quartic_hilbert_chow_limits.md) distinguishes the orbit
closure from the whole Hilbert fiber.

At total multiplicity five, \(ab=20\) and the plane and quadric exclusions
force \((a,b)=(4,5)\) up to order. The realizable cycles are the diagonal
translates of \(3[C_+]+2[C_-]\). Over each such full Chow form the scheme
fiber of the line-resultant morphism on proper CI ideals is a smooth
\(\mathbf G_m\). Linking out the reduced support recovers both equations.
The reduced Hilbert closure of this orbit is a \(\mathbf P^1\) whose two
boundary ideals lose the CI presentation. The pointwise description by
generic ideals and finite quotients above still applies to the entire
Hilbert–Chow fiber. In arbitrary degree, parametrizing the generic ideals
that pass the central tests remains open.
[Generator-degree exclusions](low_degree_ci_chow_fibers.md#why-these-are-complete-low-degree-classifications) · [Full cycle image](../../results/quartic_quintic_cycle_image.md) · [CI fiber and its Hilbert closure](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

## Review scope

Independent correctness review on November 30, 2026 reconstructed the
generic-contraction classification (including coherence, associated primes
and uniqueness), finite Quot correction, normal-order bound, reduced case,
all pure doubles, Hilbert formulas and the CI resolution criterion. It
checked the Bayer--Eisenbud embedded quotient comparison and corrected the
Ricolfi reference to its complex-field, relative-Chow scope and arXiv
theorem numbering. The generality paragraph records the hypotheses actually
used. No scheme-level decomposition over a varying pure hull was accepted.
The linked quartic-pencil and normal-bundle inputs retain their existing
proof scope. The spectral map has a separate review in its companion.

The [monogenic graph presentation](monogenic_transverse_ideal.md) uses this pure contraction for distinct spectral values with each local algebra generated by its spectral coordinate. The [sharp generation theorem](sharp_arrangement_generator_degrees.md) treats a particular family of constant logarithmic jets, not all members of the pure fiber.
