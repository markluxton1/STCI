---
id: STCI-R-0152
type: result
title: Prescribed early traces and the next ruling interpolation condition
scope: "#scope"
statement: "#statement"
proofs:
  - name: two splitting types and actual finite lifts
    at: research/arguments/spectral/marked_tower_traces.md#prescribing-transverse-traces-in-the-exceptional-tower
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#proof-scope"
  - name: the correction space over a fixed earlier lift
    at: "#fixed-lift-proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#proof-scope"
---

# When does a prescribed trace constrain the next lift?

## Scope

Over an algebraically closed field of characteristic zero blow up the fixed
rational quartic. The exceptional surface is \(E=\mathbf P^1\times\mathbf P^1\)
with conormal \(\mathcal O_E(-7,1)\). Identify the section cut by the
strict quadric with the diagonal. Take \(e=3v+2,\ v\ge2\), and a smooth
curve \(D\) of type \((e,e)\) meeting the diagonal in \(2e\) distinct marks
\(U\). An embedded tower consists of compatible Cartier divisors
\(D_i\subset iE\) reducing to \(D\). Their cuts on the strict quadric are
transverse jets at the marks. Set \(J=1+\lfloor e/7\rfloor\).

## Statement

1. Arbitrary compatible traces through level \(J\) occur on such towers
   and are realized by the strict intersection modulo \(JE\) of a proper
   pair of degree \(4e\), order \(e\) surfaces. For a common choice of
   \(D,U\) with separated cubic ruling images, the two
   [tangent evaluation bundles](../arguments/spectral/ruling_tangent_tests.md)
   can have splitting indices \((e-1,3e+1)\) and \((2e,2e)\).
   [Construction and proof](../arguments/spectral/marked_tower_traces.md).
2. Assume additionally \(\mathcal O_D(e,-e)\simeq\mathcal O_D\), as in
   that construction. For \(e<7i\le2e\) fix the entire \(D_i\) and assume
   one embedded next lift exists without imposing its trace. Relative to
   that lift, possible changes of trace are, after fiberwise rescaling,
   evaluations at \(U\) of binary forms of degree \(2e-6i\).
   This space has codimension \(6i-1\). Distinct attainable traces differ
   at no fewer than \(6i\) marks, and this is sharp.

## Fixed lift proof

The [local Cartier correction rule](../arguments/spectral/marked_tower_traces.md#prescribing-the-early-traces)
identifies differences with sections of \(B_i=\mathcal O_D(e-7i,e+i)\).
The change of trace is evaluation on \(U\), in local frames for the
equation and exceptional parameter. Under the extra trivialization,
\(B_i\simeq\mathcal O_D(2e-7i,i)\). Both entries lie between zero and
\(e-1\). Restriction from \(E\) is an isomorphism on sections because
subtracting \(D\) makes both entries negative, killing both \(H^0,H^1\).
Restriction to the diagonal is binary multiplication and hence onto in
degree \(2e-6i\). A nonzero form can vanish at any prescribed \(2e-6i\)
marks and no more. For the [grid construction](../arguments/spectral/marked_tower_traces.md)
the twisting section is \(P(x)/P(z)=\lambda T(x)/T(z)\) on the respective
denominator opens. Its weights are \(\lambda\) at the roots of \(P\)
and \(1\) at the roots of \(T\) in diagonal frames. Passing from binary evaluations back to actual corrections uses the inverse weights.

Equivalently, adjunction and the same restriction calculation give
\[
 h^1(B_i(-U))=(7i-e)(e-i),\qquad
 h^1(B_i)=(7i-e-1)(e-i-1).
\]
Indeed the dual bundles have representatives
\((7i-e-1,e-i-1)\) and \((7i-e-2,e-i-2)\) respectively, allowing a
first entry of \(-1\). The difference is the codimension above.

## Proof scope

The two routes check different assertions. The graph and incidence
calculation give the two splittings, and gluing through \(JC\) supplies
actual equations. The correction calculation fixes the previous divisor
and uses restriction on the exceptional product.

## Limitations

The finite construction uses a rational graph, restriction to the
thickened graph and actual homogeneous corrections. The fixed-lift test
uses the stronger ruling identity, not merely its fourth power. It does
not supply the first unmarked lift or address variation of earlier lifts.
The two examples already differ at level two. Their ambient range grows
with degree but ends before the uniqueness threshold and well before the
required level \(3e\). Neither a terminal pencil nor sole support follows.

## Related finite realization and terminal comparison

The fixed-lift codimension does not determine the codimension of the union over moving
previous lifts. The extension domain and the offsets remain to be determined. The
[finite realization of an existing tower](../arguments/equations/exceptional_tower_degree.md#realizing-a-given-finite-tower)
for \(1\le n\le v+1\) allows both degree-\(4e\), order-\(e\) forms to be
chosen afresh, independently of the fixed-lift trace criterion. It is a
working deduction with independently reconstructed proof in that range,
not an existence or relative-family theorem for towers. For a hypothetical
singleton pair with integral full cut, [R0153](integral_exceptional_cut.md)
at \(a=b=4e\) only gives \(\mathcal O_D(-4e,4e)\simeq\mathcal O_D\) and
terminal depth \(3e\). The [strict-rank terminal screen](../investigations/contact-and-singular-carriers/exceptional/strict_rank.md#the-strict-numerical-contradiction)
in I0010 is a separate provisional investigation deduction with stronger
actual-pair hypotheses.
