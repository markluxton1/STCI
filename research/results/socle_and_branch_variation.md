---
id: STCI-R-0207
type: result
title: The last socle line bounds branch variation and can force a mate
scope: "#scope"
statement: "#statement"
proofs:
  - name: local dual multipliers and numerical pullback
    at: "#proof"
    using: [STCI-R-0200]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# The last socle line bounds branch variation and can force a mate

Choose just one equation and work at the generic point of the quartic
on that surface. There we can try a single local equation for the other
cut. Its pure closure retains a line of last nilpotents along the
quartic. The degree of this line measures two things at once. One is
the numerical discrepancy of the branch orders. The other is local
failure of the cut to be Cartier. At the adjunction degree both vanish.
In particular, any isolated points over the quartic on the normalization
are ruled out by equality itself.

## Scope

Over an algebraically closed field of characteristic zero let \(X\)
be an integral surface of degree \(a\) through the fixed smooth
quartic \(C=[s^4:s^3t:st^3:t^4]\). Let \(Z\subset X\) be **pure**
of cycle \(m[C]\), \(m=ab/4\ge2\) for an integer \(b>0\).
Suppose \(Z\) is Cartier at the generic point \(\eta\) of \(C\)
on \(X\). Equivalently take a parameter \(g\) of colength \(m\)
in \(R=\mathcal O_{X,\eta}\) and contract \(gR\) to its pure closure.
The generic ring may be singular.

Put
\[
 I=\mathcal I_{Z/X},\quad K=\mathcal I_{C/X},\quad
 J=I:K,\quad S=J/I,\quad T=\omega_C(4-a-b).
\]
The socle \(S\) is the subsheaf of \(\mathcal O_Z\) killed by \(K\).
It is a line bundle on \(C\), since purity gives torsion-freeness
and \(R/gR\) is Artin Gorenstein. The predecessor \(V_X(J)\) is
pure as well, since \(\mathcal O_X/J\) embeds locally in a sum of
copies of \(\mathcal O_Z\).

Use the [branch notation of R-0200](branch_leading_coefficients.md#scope).
On the normalization \(\nu:Y\to X\), write \(\Gamma_i\) for **all**
prime curves over \(C\), with degrees \(f_i\) over \(C\). Put
\(n_i=v_i(g)>0\), so \(\sum f_i n_i=m\) by the valuation formula
for length. Write \(H\) for the hyperplane class, \(M_i\) for the
numerical pullbacks on a resolution and
\(L_{ij}=16 f_i f_j/a-M_i\cdot M_j\).
A priori \(\nu^{-1}C\) could also have isolated points.

## Statement

For every branch there is an effective divisor on its smooth model
of degree
\[
       r\left[f_i(\deg S-\deg T)-(Ln)_i\right]                  \tag{1}
\]
for a common positive integer \(r\) clearing the numerical pullback
denominators. In particular
\[
   \deg S-\big[14-4(a+b)\big]\ \ge\
   \max_i (Ln)_i/f_i\ \ge\ n^{\mathsf T}Ln/m\ \ge0.              \tag{2}
\]
On the fixed quartic, \(Z\) is cut out on \(X\) by a homogeneous
degree-\(b\) equation **if and only if**
\[
                   \deg S=14-4(a+b).                            \tag{3}
\]
There is no assumption on normality off \(C\), the irregularity of
a resolution, or the local generation of \(I\) at the closed points.

## Proof

### The leading multipliers

Write \(D=\sum n_i\Gamma_i\), \(D^\#=\sum n_iM_i\), and choose
a projective resolution on which the strict transforms \(\gamma_i\)
are smooth. Denote their maps to \(C\) by \(p_i\).
Dualize \(0\to I\to J\to S\to0\) into \(\mathcal O_X(-b)\).
The ideals are maximal Cohen–Macaulay on a Gorenstein surface, so
\(\mathcal Ext^1_X(J,\mathcal O_X)=0\). We get
\[
 0\longrightarrow J^\vee(-b)\longrightarrow I^\vee(-b)
       \longrightarrow S^\vee\otimes T\longrightarrow0 .         \tag{4}
\]
Here \({}^\vee\) denotes sheaf dual on the respective support.
The last term is [closed-immersion duality](https://stacks.math.columbia.edu/tag/0AU3)
for the smooth curve in the Gorenstein hypersurface.

Lift a local frame of \(S^\vee\otimes T\) to \(h\in I^\vee(-b)\),
a rational multiplier. At \(\eta\) we have
\(I=gR,\ J=g(R:\mathfrak m_R)\). Biduality gives
\(I^\vee=g^{-1}R,\ J^\vee=g^{-1}\mathfrak m_R\). Thus \(hg\)
is a unit in a local frame. On \(Y\) the divisor of the rational
section \(h\) of \(\mathcal O_Y(-b)\), plus \(D\), is effective
and has no \(\Gamma_i\) component on its domain. Denote this residual
divisor by \(R_h\). Regularity away from \(C\) follows from \(I=\mathcal O_X\)
there.

Choose \(r\) making \(rD^\#\) integral. Numerical pullback of
\(R_h\) is effective by [the exceptional matrix](branch_leading_coefficients.md#bounded-exceptional-corrections).
Hence \(h^r\) gives a regular local section of
\(\mathcal O(rD^\#-rbH)\) on the resolution, with zero divisor
\(rR_h^\#\). Its restriction to each \(\gamma_i\) is generically
nonzero. Two lifts of the same frame differ by a multiplier whose
product with \(g\) is in \(\mathfrak m_R\). They give identical
leading values along every branch. Changing frame multiplies the
restriction by the \(r\)-th power of the pulled-back transition
function, as one sees by lifting the transition function locally
from \(C\). Thus there are nonzero maps of line bundles
\[
 p_i^*(S^\vee\otimes T)^{\otimes r}
          \longrightarrow\mathcal O(rD^\#-rbH)|_{\gamma_i}.
\]
Their zero divisors are locally \(rR_h^\#|_{\gamma_i}\).
Since \((D^\#-bH)\cdot\gamma_i=-(Ln)_i\), this proves (1).
Taking the weighted mean with weights \(f_i n_i/m\) and applying
Hodge index proves (2).

### Equality

If \(\deg S=\deg T\), (1) gives \((Ln)_i\le0\) for every \(i\).
The positive orders and positive semidefiniteness force \(Ln=0\).
All the maps are isomorphisms. Every \(R_h\) therefore misses every
\(\Gamma_i\) on its domain. Indeed at a singular meeting point on
\(Y\), the effective correction to the strict residual has strictly
positive coefficients on the whole exceptional fiber. The fiber
is connected, some component meets the strict residual, and the
orthogonality equations propagate positivity to each neighbor.
The strict branch meets this fiber as well. This would contribute
to the zero divisor in (1).

Fix a point of \(C\). At any isolated inverse point above it, \(h\)
is regular on the normalization since no possible polar curve passes
through it. Add a scalar in a local frame of \(\mathcal O_X(-b)\),
avoiding zero at all these finitely many points. This changes no
frame in (4) and no leading restriction, since all \(n_i>0\).
The new residual still misses the branches. Its image under the finite
map now misses the chosen point. Shrink around it. The injection
\(h:I\to\mathcal O_X(-b)\) is now an isomorphism in codimension one.
At \(\eta\) this follows from \(hg\) being a unit. At every other
height-one point \(I\) is the unit ideal, and a regular nonunit
would still be a nonunit above that point by integrality. A cokernel
of finite support vanishes by depth two. Hence \(Z\) is Cartier on
\(X\). Its divisor pulls back to \(D^\#\), numerically \(bH\)
because \(Ln=0\). Numerical triviality of \(\mathcal O_X(Z-bH)\)
follows by testing on curves upstairs. By
[Cotner–Zavyalov, Theorem 1.1.8(iii)](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64)
it is trivial. The hypersurface sequence lifts the defining section
of \(Z\) to an ambient form of degree \(b\).

Conversely an actual homogeneous cut is Cartier, its pullback has
pure divisorial support, and (4) or adjunction gives \(S\simeq T\).
This proves (3).

## Consequence for a proposed last layer

Given a pure predecessor of cycle \((m-1)[C]\) on \(X\) and a
nonzero map \(q:J\to T\), put \(I=\ker q\). If \(I_\eta\) is
principal, its colength is \(m\) and its pure curve has socle
\(S=\operatorname{im}q\). Indeed the extension of the predecessor
by this line is pure, and any further quotient of the socle would
be a punctual subsheaf of the predecessor. Since \(S\subseteq T\),
(2) forces equality and \(q\) is surjective. The criterion already gives the mate. In particular the
[trace test](carrier_predecessor.md#statement) then passes automatically.

## Limitations

This treats a **specified** extension. One must still find a global
line of the right degree and a genuine generic principal equation
on the carrier. A favorable local transverse algebra alone supplies
neither.

## Review

Independent reconstruction checked the colon and depth argument, the
local lifts and their transitions, the signs and simultaneous equality
in (1)–(2), propagation along exceptional fibers, and the local scalar
adjustment including isolated inverse points. The last-layer consequence
requires a principal kernel at the generic point. The
[least-surface bound](least_surface_socle_bound.md) trades this generic
assumption for minimality of the surface and treats arbitrary socle rank.
