---
id: STCI-R-0149
type: result
title: Maximum transverse contact in a quartic pencil with fixed first normal equation
scope: "#scope"
statement: "#statement"
proofs:
  - name: the residual quartics and the five singular points
    at: "research/arguments/carriers/quartic_pencil_contact_slopes.md#high-contact-in-a-pencil-with-a-fixed-first-normal-equation"
    using: [STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Maximum transverse contact in a quartic pencil

## Scope

Over an algebraically closed field of characteristic zero, take the
explicit quartic \(F\), quintic \(G\) and quadric \(q=xy-zw\) of
[R-0089](quartic_quintic_nonzero_first_moment.md#statement).
Put \(S_\lambda=V(F+\lambda q^2)\) for \(\lambda\in k\). All are
integral normal surfaces. Their sections on \(Q=V(q)\) cut the same
two reduced quartics \(C=[s^4:s^3t:st^3:t^4]\) and \(D\).
Consider all degree-\(b\) homogeneous forms nonzero modulo the
carrier, allowing arbitrary residual curves. Write \(m,n\) for
their divisor multiplicities on \(C,D\).

## Statement

On \(S_0\) the maximum of \(m\) is \(\lfloor3b/5\rfloor\) for every
\(b\ge1\). In degree \(5j\), the order-\(3j\) sections form precisely
the line spanned by \(G^j\) modulo \(F\). On every \(S_\lambda\)
with \(\lambda\ne0\) one has \(15m+n\le8b\). At \((b,m)=(5j,3j)\)
the space of sections of at least that order therefore has dimension zero.
Powers of \(q\) give order \(\lfloor b/2\rfloor\) with a linear factor
in odd degree. On every noncentral member the maximum is 16 at \(b=31\).
Its limiting ratio to \(b\) exists and lies in
\([8-2\sqrt{14},8/15]\). [Contact bounds and the actual degree-31 sections](../arguments/carriers/quartic_pencil_contact_slopes.md).

## Review

Independent reconstructions checked the Segre factorization, the quadratic
forms at all ten marked points, the cubic on the radical at the five
central singularities, and the two endpoint lengths on the opposite quartic.
They reconstructed the central section division and the independent
numerical intersections on the resolved nodes. In particular, the
noncentral inequality allows the residual divisor to contain \(D\).
The Cartier double \(2C\) and its self-intersection give the
noncentral section lower bound by Riemann–Roch. This argument permits
other isolated singularities away from the quadric.
The earlier classification in R-0089 required the full cycle to consist
of translates. The maximum here ranges over every mate of the given degree.

## Limitations

The exact maximum for arbitrary mate degree and the value of the
limiting ratio on the noncentral members remain open. These
comparisons concern this particular pencil.
