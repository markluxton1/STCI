---
id: STCI-R-0214
type: result
title: How high-order changes of surface alter the corrected branch intersections
scope: "#scope"
statement: "#statement"
proofs:
  - name: a common embedded resolution and a plane intersection matrix
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0212]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# How high-order changes of surface alter the corrected branch intersections

When a high term changes a surface equation, which information in
that term matters? For a fixed first surface and a general multiplier,
there is an exact answer. The orders of the term on the **old**
branches determine the whole corrected intersection matrix on the
**new** surface. The coefficient of the change is calculated from
the contacts of the branches of a single transverse plane curve.
Thus even separating several branches over the same normal direction
can leave the best possible pencil bound unchanged.

## Scope

Over an algebraically closed field of characteristic zero take
\(X_0=V(F)\) integral of degree \(k\) through the fixed smooth quartic
\(C=[s^4:s^3t:st^3:t^4]\), normal off \(C\). Take \(a>k\) and
\[
 J\in H^0(\mathcal I_C^s(a)),\qquad J|_{X_0}\ne0,\qquad
 X'=V(DF+J),\qquad\deg D=a-k .
\]
Require \(s\) sufficiently large for **the fixed \(F\)** as specified
in the proof. Choose \(D\) general after \(J\).

Use [R-0200](branch_leading_coefficients.md#scope) on each surface.
The curves \(\Gamma_i\) over \(C\) on the normalization of \(X_0\)
have covering degrees \(f_i\), with \(e_i=v_i(\mathcal I_C)\).
Write \(B_0=(M_i\cdot M_l)\) for the matrix of their numerical
pullbacks and \(L_0=16ff^{\mathsf T}/k-B_0\). Define \(B',L'\)
similarly using degree \(a\).

Take a general transverse slice through a general point of \(C\).
Its reduced plane curve on \(X_0\) has one local branch \(\alpha\)
for each geometric sheet of the covers. Let \(U\) repeat each entry
of a vector \(x\) on those sheets, so \((Ux)_\alpha=x_i\) when
\(\alpha\) belongs to \(\Gamma_i\). Put
\[
 j_i=v_i(J|_{X_0}),\qquad m=f^{\mathsf T}j,\qquad
 \Delta=ka-4m .
\]
Here \(m\) is the generic length of the intersection along \(C\),
and \(\Delta\) the residual degree. Let \(Q\) be the Laplacian of
the pairwise plane intersection multiplicities. Its off-diagonal
entries are minus these multiplicities, and its rows sum to zero.
Write
\[
                        W=\operatorname{diag}(Uj)-Q .
\]

## Statement

The new surface is integral and normal off \(C\), with the same
branch covers on smooth models and the same \(e_i\). Then \(W\) is
positive definite and
\[
               \boxed{ B'=B_0-4(a-k)U^{\mathsf T}W^{-1}U . }      \tag{1}
\]
The change is a sum of contributions at the simple zeros of \(D|_C\).
In particular the corrected residual contacts of \(F\) on \(X'\)
equal those of \(J\) on \(X_0\), separately on each branch.

For \(M=f^{\mathsf T}x\) this gives
\[
 \begin{aligned}
 x^{\mathsf T}L'x=x^{\mathsf T}L_0x+4(a-k)\left[
  (Ux-(M/m)Uj)^{\mathsf T}W^{-1}(Ux-(M/m)Uj)
                         +\frac{M^2\Delta}{kam}\right].          \tag{2}
 \end{aligned}
\]
A positive residual makes \(L'\) positive definite. At zero residual
the only null direction is \(j\) and \(F\) is a mate. For any rational
\(M\ge\sum f_i e_i\) the [fixed total minimum](optimizing_the_socle.md#varying-the-total-weight)
therefore satisfies
\[
              \Psi_M(X')\ \ge\ \frac{4(a-k)M\Delta}{kam}.          \tag{3}
\]
In particular for \(J=G^N\), \(\deg G=d\), put \(m_0=m/N\),
\(\Delta_0=\Delta/N\). Then \(\Psi_{m_0}(X')\ge
4(1-k/a)\Delta_0/k\), independent of the distribution of the old
attachments. Compare the [marked attachment calculation](contact_under_surface_replacement.md),
which also retains their schemes.

## Proof

### Resolve the old equation once

Near \(C\), blow up \(C\) and take an
[embedded log resolution](https://web.math.princeton.edu/~kollar/book/chap3.pdf#page=37)
of the strict surface together with the exceptional divisor, by smooth
blowups over \(C\). This is possible since the singularities of \(X_0\)
off \(C\) are isolated and can be omitted. On the resulting smooth
threefold let \(S\) be the strict surface and \(E_\ell\) the exceptional
divisors. The union has simple normal crossings. Write
\[
 \operatorname{div} F=S+\sum b_\ell E_\ell,\qquad
 \mathcal I_C\mathcal O=\mathcal O(-\sum d_\ell E_\ell).
\]
All \(d_\ell>0\). It suffices to have \(sd_\ell\ge b_\ell+2\)
for every \(\ell\). Local calculations on the surfaces can be completed
to projective resolutions away from these fibers. All curves under
comparison are proper over the projective curve \(C\).

After removing the same exceptional factors as for \(F\), the new
equation is
\[
                         D u+h=0
\]
where \(u=0\) cuts out \(S\) and \(h\) vanishes to order at least
two along every \(E_\ell\). It has no exceptional component for general
\(D\). Where \(D\) is a unit over \(C\), this surface is smooth near
the inverse curve and cuts out on each \(E_\ell\) the same divisor
as \(S\). This identifies the horizontal curves \(\gamma_i\) over
\(C\) and hence their normalized covers and orders \(e_i\). Old
curves contracted over special points of \(C\) have unchanged
intersections and self-intersections. Indeed the same exceptional
divisor restricts to the same reduced union of curves near each,
with the same line bundle and transverse crossings. Intersecting it
with a contracted component recovers that component's square.

The general new surface is integral by Bertini, since off \(F\) the
linear system spanned by \(J\) and all \(DF\) projects to the Veronese
map of degree \(a-k\). It is smooth off the base set there. On the
residual components \(F\) is smooth generically and \(D\,dF+dJ\)
is nonzero generically for general \(D\). Thus \(X'\) is normal off
\(C\) by the hypersurface depth condition.

### What one simple zero introduces

After removing finitely many points of \(C\), the blowups above are
successive point blowups in transverse planes, with constant incidence
and multiplicities after locally separating the sheets. Indeed discard
the vertical centers and the branch values of the remaining centers
and strata. The horizontal centers are then étale over the curve,
so taking transverse slices commutes with the blowups. The strict
branches meet the exceptional curves transversely at disjoint smooth
points of the exceptional locus. Use a general \(D\) so all its
zeros on \(C\) are simple and in this open. Also avoid the zeros
of the first nonzero coefficients of \(J|_{X_0}\) there.

At one such zero write \(P_\ell\) for the plane exceptional curves,
using individual components in this fiber. Write \(-K\) for their
intersection matrix in the resolved plane. For branch \(\alpha\)
let the column \(V_\alpha\) of \(V\) select the component it meets.
Put \(c_\alpha=b_\ell\) on this component. At the meeting point
there are parameters \(D,u,w\) with \(w=0\) cutting that exceptional
divisor. Put \(r_\alpha=(Uj)_\alpha-c_\alpha\ge2\). Modulo \(u\),
\(h\) is \(w^{r_\alpha}\) times a unit. Lifting the unit gives
\(h=v w^{r_\alpha}+u h_1\) with \(w^2\mid h_1\). Taking
\(t=(D+h_1)/v\) gives the exact local equation
\[
                              tu+w^{r_\alpha}=0 .                \tag{4}
\]
Elsewhere on the plane exceptional tree \(u\) is a unit and the
new strict surface is smooth, with unchanged crossings in the tree.

The resolution of (4) inserts a chain of \(r_\alpha-1\) curves
of square \(-2\) between \(P_\ell\) and \(\gamma_i\).
The divisor of \(w\) has multiplicity one throughout. Indeed view
\(t=-w^{r_\alpha}/u\) as the finite-coordinate chart of the graph
of this rational function on the \((u,w)\)-plane. Blow up successively
along \(u=0\), replacing \(u=w u_1\) and continuing until the exponent
is zero. The other chart at each step resolves that end, with
\(w=u w_1\) and \(t=-u^{r_\alpha-1}w_1^{r_\alpha}\) at the first
step. The last exceptional maps along the horizontal curve, while
all earlier ones map to the origin and each was blown up once more.
This also follows the [plane construction of de Jong and van Straten](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/DvS-Publikationen/Deformation%20theory%20of%20sandwiched%20singularities%20-%201998.pdf#page=6).

On this resolution \(P_\ell^2\) is its old plane square less one
for each branch attached to it. Indeed the ambient \(E_\ell\) has
degree the old plane square on \(P_\ell\). Its surface restriction
now includes \(P_\ell\) and one adjacent chain end per attachment,
each with multiplicity one. If several plane components belong to
one global \(E_\ell\), they are disjoint in this general fiber.
Likewise the strict square of \(\gamma_i\) decreases by one per
sheet in this fiber. Intersect the same ambient \(E_\ell\) containing
\(\gamma_i\) with that unchanged curve. Its restriction previously
had the horizontal component and now also has the other chain end
meeting it once. All intersections over the complement of these
fibers are unchanged.

### Eliminating the contracted curves

For the local change in the intersection form we have therefore
exactly the plane configuration obtained by adding \(r_\alpha\)
free blowups along each branch. Count its last exceptional of square
\(-1\) as the **change** in the horizontal square. All other vertices
are contracted. Numerical pullback eliminates them by orthogonality.
Equivalently the correction is the Schur complement on the last
vertices. The negative of the full plane matrix is positive definite,
so the change is minus the inverse of the last principal block of
its inverse.

That block is
\[
           \operatorname{diag}(r_\alpha)+V^{\mathsf T}K^{-1}V.   \tag{5}
\]
Indeed use the dual basis for the negative intersection pairing.
At a free blowup the new dual vector at the new end is the total
pullback of the preceding dual vector plus the new exceptional.
The summands are orthogonal and the latter has norm one for the
negative pairing. The old dual vectors just pull back. Iteration
gives (5).

The exceptional multiplicities of \(F\) in the plane form
\(K^{-1}V\mathbf 1\), by orthogonality of the whole pullback.
Thus the row sums of \(V^{\mathsf T}K^{-1}V\) are \(c_\alpha\).
Its off-diagonal entries are the pairwise branch contacts, by the
same pullback computation for one plane branch intersected with
another disjoint strict branch. Consequently (5) equals \(W\).
Summing the changes over sheets by \(U\) and over the \(4(a-k)\)
zeros gives (1).

Finally \(W\mathbf 1=Uj\), so \(W^{-1}Uj=\mathbf 1\).
This gives \(B'j=B_0j-4(a-k)f\). At a generic branch the unit
\(D\) permits solving \(Du+h=0\). The coefficient of \(u\) after
splitting off \(h|_{u=0}\) is still a unit. Thus \(u\) acquires
order \(r_\alpha\), and \(F\) has order \(c_\alpha+r_\alpha=j_i\)
on \(X'\). Consequently \(4kf-B'j=4af-B_0j\), which is exactly
the [corrected residual comparison](../arguments/carriers/branch_residual_comparison.md#one-residual-is-enough).

The vector \(Ux-(M/m)Uj\) is orthogonal to \(Uj\) in this inverse
pairing. Substitute (1) in the definition of \(L'\) to get (2).
For \(\Delta=0\) the cut by \(J\) on \(X_0\) gives \(L_0j=0\).
For any admitted positive vector,
\(\max_i(L'x)_i/f_i\ge x^{\mathsf T}L'x/M\). This proves (3).

## Limitations

The threshold depends on the embedded resolution of \(F\), and
the generality of \(D\) is relative to \(J\). If the leading term
of \(J\) vanishes over a zero of \(D\), the unit in (4) can be lost.
Collisions with old special fibers are also outside this calculation.
The [critical value at a collision](special_multipliers_and_residual_contact.md)
treats the first of these exceptions at simple zeros on the good open.
When all the hypotheses of (1) hold, changing the higher coefficients while
preserving \(j\) can affect particular cuts or pencils but cannot
change the optimum for a fixed total. The residual term in (2)
uses the old pair. It cannot decide whether that pair had sole support.

## Review

Independent reconstruction checked the common resolution, spreading
out the plane blowups, the strict squares on both surfaces, the two
ends of each inserted chain and the inverse matrix calculation over
all geometric sheets. The positive lower bound requires the displayed
normalization of the total weight. Genericity is relative to the
old residual.
