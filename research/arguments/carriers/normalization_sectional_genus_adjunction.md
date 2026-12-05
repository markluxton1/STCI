# Normalization adjunction and sectional-genus reductions

**Reviewed numerical adjunction identity (R-0133) and scoped low-genus reductions; the new two-blowup model is not a marked Cartier-index classification.** Sole smooth support and a generically regular integral carrier. The general formula uses numerical canonical pullback, not Q-Gorensteinness. The genus-one, two and three sextic reductions are specializations of the adjunction mechanism.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

## Sectional genus of a nonnormal member: an adjunction test on its normalization

Let \(S\) be an integral degree-\(a\) hypersurface in
\(\mathbf P^3\), generically regular along the fixed smooth
rational quartic \(C\), with an actual mate of sole support
\(C\). Let \(X\to S\) be its finite normalization, \(H\) the
pulled-back hyperplane class, and \(g\) the genus of a general
hyperplane section on \(X\). The pullback of the mate has
no extra inverse curves and no isolated points in its
support (it is a Cartier divisor on a normal surface).
The reduced inverse curve maps finitely and birationally
onto the smooth \(C\), so it is isomorphic to \(C\). Denote
it again by \(C\). In particular, over every point of \(C\)
there is exactly one normalization preimage. A nonnormal
member therefore cannot use a generically split local
model with two distinct normalization preimages at a
marked point.

Write \(B\) for the divisorial conductor on \(X\).
By finite duality for the normalization of the Gorenstein
hypersurface,
\(K_X=(a-4)H-B\) as Weil classes. The general hyperplane
avoids the singularities of \(X\), and adjunction gives
\[
                B\cdot H=a(a-3)+2-2g .
\]
The actual pullback relation \(mC\sim bH\), with
\(4m=ab\), gives \(C^2=16/a\) and \(C\equiv4H/a\).

Let \(\pi:Y\to X\) be the minimal resolution, \(C'\) the
strict mark, \(\Delta=C^2-(C')^2\), and
\(K_{\rm rel}=K_Y-\pi^*K_X\), using
[Mumford's numerical pullback for Weil divisors](https://msp.org/pjm/2023/324-1/pjm-v324-n1-p03-s.pdf#page=26)
if necessary. The exceptional intersection matrix is
negative definite, so \(\Delta\ge0\), strictly positive
if \(C'\) meets the exceptional set. Also \(K_{\rm rel}\)
has nonpositive coefficients: \(K_Y\cdot E_i\ge0\)
for each exceptional component on a minimal resolution
by adjunction, and the inverse exceptional matrix has
nonpositive entries. This sign requires no
\(\mathbf Q\)-Gorenstein assumption on \(X\).
Since \(C'\cong C\) is rational, smooth-curve adjunction
on \(Y\) gives the exact equality
\[
 \boxed{\quad \Delta-K_{\rm rel}\cdot C'
       =\frac{8(g+1)}{a}-2\ .\quad}
\]
In particular \(g\ge a/4-1\), with strict inequality
when the mark hits a singularity of the normalization.
Thus **no generically regular nonnormal carrier of
degree at least five and normalized sectional genus
zero can occur**. This applies beyond the sextic
rank-85 sector and is independent of local Milnor
bounds, including when the original nonnormal
surface has singular curves.

The same identity is not quartic-specific. For sole smooth support
of degree \(d\) and genus \(g_C\), kept generically regular on the
carrier, replace its right side by
\[
                 \frac{d(d-2+2g)}{a}-d-2g_C+2 .
\]
For the general support the actual relation is \(mC\sim bH\), with \(md=ab\) by intersecting with \(H\). This gives \(C^2=d^2/a\), \(C\equiv dH/a\),
and adjunction on its strict transform. For the rational quartic,
integrality of \((C')^2\) strengthens the lower bound on the
sectional genus to \(8g\ge2a+8-a\lfloor16/a\rfloor\)
when \(16/a\) is not integral, since then
\(\Delta\ge 16/a-\lfloor16/a\rfloor\).

### Normalized sectional genus one for a sextic

For a nonnormal member of a hypothetical sole-supported
\((6,6)\) pencil, if \(g=1\) the right side is \(2/3\).
Since \(C^2=8/3\), the square gap \(\Delta\) lies in
\(2/3+\mathbf Z\); nonnegativity makes \(\Delta=2/3\)
and gives \(K_{\rm rel}\cdot C'=0\). On each connected
exceptional block met by \(C'\), the inverse matrix has
strictly negative entries. Hence \(K_Y\cdot E_i=0\)
there for every component, so these blocks are configurations
of smooth rational \((-2)\)-curves and are Du Val.
The index of \(C\) at all such points divides nine.
In the marked ADE list the smallest possible correction
is \(2/3\), attained only by a single marked \(A_2^1\)
(type \(A_{r-1}^c\) contributes \(c(r-c)/r\); the only
other odd-index type is \(E_6\), of larger correction).
Thus there is exactly one singular point of \(X\) on the
mark and \(3C\) is Cartier on \(X\).

Moreover \(Y\) is rational. Its canonical divisor has
negative intersection with the nef pullback of \(H\)
(since \(K_X\cdot H=-6\)), so all positive plurigenera
vanish. An Albanese map would contract the rational
\(C'\), which has square two. The pullback of an
ample class under a nonconstant Albanese map is a
nonzero nef class orthogonal to \(C'\), contrary to the
Hodge index theorem. Thus \(q(Y)=0\) and Castelnuovo's
criterion applies. The Picard group of \(X\) injects
into the torsion-free Picard group of \(Y\).
Since \(9C\sim6H\), this forces \(3C\sim2H\) on \(X\).

Consequently an upstairs section \(e\) of \(2H\)
cutting \(3C\) has \(e^3\) descending (up to scalar)
to the actual sextic mate. The
[single-power conductor argument](conductor_descent_algebra.md#3-reduced-generic-phases-and-the-unibranch-bound)
shows that at least one off-marked conductor point must
have a primitive cube-root ratio of geometric residues:
otherwise the ratio exponents are all one, the local
principal-unit test puts \(e\) downstairs, and \(S_2\)
extends it. A downstairs section of \(2H\) lifts to
an actual quadric, contrary to the established low-degree
carrier exclusion. In particular, the genus-one escape
cannot consist solely of conductor components having
one normalized branch of residue degree at most two
at their generic points. This does not classify the
allowed conductor or exclude genus at least two.


In fact the genus-one normalization is a degree-six Du Val
del Pezzo surface with \(H\sim-K_X\). On the rational
resolution \(Y\), use
\[
 0\longrightarrow \mathcal O_Y(K_Y)
  \longrightarrow \mathcal O_Y(K_Y+\pi^*H)
  \longrightarrow \mathcal O_{D}(K_D)\longrightarrow 0
\]
for a smooth general genus-one hyperplane section \(D\).
Since \(p_g(Y)=q(Y)=0\), the nonzero constant on \(D\)
lifts to the unique adjoint section. Its effective
divisor misses a general hyperplane (its restriction
there is nowhere zero), so it is exceptional.
Pushing it forward gives \(K_X+H\sim0\). Its exceptional
divisor is then the relative canonical divisor up to
linear equivalence; the coefficients are identified
numerically by the invertible exceptional intersection
matrix. Minimal-resolution discrepancies are
nonpositive, while the divisor is effective, so
it is zero. Thus all singularities of \(X\), not just
the on-mark \(A_2\), are Du Val. The special fiber in
this genus-one lane must be a linear image of an
anticanonically polarized degree-six Du Val del Pezzo
surface together with the actual conductor descent
above. This makes the lane a concrete projection and
gluing problem rather than arbitrary nonnormal sextics.

### Sectional genus two leads to an adjoint conic pencil

Let a nonnormal sextic pencil member have normalized sectional
genus two. Keep \(L=\pi^*H\) on the minimal resolution \(Y\)
and \(C'\) for the strict mark. Normalization adjunction gives
\(\Delta-K_{\rm rel}\cdot C'=2\), so
\((C')^2\) is either one or two. Also \(K_Y\cdot L=-4\),
by hyperplane adjunction. Thus all plurigenera vanish,
and the Albanese map would contract the rational \(C'\) of
positive square, which is impossible by the Hodge index
theorem. As in the genus-one argument, \(Y\) is rational.

A smooth general hyperplane section has genus two. Its
canonical pencil lifts by adjunction, since \(p_g(Y)=q(Y)=0\),
to the complete pencil \(|K_Y+L|\). Write \(P+Z\) for its
moving and fixed parts. Restriction to a general hyperplane
is the basepoint-free canonical pencil of that section,
so \(L\cdot Z=0,\ L\cdot P=2\); \(Z\) is exceptional
for \(\pi\). Two different members of the moving pencil
have no common curve and give \(P^2\ge0\), whereas Hodge
index gives \(P^2\le4/6<1\). Thus \(P^2=0\) and the
moving pencil has no base points. Its fibers are connected:
otherwise its Stein factor has rational base, since \(Y\)
is rational, and \(P\) is pulled back from a line bundle
of degree at least two on that rational base. This would
give at least three sections, contrary to \(h^0(P)=2\).

The general fiber maps birationally to its image under
the composite \(Y\to X\to S\), as it meets the open set
where that map is an isomorphism. Its \(L\)-degree is two,
so its image is a smooth plane conic and the fiber is
rational. By adjunction \(K_Y\cdot P=-2\), whence
\(P\cdot Z=0\) and \(K_Y\cdot Z=Z^2\). On a minimal
resolution the left side is nonnegative for effective
exceptional \(Z\). Negative definiteness now gives
\(Z=0\). In particular
\[
       P=K_Y+L,\qquad K_Y^2=2,\qquad
       P\cdot C'=2-(C')^2 .
\]
Since \(C'\) has positive square it cannot be contained
in a fiber. Consequently it is a section of this conic
pencil, \((C')^2=1\), \(\Delta=5/3\), and
\[
                     -K_{\rm rel}\cdot C'=\tfrac13 .
\]
Thus unlike the genus-one del Pezzo lane, genus two
requires a **noncanonical point on the normalized mark**.
This is a conclusion about the normalization, not about
the already nonnormal original fiber.

There is further structure without classifying the conic
bundles. An exceptional curve horizontal for \(P\)
has \(P\)-degree one, and at most one such curve lies
over a given point of \(X\): otherwise a general conic
fiber, mapping isomorphically to a smooth plane conic,
would identify two points. A horizontal exceptional curve
is therefore a rational section, with \(K_Y\cdot E=1\)
and \(E^2=-3\). The other exceptional curves have
\(K_Y\cdot E=0\) and are vertical \((-2)\)-curves.
The images of distinct horizontal exceptional sections in the
original \(\mathbf P^3\) are distinct, since their points on a
general fiber have distinct images under its conic embedding.
All image conics pass through these vertices. Three noncollinear
vertices would force all the conics into their plane, and three
collinear vertices would violate the line–conic intersection bound.
Thus there are at most two vertices. Writing the numerical
pullback of the mark as \(C'+Z_C\), the total coefficient
of \(Z_C\) on these horizontal exceptional curves is
\[
             Z_C\cdot P=\tfrac23 L\cdot P-1=\tfrac13 .
\]
The normalized local indices divide nine, so the positive
horizontal coefficients are either one \(1/3\), or
\(1/9\) and \(2/9\) at two points. This reduces the
genus-two lane to a conic family with a section, and
explicitly localizes the noncanonical behavior. It
does not yet decide which divisors descend through
the actual conductor.

## Sectional genus three: rationality and the possible adjoint maps

A nonnormal sextic member of normalized sectional genus
three still has a rational minimal resolution. Indeed
\(K_Y\cdot L=-2\), so the Kodaira dimension is negative,
and the normalization adjunction identity gives
\[
       \Delta-K_{\rm rel}\cdot C'=\tfrac{10}{3},
       \qquad (C')^2\in\{0,1,2\}.
\]
If \(q(Y)>0\), the negative Kodaira dimension would make
\(Y\) ruled over a positive-genus curve. Its ruling contracts
the rational \(C'\), forcing \((C')^2=0\).
A contracted irreducible curve of square zero on this
fibration is the entire support of its fiber: it meets
the fiber with number zero, so cannot meet any other
component, and fibers are connected. Therefore every
exceptional component meeting \(C'\) is horizontal for
this ruling. Such an exceptional curve has arithmetic
genus at least one. Writing its square as \(-n_i\),
one has \(K_Y\cdot E_i\ge n_i\).
The diagonal entry of the inverse positive exceptional
matrix at that component is at least \(1/n_i\),
so any such intersection contributes at least one to
\(-K_{\rm rel}\cdot C'\). There must be an intersection
with the exceptional set since \(C^2=8/3\) is fractional.
But \((C')^2=0\) gives \(\Delta=8/3\) and requires
\(-K_{\rm rel}\cdot C'=2/3\). This contradiction
rules out irregularity, hence \(Y\) is rational.

The complete adjoint system \(|K_Y+L|\) now has three
sections and restricts to the canonical system on a
smooth genus-three hyperplane section. Write its moving
and fixed parts as \(P+Z\); then \(L\cdot P=4\),
\(L\cdot Z=0\), and \(Z\) is exceptional.
Hodge index gives \(0\le P^2\le 16/6\).
The following are the remaining geometric possibilities.

- If the adjoint map is composed with a pencil, its
  connected base is rational and the moving class is
  twice the fiber class. This pencil cannot have a
  base point on \(Y\): that would give multiplicity
  at least two for \(P\) and \(P^2\ge4\).
  The fiber has \(L\)-degree two, so embeds as a
  rational conic as before. Intersecting with the
  fiber gives \(Z\cdot\text{fiber}=0\), and then
  negativity gives \(Z=0\). Consequently
  \(K_Y^2=-2\) and \(C'\) is a section of the conic
  pencil with square zero (its fiber intersection
  is \((2-(C')^2)/2\)).
- If the map is generically finite, it is basepoint
  free. The only possibility with a base point would
  be \(P^2=2\) with one simple blowup leaving square
  one and a birational map to the adjoint plane.
  On that blowup the canonical intersection with
  the moving line class would have to be \(-3\).
  Instead it is \(K_Y\cdot P+1=-1+P\cdot Z\),
  a contradiction. Thus \(P^2\) is the degree of
  the adjoint map.
- For degree one, its general adjoint line is
  rational and \(K_Y\cdot P=-3\). This gives
  \(P\cdot Z=0\) and then \(Z=0\) as above.
  Hence \(K_Y^2=-1\). In the plane marking supplied
  by this map, \(L=4P-\sum_{i=1}^{10}e_i\):
  the hyperplane sections are quartics through ten
  blowup points counted successively. The mark
  maps to a line with square one on \(Y\), or to
  a conic with square zero, since it has
  \(P\)-degree \(2-(C')^2=1\) or \(2\).
- For degree two, the Stein factor is a normal double plane.
  The fixed part vanishes by the argument below.

### The genus-three adjoint double plane

Here \(P^2=2\). If \(Z\ne0\), set \(t=-Z^2\), a positive
integer by negative definiteness on the exceptional curves.
Minimality of the resolution gives \(K_Y\cdot Z\ge0\), so
\(P\cdot Z\ge t\) from \(K_Y=P+Z-L\). The projection
\(P-\frac23L\) to \(L^\perp\) has square \(-2/3\).
Hodge index gives \((P\cdot Z)^2\le 2t/3\), contradicting
\(t^2\le(P\cdot Z)^2\). Thus \(Z=0\), and a general
adjoint curve has genus one by adjunction.

The Stein factor \(T\to\mathbf P^2\) is finite flat of degree
two since \(T\) is a normal surface and the base is smooth.
A general line avoids the images of contracted curves, so
its double cover is the general adjoint curve. Riemann–Hurwitz
gives a quartic branch divisor. Factor \(Y\to T\) through the
minimal resolution \(b:Y\to Y_0\to T\) and write \(P=b^*P_0\).
The pushforward \(L_0=P_0-K_{Y_0}\) is nef. For each exceptional
curve \(E\) on \(Y_0\), \(P_0\cdot E=0\) and minimality gives
\(K_{Y_0}\cdot E\ge0\). Nefness of \(L_0\) therefore forces
\(K_{Y_0}\cdot E=0\). These are rational \((-2)\)-curves, so \(T\)
is Du Val. The quartic double-cover canonical formula gives
\(K_{Y_0}=-P_0\), making \(Y_0\) weak del Pezzo of degree two.

In the total-transform basis of \(b\), the identity \(L=P-K_Y\)
gives \(L=2P-\sum e_i\). Hence \(6=L^2=8-\#\{e_i\}\), so \(Y\)
is obtained by two point blowups. This agrees with the plane
model for the complete polarization in [Ciliberto, Dedieu and Mendes
Lopes, Proposition 5.6 and Theorem 10.4(b)](https://arxiv.org/pdf/2503.22299).
The complete \(|L|\) image is a linearly normal sextic, with the
same minimal resolution since its projection to the original
carrier is birational and \(|L|\) contracts the same curves.
The two blowups describe the geometry relevant to the normalized
mark. Its Cartier index and descent through the original
conductor remain open. This global adjoint model is independent
of the local double-plane calculation for the degree-nine gcd.

The [general sectional-genus correction R-0133](../../results/normalized_sectional_genus_adjunction.md) is independent of the sextic pencil. The [anticanonical residual-support account](anticanonical_residual_inverse_geometry.md) develops the genus-one case. The [conic-bundle index account](sextic_conic_bundle_marked_indices.md) and [adjoint-plane index account](sextic_adjoint_plane_marked_indices.md) retain the conditional genus-two and genus-three case analyses. The [ramification divisibility](sextic_normalization_ramification_indices.md) connects the local Cartier index to the original pencil.

The relevant existing general theory is [Fujita, Sectional Genus and Adjoint Bundles](https://www.cambridge.org/core/books/abs/classification-theory-of-polarized-varieties/sectional-genus-and-adjoint-bundles/4F8C1E6402D207B04FD57008BAA0BFE8). The transferred arguments additionally retain the marked divisor and its actual polarization, not just the abstract adjoint classification.
