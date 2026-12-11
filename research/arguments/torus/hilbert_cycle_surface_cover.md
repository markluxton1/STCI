# The surface traced by a nonzero-moment Hilbert lift

**Independent proof review (November 30, 2026).** Checked the monomial
field extension, deck separation, normalization and Stein factorization,
Zariski-main open chart, toric fan and intersection numbers, and the
two-form's boundary orders. Algebraic closure and the harmless nonzero
form-normalization scalar are explicit. This is not a construction of a
nonzero-moment CI.

Work over an algebraically closed field \(k\) of characteristic zero
with an actual homogeneous CI of degrees \((a,b)\) whose entire cycle
is translated quartics. Put \(N=ab\). Its finite-flat projection supplies
\(\phi:\mathbf A^2_{z,w}\to\operatorname{Hilb}^{N}(\mathbf A^2_{x,y})\),
and the [accepted symplectic formula](chow_hilbert_symplectic_form.md#1-an-exact-pullback-formula)
is
\[
                      \phi^*\omega=2M_1\,dz\wedge dw.
\]
This account asks whether nonzero \(M_1\), together with proper
Hilbert--Chow, would force an impossible resolution of the quartet-cycle
surface. The actual image instead retains a finite cover. Its boundary
can carry degeneracy of the restricted two-form, so this resolution
argument alone does not force the endpoint coefficient to vanish.

## Nonzero moment forces the lift to separate the cycle cover

Assume \(M_1\ne0\). Then \(d\phi\) is injective at every point,
including the base origin. Let \(S\) be the reduced closure of the
cycle image and \(X\) the reduced closure of the Hilbert image. Their
function fields fit into
\[
       L=k(S)\subset K_\phi=k(X)\subset K=k(z,w).
\]
The cycle coordinates are monomials times constants. Indeed the polarized
power sums generating the symmetric-product coordinate ring satisfy
\[
 \operatorname{Tr}(x^r y^s)
   =c_{r,s}z^{(3r+s)/4}w^{(r+3s)/4}
\]
when \(r+3s\) is divisible by four, and vanish otherwise. The constants
come from the fixed homogeneous Chow factors and their multiplicities.
These are the existing [quartet trace coordinates](chow_spectral_directional_filtration.md#spectral-and-hilbert-scheme-interfaces).

Their exponent lattice has rank two. Nonzero \(M_1\) supplies the
monomial \(zw\). Some power sum of \(x^{4j}\) is nonzero, supplying
\(z^{3j}w^j\): otherwise the power sums of the finitely many nonzero
values \(w_i/v_i\), with their positive integer multiplicities, would
all vanish, contrary to the Vandermonde identities in characteristic zero.
Thus \(K/L\) is a finite diagonal abelian Galois extension, with deck
transformations \((z,w)\mapsto(\lambda z,\mu w)\).

If such a transformation \(g\) fixes \(K_\phi\), then
\(\phi\circ g=\phi\) generically, hence everywhere by separatedness.
Every deck transformation fixes the origin, so
\[
                 d\phi_0\circ dg_0=d\phi_0.
\]
Injectivity forces \(dg_0=1\), and a diagonal transformation with
this derivative is the identity. Galois correspondence therefore gives
\[
                         \boxed{K_\phi=K.}            \tag{C1}
\]
In particular every nonzero-moment lift separates the involution
\((z,w)\mapsto(-z,-w)\), which fixes every quartet cycle coordinate.
One cannot replace its actual Hilbert image by the cycle surface.

There is a precise proper-surface description. Normalize \(X\); it is
proper over \(S\), since Hilbert--Chow is proper and normalization is
finite. Its Stein factor over \(S\) is the normalization \(S'\) of
\(S\) in \(K\), by (C1). The normalized Hilbert image is proper
birational over \(S'\). Moreover \(\phi\) is quasi-finite, since its
differential is injective, and birational to that image by (C1). Its
factorization through the normalization is an open immersion by
[Zariski's Main Theorem](https://stacks.math.columbia.edu/tag/05K0).
Thus the original \(\mathbf A^2\) is an open chart of
this proper birational surface over the finite cover \(S'\).

This applies to the [quartic–quintic Hilbert lift](chow_hilbert_symplectic_form.md#3-the-additional-full-support-condition).
Repeated cycles allow choices in punctual Hilbert
fibers that the cycle map does not record. Reduced cycles have no such
choices over their generic distinct-point locus.

## The cover permits the source chart in the fixed-quartet model

For a fixed quartet, including a repeated copy of that quartet, normalize
the nonzero constants to write its cycle surface as
\[
 S=\operatorname{Spec}\bigl(k[U,V,T]/(UV-T^4)\bigr),
 \qquad (U,V,T)=(z^3w,zw^3,zw).
\]
Its function lattice is
\(M=\{(i,j)\in\mathbf Z^2:i\equiv j\pmod2\}\), and
\(K/k(S)\) has degree two. The known lift to the minimal resolution
of this \(A_3\) surface requires blowing up the source origin; the
[middle-exceptional-curve calculation](chow_spectral_directional_filtration.md#the-orbit-cycle-locus-and-the-middle-exceptional-curve)
records it explicitly.

The normalization \(S'\) in \(K=k(z,w)\) uses the same monomial
cone with the full lattice \(\mathbf Z^2\). Its dual cone has primitive
boundary rays \((3,-1)\), \((-1,3)\). The subdivision
\[
             (3,-1),\quad(1,0),\quad(0,1),\quad(-1,3)
                                                               \tag{C2}
\]
is smooth: every adjacent determinant is one. The middle cone is exactly
the original \(\mathbf A^2_{z,w}\) chart. Thus a proper resolution of
the correct finite cover contains the original source chart without a
blowup of its origin. The two exceptional curves have self-intersections
\(-3,-3\), from the adjacent-ray sums; they are not the three
\(-2\)-curves resolving the original \(A_3\) surface.

Up to a nonzero scalar, the relevant two-form is consistent with this chart:
\[
                    \frac{dU\wedge dT}{4U}
                    =\frac12\,dz\wedge dw.           \tag{C3}
\]
For a quartet repeated \(n\) times with mark \(q\), the actual source
form \(2nq\,dz\wedge dw\) is \(4nq\) times (C3); this does not
change any zero or nondegeneracy statement. It is nondegenerate on the
source chart. On the proper toric cover resolution its
orders along the two outer boundary curves are both
\(\langle(1,1),(3,-1)\rangle-1
=\langle(1,1),(-1,3)\rangle-1=1\).
Its orders on the two exceptional rays in (C2) are zero. Hence the
form extends regularly but degenerates on the added outer boundary.
Explicitly, on one outer chart \(\xi=w^{-1},\eta=zw^3\), one has
\(dz\wedge dw=\xi\,d\xi\wedge d\eta\), displaying the simple zero.
Nondegeneracy on the source chart does not make the entire proper
surface a symplectic resolution.

This model is not an actual Hilbert lift or a translated CI. It checks
the proposed geometric implication: the proper-surface and differential
properties just proved do permit this finite-cover resolution, so they
do not by themselves contradict \(M_1\ne0\).

## What a further geometric argument would have to supply

An argument using the minimal symplectic resolution of the cycle surface
must first justify descent through its finite deck group, or control the
actual Hilbert-image boundary strongly enough to exclude degeneracy of
the restricted form there. Under nonzero moment, (C1) instead forces full
separation of that deck group. Proper Hilbert--Chow and the regular
ambient symplectic form do not imply nondegeneracy of their restriction
on the added surface boundary.

In the normalized quartic–quintic example the central binary residue
\(2M_1\) equals two, and the associated lift separates the deck group by (C1). The case
of a cycle \(m[C_0]\) still requires the existence of a homogeneous lift
with central Gorenstein fiber. The cycle cover and its ramification are
already determined in that case. [Actual source and pullback](chow_hilbert_symplectic_form.md#3-the-additional-full-support-condition)
· [Sole-support cycle surface and its cover](chow_hilbert_source_geometry.md)
