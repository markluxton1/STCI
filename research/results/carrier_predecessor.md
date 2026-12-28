---
id: STCI-R-0205
type: result
title: Extending an embedded predecessor on a specified integral surface
scope: "#scope"
statement: "#statement"
proofs:
  - name: duality for the product of the two relative ideals
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Extending an embedded predecessor on a specified integral surface

Start one layer short of the desired complete intersection. On a
chosen surface there is a single cohomology group which finds the
missing layer, including its global equation. The curve on which to
compute it is obtained simply by **multiplying two ideals**. It can
be larger than the intersection we seek.

## Scope

Over an algebraically closed field of characteristic zero let \(X\)
be an integral surface of degree \(a\) in \(\mathbf P^3\) containing
the smooth quartic \(C=[s^4:s^3t:st^3:t^4]\). Fix \(b>0\) with
\(m=ab/4\) integral and at least two. Take any **pure** curve
\(Y\subset X\) of cycle \((m-1)[C]\). Put
\[
 K=\mathcal I_{C/X},\quad J=\mathcal I_{Y/X},\quad
 B=V_X(KJ),\quad d=a+b-4,\quad T=\omega_C(-d).
\]
All ideals here are sheaves on \(X\) and twists are ambient. A mate
is a degree-\(b\) form cutting out a curve \(Z\) with support precisely
\(C\) on \(X\). Its immediate predecessor is the once-linked curve
\(Z:C\), obtained by deleting the socle line at the generic point
and taking pure closure. We impose no condition on the singularities
of \(X\), the transverse algebra of \(Y\), or the ordering of the degrees.

## Statement

\[
 \boxed{\quad h^1(B,\mathcal O_B(d))=
 \begin{cases}
 1 & \text{if there is a mate with predecessor }Y,\\
 0 & \text{otherwise}.
 \end{cases}\quad}                                               \tag{1}
\]
A mate in (1) is unique up to scalar **on the surface**. Equivalently
the dual space in (1) is
\[
 \ker\!\left[
 \operatorname{Hom}_C(J/KJ,T)\xrightarrow{\ \Lambda\ }
 H^1(X,J(d))^*
 \right],\qquad \Lambda(q)=\operatorname{tr}_C\circ H^1(q(d)),    \tag{2}
\]
where \(q\) is composed with \(J\to J/KJ\). A nonzero element is
automatically surjective onto \(T\) and its kernel in \(J\) is the
principal ideal of the cut.

Thus one may start with \(Y\) and look for a surface through it, or
start with \(X\) and look for a predecessor. The test needs neither
a prespecified quotient of \(J\) nor a second choice of equations.
It differs from a test of a numerical ray, which can change the degree.

## Proof

Use \(K^\vee=\mathcal Hom_X(K,\mathcal O_X)\), viewed as fractional
multipliers. Both \(K,J\) are maximal Cohen–Macaulay by purity on a
surface. On the Gorenstein hypersurface, their duals are maximal
Cohen–Macaulay and biduality holds. [Duality for the closed immersion](https://stacks.math.columbia.edu/tag/0AU3)
and \(\omega_X=\mathcal O_X(a-4)\) give
\[
 0\to\mathcal O_X\to K^\vee\to\omega_C(4-a)\to0 .
\]
For any nonzero ideal \(I\) of a curve on \(X\), including one with
embedded points, the hypersurface sequence and surface duality give
\[
 H^1(\mathcal O_{V_X(I)}(d))^*
   =H^2(X,I(d))^*=\operatorname{Hom}_X(I,\mathcal O_X(-b)).
\]
Indeed \(H^1,H^2\) of \(\mathcal O_X(d)\) vanish since \(b>0\).
For \(I=KJ\) the last space is
\[
                    \operatorname{Hom}_X(J,K^\vee(-b)).          \tag{3}
\]
Both sides consist of rational multipliers sending \(KJ\) into
\(\mathcal O_X(-b)\).

Any nonzero map in (3) is injective by integrality. Its cokernel has
finite support. Indeed the linear coefficient in the Hilbert polynomial
of \(K^\vee(-b)\) differs from that of \(\mathcal O_X\) by
\(-ab+4=-\deg Y\), just as for \(J\). A finite cokernel vanishes
by depth two of both sheaves. Invert the resulting isomorphism and
compose with \(J\subset\mathcal O_X\). By biduality the resulting
map \(K^\vee(-b)\to\mathcal O_X\) is multiplication by a section
\(g\in H^0(X,K(b))\). Thus in local frames
\[
                       J=gK^\vee=(g):K .
\]
Off \(C\) this says \(g\) is a unit. The section lifts to a homogeneous
form by the hypersurface sequence. Its Cartier cut is the required
curve, with \(J/(g)\simeq T\). Conversely a mate with that predecessor
gives the multiplier \(1/g\) in (3).
Global endomorphisms of \(J\) form a finite-dimensional subalgebra of
the function field, hence just the ground field. This proves (1)
and uniqueness.

The same degree argument gives
\(\operatorname{Hom}_X(J,\mathcal O_X(-b))=0\), since the putative
cokernel would have negative linear coefficient. Thus
\(H^1(\mathcal O_Y(d))=0\). In the sequence
\[
               0\to J/KJ\to\mathcal O_B\to\mathcal O_Y\to0
\]
twisted by \(d\), the boundary factors through the surjection
\(H^0(\mathcal O_Y(d))\to H^1(J(d))\). Use [duality on \(C\)](https://stacks.math.columbia.edu/tag/0E31) to get (2).
For a mate the quotient \(J\to J/(g)=T\) defines a nonzero element
of this kernel. Indeed \(H^1(\omega_C)\to H^1(\mathcal O_Z(d))\)
is surjective since \(H^1(\mathcal O_Y(d))=0\), hence an isomorphism
between lines by complete-intersection adjunction and
\(H^0(\mathcal O_Z)=k\) from the Koszul sequence. The composite
from \(H^1(J(d))\) to the latter group factors through
\(H^1(\mathcal O_X(d))=0\). This proves the assertion about every
nonzero kernel element.

## Locating candidates by their branch orders

At the generic point of \(C\), put \(R=\mathcal O_{X,\eta_C}\)
and write \(\mathfrak m=K_\eta\). The normalization \(\bar R\) has
branch valuations \(v_i\) and residue degrees \(f_i\). Write
\(n_i=v_i(J)\), the minimum valuation of its elements. In the
regular case \(R\) is a DVR, so \(J_\eta=\mathfrak m^{m-1}\) and
\((KJ)_\eta=\mathfrak m^m\). In the singular case put
\[
                   A=R:\mathfrak m=\operatorname{End}_R(\mathfrak m).
\]
Indeed a multiplier carrying \(\mathfrak m\) into \(R\) and sending
some element to a unit would make \(\mathfrak m\) principal. Thus
\(A\subset\bar R\) is an algebra, and \(A/R\) has length one by
the dual sequence in the proof.

In this singular case the exact generic test is
\[
          \sum_i f_i n_i=m\quad\Longleftrightarrow\quad
          J_\eta=gA\quad\text{for a parameter }g\in R
          \text{ of colength }m.                                \tag{4}
\]
Choose \(g\in J_\eta\) attaining all the minima by finite avoidance.
Comparing multiplication by \(g\) on \(R\) and \(\bar R\) gives
\(\operatorname{length}(R/gR)=\sum f_i n_i\), since its kernel
and cokernel on \(\bar R/R\) have equal length. Equality in (4) says
\(J_\eta/gR\) has length one, hence lies in \(gA/gR\) and equals it.
The converse follows since \(A\) contains 1 and is integral over \(R\).
Then \((KJ)_\eta=g\mathfrak m\), and \(B\) has length \(m+1\)
there, with socle \(gA/g\mathfrak m\) of dimension two.

## Limitations

Even on a fixed ray the choices in (4) matter. At orders at least
the conductor thresholds, fixing one such \(g\), all ideals with
these orders passing (4) are \(guA\) with
\(u\in\bar R^\times/A^\times\). Each gives a unique pure closure.
Choosing a generic principal extension of this ideal leaves
\(A^\times/R^\times\). These are unit classes including higher terms,
not just values on the branches. For example in the local ring of
\(k(C)[t^2,t^5]\) at the origin, \(1+t\) has residue 1 but does
not preserve \(\mathfrak m\), since \(t^3\) is missing.
If the normalization quotient has length one, \(A=\bar R\) and
the first choice disappears.

For an actual mate above these thresholds on \(X\) normal off \(C\),
the [two conductor thickenings](../arguments/carriers/branch_conductor_and_pencil.md#the-two-thickenings-around-a-possible-intersection)
satisfy in the singular case
\[
                 B^-\subseteq Y\subset Z\subset B\subseteq B^+ .
\]
Indeed the ideals generically run from \(g\bar R\) down through
\(gA,gR,g\mathfrak m\) to \(g\mathfrak c\), with \(\mathfrak c\)
the conductor. Here \(KJ=gK\) globally by the same preservation
argument along reduced \(C\), so \(B\) is pure by the sequence with
kernel \(\mathcal O_C(-b)\) and quotient \(\mathcal O_Z\). For
\(\delta=1\) we even have \(Y=B^-\) and \(B=B^+\) by purity.
In the regular case
\(Y\subset Z=B^-=B^+\) and \(B\) agrees with \(Z\) after removing
possible embedded points. The thresholds are needed for this
comparison, not for (1).

## Review

Independent reconstruction covered the product duality and the
isomorphism forced by depth, the trace kernel including automatic
surjectivity, and the generic choices and conductor inclusions.
[The socle bound](socle_and_branch_variation.md) detects equality
directly when the last-layer kernel is generically principal.
