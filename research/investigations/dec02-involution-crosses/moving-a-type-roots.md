# A moving A-type root can be silent in the sign-cross residue

**Scope.** Characteristic zero. This is a local comparison for a
hypothetical sole-support CI of generic length \(m>1\), with one
smooth mixed-conormal carrier at a fixed endpoint. It distinguishes
two quantities one might try to compare: the numerical exceptional
correction of the mate surface, and the marked endpoint residue of
the sign cross. They need not change together.

## The local comparison

At \(p_0\), work with \(z=1\) and write the standard local form of a
translate as \(y=ax^3,\ w=bx^4\), with \(a,b\ne0\). Set
\(Y=y-ax^3,\ W=w-bx^4\), so
\[
 \tau(x,Y,W)=(-x,-Y,W).
\]
The smooth carrier has a local equation \(f=Y-WA(x,W)\), with
\(A(0,0)\ne0\): this condition and the coefficient of \(Y\) being
one say that both conormal components are nonzero. The actual
global first row is a unit times \(f\) locally. Restrict the
second row \(G\) to \(f=0\). Its Cartier cycle there is \(m[C]\),
so it equals \(W^mU\), with \(U(x,W)\) a unit. Lifting back gives
\(G=W^mU+fH\).

Suppose \(H|_C\) has a simple zero at the endpoint. Then
\(f,W,H\) form a coordinate system and, after absorbing an
\(m\)-th root of the unit, the mate has model
\(uv+W^m=0\). The curve meets the end of the \(A_{m-1}\) chain,
so the numerical self-intersection correction is \((m-1)/m\).
This is the moving-root model from the
[fixed-carrier defect analysis](../../arguments/carriers/normal_carrier_divisor_geometry.md#the-exact-defect-budget-is-concentrated-at-common-singularities);
the [ruling comparison in PR #196](https://github.com/markluxton1/STCI/blob/ebbf1901105175b35e755fdda0fe3c5b469939f7/research/arguments/carriers/quadric_rulings_and_nodal_carriers.md#where-the-gradient-estimate-loses-its-force)
explains why the nodal gradient bound does not absorb that correction.

On \(f=0\), the conjugate row now reads
\[
 (\tau G)|_{f=0}
 =W\left[W^{m-1}U(-x,W)
 -(A(x,W)+A(-x,W))\,(\tau H)|_{f=0}\right].
\]
The even sum is a unit. The bracket has a simple \(x\)-zero
at \(W=0,\ x=0\) and defines one smooth residual branch, with
\(W\) as parameter. The factor \(W\) contributes the reduced
\(C\) once: the bracket is not identically zero on \(W=0\).
On the residual branch \(x=O(W)\), \(y=O(W)\), and
\(w=W+O(W^4)\). Therefore the differential
\((x\,dy-y\,dx)/w\) has no pole there. The branch exists but
its contribution to the [crossed endpoint residue](fixed-chow-and-sign-cross.md#3-locate-the-crossed-residual-contribution)
is zero.

If \(H|_C\) instead has nonzero value at the point, the bracket is
a unit and there is no residual branch at the endpoint. Both
situations give the same endpoint residue, that of the reduced
\(C\), namely \(2a/b\) in the \(p_0\) frame. For an explicit
formal control take \(f=Y-W,\ G=W^m+xf\): the crossed residual
has \(x=-W^{m-1}/2\). These are formal local assertions, not a
construction of a global sole-support CI.

## What can and cannot be counted

If \(\deg G>\deg F\), replacing the actual row \(G\) by \(G+KF\)
allows arbitrary value and first derivative of the local addition
to \(H|_C\) at the endpoint: homogeneous forms of positive degree
separate first jets on the smooth embedded curve, and the local
unit converting \(F\) to \(f\) does not affect surjectivity.
This changes neither the CI ideal nor the original cycle. It can
therefore create or remove the above moving \(A_{m-1}\) root with
no change even in the crossed marked residue at that endpoint.
The local ruling correction on this choice of mate is **not**
a pointwise payment into the crossed-residue budget.

This does not control eigenconormals, where the even sum can
vanish, the off-endpoint intersections, or pairs singular in both
rows. The simultaneous singular locus on the support survives
generator shears: on the support \(d(G+KF)=dG+K\,dF\).
The fixed-carrier formula already distinguishes moving roots
from shared singularities. A next comparison would have to
retain that shared data and the actual source, not sum local
class indices as if they were crossed residues.
