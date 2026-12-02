# Residual quadric sections and the first missing coefficient

There is a fixed surface on which the weighted residual curves of the
quadric arrangement form an **effective Cartier subscheme exactly when
\(M_1=0\)**. It is a finite partial normalization of the familiar quartic
carrier, obtained by filling its second and fifth semigroup gaps while
retaining the first. This gives a geometric characterization for every
translated cycle. It does not yet prove that an arbitrary actual CI
forces the condition.

**Prior work.** The [fixed-carrier theorem](fixed_carrier_chow_arrangements.md#exact-realization-by-a-mate-on-x)
owns full coefficient descent, the [marked boundary modulus](spectral_boundary_modulus.md)
owns the first-jet invariant, and the [spectral cusp](marked_chow_endpoint_incidence.md#opposite-image-and-the-spectral-cusp)
already realizes the missing first coefficient on a cuspidal curve.
The [common-cone comparison](../curve/quartic_cones_and_ruled_models.md#5-a-genuine-common-cone-with-the-projection-construction)
also records the projected curve \([s^4:s^3t:s^2t^2:t^4]\).
The additions here are the intermediate surface over the actual quartic,
its residual-quadric effective Cartier criterion, and the explicit finite
correspondence from the actual CI. The two-equation restriction problem
is already treated in [fixed-surface lifts](fixed_surface_restriction_lifts.md);
the comparison below retains that boundary rather than repeating it as
a new forcing result.

**Independent review (November 30, 2026).** Reconstructed the intermediate
surface, its finite birational projection, the effective Cartier criterion
including multiplicities and units, and the boundary-factor calculation.
The written review also checked the finite graph with its generic lengths,
the actual CI example, and the scope of the fixed-carrier normal layers.
The word *effective* is essential on this nonnormal surface.

## Quadric sections on the fixed quartic

Work over an algebraically closed field \(k\) of characteristic zero. Write
\[
 X=V(\kappa),\quad \kappa=x^4-z^3w,\qquad
 \nu:\mathbf P(1,1,4)\longrightarrow X,\quad
 [s:t:Y]\longmapsto[s^4:s^3t:Y:t^4],\quad h=st^3.
\]
An arbitrary arrangement has homogeneous Chow factors
\([w_i:u_i:v_i]\), all coordinates nonzero, and spectral form
\[
 \mathcal H(A,B)=\prod_i(v_iA-u_iB)^{n_i}
   =\sum_{j=0}^m h_jA^{m-j}B^j,\qquad m=\sum_i n_i.
\]
Here \(h_0\ne0\), and \(M_1=-h_1/h_0\). The original curves need
not all lie on \(X\). Their quadrics do select curves on \(X\):
\[
 \nu^*(vxy-uzw)=s^3t(vY-uh),\qquad
 \nu^*\mathcal H(xy,zw)=(s^3t)^m E,
 \quad E=\prod_i(v_iY-u_i h)^{n_i}.                  \tag{C1}
\]
Thus the fixed part upstairs is \(3mV(s)+mV(t)\), and the residual
curves are \(Y=(u_i/v_i)h\), with their full cycle multiplicities.
We call these the *spectral representatives*: one curve on \(X\) for
each used quadric, even when the original quartic lies elsewhere on it.
This construction uses the positions of the quadrics, not a choice of
an equation pair realizing the arrangement.

## A surface that retains exactly the first gap

Introduce the finite intermediate model
\[
 X^\dagger=\operatorname{Proj}k[s^4,s^3t,s^2t^2,t^4,Y]
 \subset\mathbf P^4_{[z:x:b:w:Y]}.
\]
Its equations and map to \(X\) are
\[
 \boxed{x^2=zb,\qquad b^2=zw,}\qquad
 \rho:[z:x:b:w:Y]\longmapsto[z:x:Y:w].               \tag{C2}
\]
The two equations form a prime complete intersection: after inverting
\(z\) the ring is a domain, while the locus \(z=0\) has smaller
dimension; unmixedness excludes another component or embedded part.
The projection center misses the surface. The relation \(b^2=zw\)
makes \(\rho\) finite, and \(b=x^2/z\) makes it birational.

On \(w=1\), its normalization chart is
\[
 k[s^2,s^3,Y]\subset k[s,Y],
\]
whereas the original quartic has ring \(k[s^3,s^4,Y]\).
The intermediate surface therefore has only the missing positive
\(s\)-order one. Globally, all powers of \(h\) except \(h\) itself
belong to its image ring, because
\[
                  h^2=bw,\qquad h^3=xw^2.           \tag{C3}
\]

Let \(D^\dagger\) be the pure scheme closure of the divisor \(E=0\)
from the open set off the conductor. This specifies the weighted
spectral representatives and excludes embedded additions at the cusp.
Then
\[
 \boxed{D^\dagger\text{ is an effective Cartier subscheme of }X^\dagger
          \quad\Longleftrightarrow\quad h_1=0.}      \tag{C4}
\]
Here effective Cartier means locally cut out by one **regular**
nonzerodivisor, not merely represented by a rational section with a
positive associated cycle.

If \(h_1=0\), (C3) shows that
\(E=\sum h_jY^{m-j}h^j\) descends to a global section of
\(\mathcal O_{X^\dagger}(m)\). Its zero scheme is an effective
Cartier divisor with precisely the required generic multiplicities.
It agrees with the pure closure by unmixedness. It misses the vertex,
where the section is \(h_0Y^m\ne0\).

For necessity, complete at the cusp point \(s=Y=0\) on \(w=1\).
An effective Cartier equation with this pure cycle pulls back to
\(uE\), with \(u\in k[[s,Y]]^\times\): there is no additional
divisor in its normalization. Write
\(u=u_0(Y)+s u_1(Y)+O(s^2)\). The absent linear \(s\)-term in
\(k[[s^2,s^3,Y]]\) requires
\[
        u_1(Y)h_0Y^m+u_0(Y)h_1Y^{m-1}=0.
\]
Since \(u_0(0)\ne0\), this forces \(h_1=0\).
This also proves that first-order descent alone suffices here: in the
first normalization neighborhood \(s^2=0\), the residual ideal must
be the extension of \((Y^m)\) from \(k[Y]_{(Y)}\).
Indeed
\[
                   E=h_0Y^m+h_1Y^{m-1}s\pmod{s^2}. \tag{C5}
\]
Where \(Y\ne0\) on the normalization chart, divide \(E\) by \(h_0Y^m\).
The result is \(\prod_i(1-q_i s/Y)^{n_i}\). It is precisely the normalized
function from the [marked spectral cusp](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)
after substituting \(t=s/Y\) for the spectral parameter at infinity.
The two constructions detect the same missing linear coefficient.
Here (C5) tests regular Cartier descent at \(s=Y=0\), where the division
by \(Y^m\) is only a rational comparison. The theorem includes collisions
and unequal multiplicities. Its ring
calculation works in every characteristic, interpreting the weights
in the field. Characteristic zero is retained for the UM1 question.

The [genus and flat-limit calculation](spectral_carrier_genus_and_limits.md)
develops this carrier independently: all pure representatives are ACM
in \(\mathbf P^4\), while balance raises their arithmetic genus by
exactly one and makes them \((2,2,m)\) complete intersections.
A flat family crossing into balance acquires a length-one embedded
point at the cusp; pure closure does not commute with that limit.

### The spectral cusp as a curve of directions

The same intermediate surface gives a rational map to the spectral
cuspidal cubic \(E_{\mathrm{sp}}:Y_E^2 Z_E=X_E^3\). Its three global cubic
sections are
\[
 [Ybw:xw^2:Y^3]=[Yh^2:h^3:Y^3].
\]
On the normalization this is the cusp parametrization
\(P(q)=[q:1:q^3]\) with \(q=Y/h\). On the chart \(w=1\) at the
point \(s=Y=0\), the normalized arcs \(Y=q s\) approach the same point
with different constant images \(P(q)\), so the map cannot extend at
this point. On the blowup of the normalized chart at \((s,Y)=(0,0)\),
\([Y:s]\) is a morphism to the slope line, and its restriction to the
exceptional line gives the normalization map of \(E_{\mathrm{sp}}\).
Thus the spectral curve models a line of directions at the point of
the longitudinal cusp surface.

On the blowup chart with \(t=s/Y\), the normalized equation of the weighted
divisor is \(h_0Y^m\prod_i(1-q_i t)^{n_i}\). Dividing the exceptional
factor \(Y^m\) gives the spectral divisor on the exceptional line together
with its normalized first-neighborhood function at \(q=\infty\). This
division is regular in the blowup chart. Descent of the weighted divisor
on the original cusp surface still requires (C4). The construction gives
a map of directions and a comparison of functions, with \(s\) along the
curve and \(t=s/Y\) along the slope line.
Independent review checked the cubic sections, the two blowup charts
and the preservation of the weighted divisor on the exceptional line.

## Retaining both actual equations in the comparison

Now start with an arbitrary actual proper CI \(Z=V(F_a,G_b)\) whose
entire cycle is the translated arrangement. No quartic-generator
hypothesis is imposed. The rational map
\[
 \Phi^\dagger:[z:x:y:w]\dashrightarrow
 [z^4w:xz^3w:x^2z^2w:x^4w:x^4y]\in X^\dagger       \tag{C6}
\]
sends every original component
\([w_i s^4:w_i s^3t:u_i st^3:v_i t^4]\) to
\[
                  [s^4:s^3t:s^2t^2:t^4:(u_i/v_i)st^3].
\]
It has degree one on each component. The map factors through the
existing [complementary-axis joining graphs](chow_section_spectral_geometry.md#from-the-classical-chow-form-to-the-spectral-polynomial):
\(([z:x],[y:w])\), followed by a toric recompactification. It is
not a new independent quotient of the cycle coordinates.

Take the scheme closure \(W\) of its graph from the coordinate torus
in \(Z\times X^\dagger\). Both projections
\[
                         Z\longleftarrow W\xrightarrow{f}X^\dagger
\]
are finite. They are proper, and their reduced branches are the graphs
of the displayed maps of complete smooth quartics, hence have finite
fibers. Scheme closure retains the original generic Artinian algebras;
there are no associated components confined to the boundary.
Consequently \(f_*\mathcal O_W\) retains the cycle
\(\sum_i n_i[C^\dagger_{u_i/v_i}]\), adding weights when different
original curves have the same quadric. This is constructed from the
actual two-equation scheme, not a replacement realization.

The remaining implication is precisely whether those actual source
data force the pure residual scheme \(D^\dagger\) to be effective
Cartier at the cusp point. A locally free presentation of the pushed
module is not assumed or required as the target; it would be a stronger
method whose hypotheses would need their own proof.

The [actual cusp-order calculation](marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint)
identifies the graph ring as \(A[s^2,s^3]\), distinct from its
finite free enlargement \(A[s]\) over \(k[[s]]\). The target is
descent of its multiplication traces to \(k[[s^2,s^3]]\).
An actual power family with neither quartic as a generator proves
this descent despite a nonflat graph module: its nonflat directions
are nilpotent and do not contribute to the trace. An analogous
mechanism for arbitrary global equations has not been established.

Two direct attempts do not yet force this scalar condition:

1. The [actual spectral membership](chow_realization_moment_separation.md#11-the-two-extreme-mixed-coefficients-of-the-quadric-spectrum-equation)
   gives \(\mathcal H(xy,zw)=UF+VG\). Its restriction to \(X\)
   contains the fixed multiplier \((s^3t)^m\). Every coefficient
   of that product descends automatically, since
   \[
   (s^3t)^m(st^3)^j=(s^3t)^{m-j}(s^4t^4)^j\quad(0\le j\le m).
   \]
   Dividing by the fixed boundary factor as a *regular* section is
   exactly what is not justified. Ordinary rational division does not
   establish (C4).
2. Restricting the full Koszul resolution of \((F,G)\) to \(X\)
   keeps both equations, but has homology
   \(E_Z/\kappa E_Z\) and \(\operatorname{Ann}_{E_Z}(\kappa)(-4)\),
   with \(E_Z=S/(F,G)\). At a common generic Artinian block,
   multiplication by \(\kappa\) has equal kernel and cokernel
   dimensions. Its sequence is equivariant for spectral multiplication,
   so those spaces also have the same characteristic polynomial.
   Their virtual contributions cancel for every spectrum, not only a
   balanced one. Successive normal layers recover the multiplicities
   on components contained in this fixed carrier; on other components
   \(\kappa\) is generically a unit and the restriction layers vanish.
   The finite correspondence (C6) retains the whole arrangement.
   No first-coefficient descent has been deduced from these layers.
   This sharpens the interpretation of the existing
   [restricted-syzygy calculation](fixed_surface_restriction_lifts.md#relations-recover-the-first-annihilator),
   without replacing the unknown implication by a vanishing of a larger
   object.

## Why full descent to the original quartic would ask too much

The known reduced \((4,4)\) family already provides actual pairs whose
spectrum has a nonzero quadratic coefficient. For example,
\[
 F=x^4-z^2xy-z^3w,\qquad G=y^4-xyw^2-zw^3           \tag{C7}
\]
has the four spectral marks of
\[
 p(q)=q^4-q^2-2q-1=(q^2-q-1)(q^2+q+1).
\]
They are distinct and nonzero in characteristic zero. On the torus,
put \(C=[s^4:s^3t:u st^3:v t^4]\); the restrictions give
\(1-u-v=0\), \(u^4-v^2=0\), and \(q=u/v\), which yield this
polynomial and \(v=1/(q+1)\). On the coordinate boundary the pair
has only the two endpoints. Hence the proper pair has exactly these
four reduced quartics and no further cycle. This specializes the
[existing complete quartic spectral construction](chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44).

Its spectral representatives satisfy (C4), but their normalized product
has a nonzero \(Y^2s^2\)-term at the original \((3,4)\) cusp.
It cannot be a regular local Cartier equation there: after the linear
term forces the unit's first coefficient to vanish, removing that
quadratic term would require a coefficient proportional to \(Y^{-2}\).
Thus actual CIs do not force full effective Cartier descent to \(X\).
The intermediate surface isolates exactly the first condition needed
for UM1, without importing the higher fixed-carrier conditions.

This characterizes balance geometrically through the quadrics' residual
intersections with a fixed carrier model. The arbitrary-CI implication
to effective Cartierness on \(X^\dagger\) remains unproved; no converse,
classification of realizations, or flatness over a singular carrier
has been substituted for that scalar target.
