---
id: STCI-R-0206
type: result
title: A partial normalization linking branch variation to the last layer
scope: "#scope"
statement: "#statement"
proofs:
  - name: the conductor double curve and descent of a line bundle
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0205]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# A partial normalization linking branch variation to the last layer

If a surface is singular along the entire quartic, a small intermediate
surface is particularly useful. It adds just one generic layer to the
ring. The inverse image of the quartic there has degree **two** over
the quartic, however many branches the full normalization has. For a
predecessor that becomes an invertible ideal on this surface, we can
measure the discrepancy of its branch orders from two Euler characteristics.
At numerical equality the remaining question of the **exact degree**
can be read on the double curve.

## Scope

Use [R-0205](carrier_predecessor.md#scope). Thus \(X\) is integral
of degree \(a\), \(C\) is the fixed quartic in characteristic zero,
\(m=ab/4\) and the proposed predecessor \(Y\subset X\) is pure of
cycle \((m-1)[C]\). Write \(K=\mathcal I_{C/X}\),
\(J=\mathcal I_{Y/X}\), \(T=\omega_C(4-a-b)\).
Assume \(X\) **singular generically along \(C\)**. Then \(a\ge6\)
by [restriction to the smooth quadric](../arguments/equations/branch_jet_comparison.md#the-valuation-quotient-and-its-extension-problem).
There is no assumption of normality off \(C\) or on the irregularity
of the full normalization.

Define
\[
 \mathcal A=\mathcal End_X(K)=K^\vee,\qquad
 S=\operatorname{Spec}_X\mathcal A,\qquad E=S\times_X C .
\]
The equality and the description of this finite birational map are
proved below. Require that **multiplication makes \(J\) an invertible
\(\mathcal A\)-module**, viewing both inside the function field.
This is necessary for an actual mate with predecessor \(Y\). To test it,
first use [the generic test](carrier_predecessor.md#locating-candidates-by-their-branch-orders).
If it passes, \(J\) is stable under \(\mathcal A\) everywhere by
purity, since \(\mathcal A J\subseteq K\) and the image in
\(\mathcal O_Y\) vanishes generically. It remains to test local
generation by one element on \(S\) at finitely many points.

Let \(\mathcal L\) denote the line bundle \(J(b)\) on \(S\), and put
\[
 c=\chi(J(b))-\chi(\mathcal A),\qquad
 e=\chi((J/KJ)(b))-\chi(\mathcal A/K).
\]
Here \(c=0\) prescribes the expected Hilbert polynomial of the
predecessor, equivalently \(p_a(Y)=2(m-2)(a+b-4)\). Indeed the
deleted layer \(T\) has Euler characteristic \(-1-4(a+b-4)\),
and the expected cut has Euler characteristic \(-2m(a+b-4)\).
The number \(e\) measures the change in degree on \(E\).

## Statement

Write \(n_i=v_i(J)\) for the orders on the full normalization, \(f_i\)
for the degrees of the branches over \(C\), and
\(L_{ij}=16 f_i f_j/a-M_i\cdot M_j\) as in
[R-0200](branch_leading_coefficients.md#scope). Then
\[
 \boxed{\quad n^{\mathsf T}Ln=-\mathcal L^2=e-2c\ \ge0 .\quad}    \tag{1}
\]
Equality holds precisely when \(\mathcal L\) is torsion, and then
\(c=e=0\). Equivalently some power \(J^r\) is the ideal of the
predecessor of a degree-\(rb\) mate. This can change the embedded
curve.

At equality the following are equivalent.

* \(Y\) itself is the predecessor of a degree-\(b\) mate.
* \(\mathcal L|_E\) is trivial.
* \(\operatorname{Hom}_C(J/KJ,T)\ne0\).

In particular the last condition needs **no separate cohomology
test** here. When \(E\) is generically nonreduced, equality alone
gives the original degree. In general the order of \(\mathcal L|_E\)
is the least power in the assertion about \(J^r\).

## Proof

### The intermediate surface

At the generic point \(K^\vee\) preserves \(K\) by the nonprincipal
maximal-ideal argument of R-0205. It does so everywhere, since the
image of \(K^\vee K\) in \(\mathcal O_C\) vanishes generically.
This proves the asserted equality of fractional sheaves. By biduality
the conductor of \(S\to X\) is \(\mathcal A^\vee=K\).
Since \(\mathcal A\) is maximal Cohen–Macaulay on \(X\), \(S\) is an
integral Cohen–Macaulay surface. [Finite duality](https://stacks.math.columbia.edu/tag/0AU3)
gives \(\omega_S=K(a-4)\) as an \(\mathcal A\)-module. Consequently
\[
 h^1(\mathcal O_S)=h^1(K(a-4))=0 .
\]
Indeed \(H^1(\mathcal O_X(a-4))=0\), and the degree-\((a-4)\)
forms span all sections on \(C\). The exponents \(0,1,3,4\)
have all pairwise sums from 0 to 8 and all later degrees are full.

Put \(U=\omega_C(4-a)=\mathcal O_{\mathbf P^1}(14-4a)\). Dualizing
the sequence of \(C\) gives \(\mathcal A/\mathcal O_X=U\).
Thus the algebra of \(E\to C\) is locally free of rank two with
trace splitting
\[
                     \mathcal A/K=\mathcal O_C\oplus U .
\]
In particular \(H^0(\mathcal O_E)=k\). The trace-zero line squares
into \(\mathcal O_C\). Either this multiplication is generically
nonzero and \(E\) is reduced by flatness, or it is zero and \(E\)
is a square-zero thickening with nilradical \(U\).

### Computing the square

Let \(H\) be the hyperplane pullback. The Hilbert polynomials of
\(J(b)\) and \(\mathcal A\) have the same linear and quadratic
coefficients, since \(ab-\deg Y=4=\deg C\). Thus \(H\cdot\mathcal L=0\).
Their difference \(c\) is unchanged under a common twist, as is \(e\)
since the two bundles pushed down from \(E\) have the same rank.
Subtract the restriction sequences of \(\mathcal L\) and \(\mathcal O_S\)
at twist \(a-4\). Their kernels are \(\omega_S\otimes\mathcal L\)
and \(\omega_S\). Duality gives
\[
 \chi(\mathcal L^{-1})-\chi(\mathcal O_S)=c-e .
\]
The [Euler polynomial for numerical intersections](https://stacks.math.columbia.edu/tag/0BEL)
therefore gives
\(\mathcal L^2=\chi(\mathcal L)+\chi(\mathcal L^{-1})-2\chi(\mathcal O_S)
=2c-e\). No Cartier assumption on \(\omega_S\) is involved.

The full normalization factors through \(S\). On it the extended
invertible ideal is the ideal of the Cartier divisor
\(\sum n_i\Gamma_i\), since \(J\) is the unit ideal off \(C\).
Its hyperplane degree is \(ab\). Pulling \(\mathcal L\) to a
resolution thus gives \(bH-\sum n_i M_i\), with \(M_i\) the numerical
pullbacks. Its square is unchanged by this birational pullback and
equals \(-n^{\mathsf T}Ln\). Hodge index gives (1), with equality
precisely for numerical triviality on the resolution, equivalently
on \(S\) by testing on curves mapping onto each curve.

The [theorem of the base, Proposition 4.3](https://chngr.github.io/assets/theorem-of-the-base.pdf)
and \(H^1(\mathcal O_S)=0\) now give torsion. Conversely torsion gives
numerical triviality and \(c=e=0\), since the Euler polynomials for
powers on \(S,E\) are periodic. Products of the invertible ideal on
\(S\) agree with its powers as a fractional ideal. A trivialization
of \(\mathcal L^r\) supplies a generator
\(g\in H^0(X,J^r(rb))\) with \(J^r=g\mathcal A\) in local frames.
It already lies on \(X\) and lifts homogeneously. Its zeros are
exactly \(C\), and \(g\mathcal A=(g):K\) as in R-0205. Conversely
the predecessor identity gives the trivialization. This also proves
the necessity of the invertibility hypothesis at \(r=1\).

### Detecting the least power on the double curve

At numerical equality, any power of \(\mathcal L\) trivial on \(E\)
is trivial on \(S\). Indeed the conductor square expresses
\(\mathcal O_X=\mathcal A\times_{\mathcal A/K}\mathcal O_C\).
Glue this power to \(\mathcal O_C\) along the given trivialization.
Locally over a point of \(C\), the finite algebra is semilocal and
\(K\) lies in its Jacobson radical. A generator matching the
trivialization lifts by Nakayama, so the glued module is invertible.
The resulting line bundle on \(X\) is numerically trivial by finite
surjectivity. It is trivial by
[Cotner–Zavyalov, Theorem 1.1.8(iii)](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64)
for projective complete intersections of dimension at least two,
including singular hypersurfaces. This proves the least-power claim.

Projection onto \(U\) after multiplication is a perfect
\(U\)-valued pairing on \(\mathcal A/K\), as the trace splitting
shows locally. Since \(U(-b)=T\), it identifies
\[
              \operatorname{Hom}_C(J/KJ,T)=H^0(E,\mathcal L^{-1}|_E).
\]
On a reduced \(E\) a nonzero section of a torsion line has a nonzero
constant power, hence is a trivialization. In the square-zero case
\(\operatorname{Pic}(E)\) has no torsion. Its kernel over
\(\operatorname{Pic}(C)=\mathbf Z\) is the additive group \(H^1(C,U)\)
by the units sequence, since constants lift. This proves all assertions.

## A sharp genus test when the normal order is at least three

Suppose the equation of \(X\) has order \(p\ge3\) on \(C\).
Then \(E\) is a ribbon, a square-zero thickening of \(C\) by the line
\(U\). Put \(w=\deg(\mathcal L|_{E_{\rm red}})\). We have
\[
 (Ln)_i=f_i w,\qquad
 2(m-2)(a+b-4)-p_a(Y)=\frac{m-2}{2}\,w,\qquad w\ge0 .              \tag{2}
\]
Thus the largest possible genus here is attained precisely by an
actual predecessor. If \(w>0\), there is **no mate on this carrier
in any degree**. A positive kernel vector would have strictly positive
pairing with \(Ln\), contrary to symmetry.

To see the ribbon assertion, at \(\eta_C\) write the surface equation
in the ambient regular local ring with parameters \(x,y\) as
\(f=xh+yg\) with \(h,g\in(x,y)^{p-1}\). In the fraction field of
the quotient, \(v=g/x=-h/y\) preserves the maximal ideal.
It is not in the ring. A lift \(v_0\) would give
\(g-xv_0=fA,\ h+yv_0=fB\), implying \(1=yA+xB\).
So \(v\) generates the length-one extension. Write
\(g=xg_1+yg_2,\ h=xh_1+yh_2\) with coefficients in
\((x,y)^{p-2}\). Multiplying the equations for
\(v-g_1\) and \(v+h_2\) gives
\(v^2=(g_1-h_2)v+g_1h_2-g_2h_1\) in the maximal ideal.
Thus the trace-zero square is generically zero, hence zero on \(C\).

The restriction sequence of the ribbon gives \(e=2w\).
Every smooth branch curve maps to \(E_{\rm red}=C\), giving
\((Ln)_i=f_i w\). Thus \(n^{\mathsf T}Ln=mw=2w-2c\).
Since \(c=p_a(Y)-2(m-2)(a+b-4)\), this gives (2).
Here \(m>2\), since \(a\ge3p\ge9\) and \(4\mid ab\).
The same equality case is detected by a nonzero map \(J/KJ\to T\).
Indeed for \(w>0\) neither line of the ribbon filtration of
\(\mathcal L^{-1}|_E\) has any sections.

The local generation requirement can itself be read on \(E\).
Once \(J\) is stable, \((J/KJ)(b)\) must be invertible over
\(\mathcal A/K\). This suffices by Nakayama and torsion-freeness of
rank one on \(S\). On a ribbon it means a rank-two bundle on \(C\)
on which a local generator of \(U\) acts with rank one on every fiber.
A basis is then a cyclic vector and its image. The underlying bundle
alone does not specify this action.

**Coverage.** Given any sole-support pair \(F,G\), a general
\[
                     X=V(G^N+DF^\ell),\qquad \ell\ge3
\]
retains \(F\) as mate. Take \(N\) so large that
\(a=N\deg G>\ell\deg F\) and \(N\operatorname{ord}_C G>
\ell\operatorname{ord}_C F\). The order of \(X\) is then
\(\ell\operatorname{ord}_C F\). Off \(F=0\) the linear system
spanned by \(G^N\) and the multiples of \(F^\ell\) projects to a
positive Veronese embedding via those multiples. Its image has
dimension three and the base set is \(C\). Bertini gives an integral
general member, smooth off \(C\), with the coefficient of \(G^N\)
normalized to one. The new pair has ideal \((F,G^N)\). Thus the
genus equality problem for these invertible predecessors covers
unrestricted existence, at the cost of allowing changes to both the
surface and the thickening.

## Limitations

The relative quotient \(J/KJ\) is a bundle of rank two here. The
[ambient equation module](../arguments/normal-geometry/penultimate_equation_bundle.md)
can have rank three. Also the generic branch orders alone need not
specify \(J\), or ensure its local generation at the exceptional
points. Formula (1) explains what to compare once such an embedded
ideal has been found. It gives no assertion that a candidate satisfying
these conditions exists.

## Review

Independent reconstruction checked the partial normalization,
conductor and trace pairings, duality on the possibly non-Gorenstein
surface, the Euler identity, Hodge argument and exact descent on the
double curve. The order-three consequence was checked separately
including the sign of the genus difference and the general surface
construction. It still requires local generation over the algebra.
