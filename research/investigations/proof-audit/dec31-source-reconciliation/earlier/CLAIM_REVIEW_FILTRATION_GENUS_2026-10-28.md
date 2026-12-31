# Claim-level review 2: normal filtration, genus, and characteristic comparison

**Status:** source-level reconciliation with elementary independent arithmetic checks; not a full proof audit, not promotion. 2026-10-28.

## A. General genus identity versus the quartic case

Sources: `notes/2026-10-26-normal-torsion-spectral-genus-budget.md` and its `-audit.md` companion.

For a proper complete intersection of degrees a,b supported on a smooth curve C of degree d and genus g, the source's filtration formula is

    ab = m d,
    p_a(Z) = 1 + m(g-1) - sum_n deg(V_n) - sum_n length(T_n).

Independently, the Koszul resolution yields `p_a(Z)=1+ab(a+b-4)/2`. Combining gives the **necessary** equality

    sum_n deg(V_n) + sum_n length(T_n)
      = m(g-1) - ab(a+b-4)/2.

For the fixed rational quartic, d=4, g=0, and m=ab/4, hence

    sum deg(V_n) + sum length(T_n)
      = -ab/4 - ab(a+b-4)/2.

For (a,b)=(4,4), m=4 and p_a(Z)=33, so the right side is `-36`. This checks the arithmetic in the general identity, **not** whether the prescribed characteristic-two thickening realizes particular graded pieces. The (4,4) case is geometrically instructive but already excluded as an STCI in characteristic zero by the separate quartic-carrier result.

## B. Curvilinear hypothesis is essential

The source and its companion audit distinguish an arbitrary rank profile of the graded pieces from the extra assumption that the generic transverse algebra is `k(C)[y]/(y^m)`. Only in the latter setting can the torsion-free quotient be described by powers of a single line bundle L. Do **not** transfer the formula `V_n ≅ L^n` to a general non-curvilinear intersection.

The audit additionally distinguishes ordinary I-adic filtration from its saturated counterpart. Saturation can produce additional divisors or defects; they cannot be discarded by quoting the ordinary filtration identity. The genus budget is a necessary numerical condition, not a construction or an exclusion by itself.

## C. Characteristic-two degeneration does not supply a characteristic-zero obstruction

Sources: `notes/2026-10-23-quartic-characteristic-conormal.md`, `results/quartic_mu4_degeneration.md`, `results/quartic_conormal_characteristic_jump.md`.

For `F=x1^4-x0^3*x3` and `G=x2^4-x0*x3^3`, the torus chart gives `z^4=1`. Over algebraically closed characteristic zero there are four reduced quartic components; in characteristic two the transverse scheme has length four on one support curve. This illustrates a genuine change in the support, **not** a general theorem that nonsplitting of the conormal bundle prevents all positive-characteristic STCI constructions or all characteristic-zero STCI pairs. The canonical result records control the exact scope.

## D. Two different uses of “conormal”

`notes/2026-10-24-quartic-conormal-independent-audit.md` studies the incidence geometry of contact planes and residual quadratic divisors. It is **not** an independent proof of the conormal bundle splitting or of the genus-filtration statements. The shared word should not be grounds for merging these documents. Its claims about a product parameterization and finite flat residual projection require their own proof/evidence track.

## E. Review dispositions

| Claim | Status of this review | Action |
|---|---|---|
| General genus identity | Arithmetic independently checked; hypotheses inherited | Keep synthesis and audit separately |
| Curvilinear powers-of-L description | Source/audit agree; not independently reproved here | Keep conditional; avoid generalizing |
| (4,4) genus = 33 and required graded-degree/torsion sum = -36 | Independently calculated | Record as consistency check, not new result |
| Four char-0 components versus one char-2 support | Consistent with explicit torus chart | Defer to canonical mu4 result |
| Contact-plane incidence versus normal bundle | Different mathematical objects | Do not merge |

## Open verification tasks

1. Audit the purity and saturation steps in the filtration proof for the exact hypotheses used in an actual homogeneous CI.
2. Compute the graded pieces and torsion for the explicit characteristic-two `(4,4)` example and check the `-36` budget directly.
3. Check whether the genus-budget equality yields new restrictions when residual curves are present; the current identity assumes `Z_red=C`.
4. Review the residual conormal incidence construction separately from bundle-splitting claims.

No historical notes were deleted in this pass.
