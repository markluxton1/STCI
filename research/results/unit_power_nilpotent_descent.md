---
id: STCI-R-0109
type: result
title: Unit powers cannot repair nilpotent descent defects
scope: "#scope"
statement: "#statement"
proofs:
  - name: finite logarithm and minimal reduced exponent
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/conductor_descent_algebra.md#7-what-is-reusable-and-what-remains-to-compute"
---

# Unit powers cannot repair nilpotent descent defects

## Scope

Assume more generally that `R ⊂ T` is a finite extension of Noetherian
Q-algebras, and q∈T is a unit. Write Rred and Tred for their reductions.
The induced map Rred→Tred is injective: a member of R which is nilpotent
in T is already nilpotent in R.

## Statement

If the reduced image of the unit q belongs to Rred, a positive power belongs to R if and only if q itself belongs to R. More generally, if d is the least positive reduced descending exponent, either no full positive power descends or the full positive exponents are exactly the positive multiples of d. The nilpotent structure cannot increase the least exponent once eventual descent is established.

## Proof

**Unit jet lemma.** If qred belongs to Rred, then

    q^k ∈ R for one positive k  ⇔  q ∈ R.        (2)

Proof. Integrality shows that qred is a unit in Rred: an element of Rred
which becomes a unit in the integral extension Tred cannot lie in a
maximal ideal, by lying over. Choose a lift r∈R of qred. The nilradical
of R is nilpotent, so r is a unit of R. Now q/r=1+n with n in the
nilradical N of T; N is nilpotent. Finite polynomials define

    log(1+n)=n−n^2/2+n^3/3−...,
    exp(z)=1+z+z^2/2!+...,

on N, and they are inverse. If q^k∈R, then (q/r)^k∈R and

    k log(q/r)=log((q/r)^k) ∈ R.

Since k is invertible, log(q/r)∈R∩N. Taking its finite exponential gives
q/r∈R and hence q∈R. The reverse implication is immediate. This proof
retains every nilpotent layer of T; it is not a first-jet argument.

There is a useful exact reformulation. For a unit q define

    Ered={n∈Z : qred^n ∈ Rred^×}.

This is a subgroup of Z. If Ered={0}, no positive full power descends.
Otherwise write Ered=dZ with d≥1. Then the set of positive full
descending powers is either empty or precisely

    {d,2d,3d,...}.                               (3)

Indeed, a successful k has k=dm. Applying (2) to the unit q^d shows
that (q^d)^m∈R forces q^d∈R. Conversely its multiples then descend.
Thus the nilpotent structure can invalidate every reduced candidate,
but cannot force a larger multiple of the reduced minimum d to become
the first successful power.

The unit condition is essential. For A=k[t^2,t^3]⊂B=k[t], q=t does not
descend whereas every q^k with k≥2 does. Its conductor residue is
nilpotent and is not a unit.

## Limitations

The unit and characteristic-zero hypotheses are essential. The proof retains all nilpotent layers rather than only the first jet. The [Artinian unit quotient](../arguments/carriers/conductor_descent_algebra.md#8-full-unit-quotient-and-its-canonical-torsion-lift) explains the torsion lift and logarithmic certificate in a local Artinian setting; [R-0101](finite_algebra_unit_phase_criterion.md) gives a finite-dimensional matrix/etale-phase version. This lemma does not determine whether a given reduced phase has finite order or establish global geometric descent.
