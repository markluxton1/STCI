# The minimal constant transverse envelope and its source extension

Use the [orbit family and interpolation theorem](orbit_endpoint_interpolation.md):
\(k\) is algebraically closed of characteristic zero, \(Z=V(F_a,G_b)\)
is a proper homogeneous CI in \(\mathbf P^3\), \(a\le b\), with entire
cycle of translated quartics. In coordinates \([z:x:y:w]=[1:r:r^3U:r^4V]\)
put \(R=k[U^{\pm1},V^{\pm1}]\). Write \(X\subset T\times\mathbf P^1\)
for the finite flat horizontal closure, \(B=\pi_*\mathcal O_X\), and
\(D\) for the combined normalized binary widths. Write \(E_0=E_{D-2}\),
\(E_1=E_{D-1}\), with \(E_i^\vee\) their \(k\)-duals. Formula (1)
of the interpolation theorem identifies these with \(H^0(B)\),
\(H^0(B(-1))\) respectively, equivariantly for the \(R\)-action and
binary multiplication.

The cycle determines a [canonical fat-point envelope](full_transverse_chow_pullback_envelope.md).
Here the already recovered multiplication pencil selects the
**least constant transverse thickening** containing the actual moving
family. The homogeneous ideal of its projective image carries a
necessary source extension. These constraints use established
scheme-image, Koszul and duality theory; they do not exclude every
singleton.

## The minimal envelope and the common subscheme

For the embedded fiber ideal \(I_\lambda\subset R\), define
\[
 \boxed{K=\operatorname{Ann}_R E_0
 =\ker(R\to H^0(B))
 =I_{\rm gen}\cap R
 =\bigcap_{\lambda\in k^\times} I_\lambda
 =\bigcap_{\lambda\in\mathbf P^1(k)} I_\lambda.}
\]
Here \(I_{\rm gen}\) is the ideal on the generic parameter fiber, over
\(k(r)\). A finite vector space and its dual have the same annihilator.
Multiplication by an element of \(R\) on the quotient algebra is zero
exactly when it kills the unit. A global section of a vector bundle
vanishing on a dense set of fibers, or generically, is zero. This proves
all the equalities, without any curvilinearity hypothesis. The
scheme-theoretic image of the projection to \(T=\operatorname{Spec}R\)
is \(V(K)\), by [Stacks 01R8](https://stacks.math.columbia.edu/tag/01R8).
In particular \(V(K)\) is the smallest constant scheme through
which the transverse projection factors, not merely a scheme
having all the same closed support points.

In the opposite direction, if \(J_{\rm coeff}\) is the ideal generated
by the coefficients of the two original normalized binary rows, then
\[
 J_{\rm coeff}=\sum_{\lambda\in k^\times} I_\lambda,
 \qquad K\subset I_\lambda\subset J_{\rm coeff}
 \quad(\lambda\in k^\times).
\]
Evaluation and Vandermonde interpolation in each row prove the
equality. Thus \(V(J_{\rm coeff})\) is the **largest** constant
subscheme of all the punctured fibers. It extends to all fibers by
schematic closure of \(V(J_{\rm coeff})\times\mathbf G_m\) inside
\(X\), so the inclusion holds at both ends too. This recovers the
opposite-inclusion interpretation of the [coefficient quotient](orbit_mark_forcing.md#getting-positive-levels-from-the-actual-equations);
neither constant scheme normally specifies the intervening fibers.
In particular, with the canonical cycle envelope denoted by \(V(K_{\rm cyc})\),
\[
 V(J_{\rm coeff})\subset X_\lambda\subset V(K)\subset V(K_{\rm cyc})
 \quad(\lambda\in\mathbf P^1(k)).
\]

Put \(S=k[z,x,y,w]\), \(M_{\rm tor}=zxyw\), and identify
\(U=z^2y/x^3,V=z^3w/x^4\) in \(S_{M_{\rm tor}}\). The homogeneous ideal
\[
 \widehat K=(KS_{M_{\rm tor}})\cap S
\]
is the largest homogeneous ideal invariant under the longitudinal
one-parameter torus and contained in \(I_Z\). On the coordinate
torus \(S_{M_{\rm tor}}=R[z^{\pm1},r^{\pm1}]\), where
\(r=x/z\), so \(\widehat K\) is homogeneous and invariant, and
\(KS_{M_{\rm tor}}\subset I_ZS_{M_{\rm tor}}\). Since the CI ideal is unmixed and every
associated prime meets the coordinate torus (the entire-cycle
hypothesis), \(I_ZS_{M_{\rm tor}}\cap S=I_Z\). Conversely a homogeneous
weight eigenform in \(I_Z\), after stripping its monomial in \(z,r\),
has coefficient in \(K\). An invariant homogeneous ideal decomposes
into these eigenform pieces. The corresponding projective image
\(Y_{\rm env}=V(\widehat K)\) is pure Cohen--Macaulay, by the finite
image of the constant algebra \(R/K\) in [R-0051](../../results/constant_embedded_orbit_image.md).
Thus it is the smallest invariant projective subscheme containing
\(Z\). Boundary components of the original intersection would
invalidate the contraction and containment assertion.

The [full algebra bundle from the pencil](orbit_endpoint_interpolation.md#the-full-algebra-bundle-from-the-pencil)
recovers the embedded algebra by its sheaf annihilator, not merely
the common annihilator \(K\). For a finite parameter,
\(\ker(\mu_t-\lambda\mu_s)\simeq(R/I_\lambda)^\vee\).
Each local factor has cyclic dual on the punctured line, by the
actual plane Artin-CI condition. The dual cyclicity criterion is the
standard Gorenstein criterion ([Jelisiejew--Masuti--Rossi, §2.1](https://arxiv.org/pdf/2202.04021));
\(k[u,v]/(u^2,v^2)\) illustrates that cyclicity does not mean
curvilinearity. Contracted endpoint fibers need not remain CIs.

## Least ambient eigenform degree

A Laurent coefficient \(0\ne f=\sum_{(i,j)\in\Sigma}c_{ij}U^iV^j\)
has least possible homogeneous eigenform degree, among lifts with
that coefficient up to monomial stripping,
\[
 \boxed{c(f)=\max_\Sigma(3i+4j)-\min_\Sigma(2i+3j)
                      -\min_\Sigma i-\min_\Sigma j.}
\]
Indeed the exponent vector of \(U^iV^j\) in \((z,x,y,w)\)
is \((2i+3j,-3i-4j,i,j)\), of total degree zero and weight zero.
A homogeneous eigenform with coefficient \(f\) must multiply by a
single Laurent monomial: all its terms have equal degree and weight,
so each displacement between them is in the integral lattice
generated by the displayed \(U,V\) characters. The least
componentwise exponent offset making all terms polynomials is the
negative of the respective minima. Its total degree is the
formula; every other permissible offset adds a nonnegative vector.
The resulting homogeneous polynomial is not zero.

When \(M_1\ne0\), the [small-eigenform exclusion](orbit_mark_forcing.md#why-small-eigenforms-survive)
says that no nonzero eigenform in \(I_Z\) can have degree at most
\(b\). The envelope result gives its sharper transverse expression:
\(0\ne f\in K\) implies \(c(f)>b\). For ordinary polynomials,
\(c(f)\le4\deg f\) (also by homogenization in the quartic net
\(x^4,z^2xy,z^3w\)); in particular
\(K\cap k[U,V]_{\le\lfloor b/4\rfloor}=0\).
The opposite net gives the same polynomial bound in
\((U',V')=(V^2/U^3,V^3/U^4)\).
This is a reformulation of the existing obstruction, not an
independent necessary condition or a new exclusion.

For comparison, the low-degree forms \(Q=xy-zw\),
\(H=z^2y-x^3\), \(K_3=zy^2-x^2w\), \(J=y^3-xw^2\)
have stripped coefficients \(q_0=U-V,h=U-1,U^2-V,j=U^3-V^2\)
of costs \(2,3,3,3\). The two quartic nets recover the embedding
via \(z^2xy-x^4=xH, z^2xy-z^3w=z^2Q, y^4-w^2xy=yJ,w^2xy-zw^3=w^2Q\). The identities
\(j=U^2h+(U+V)q_0\) and the opposite involution are independent
of the thickening; compare the [opposite-polar saturation](spectral_interpolation_and_polar_saturation.md).
They carry no missing parameter-dependent slice information.

## The quartic-quintic minimal envelope

For the actual [quartic--quintic pair](orbit_endpoint_examples.md#the-quartic-and-quintic),
let \(p_\pm=(1,\pm1),\tau=r^5\), and use \(h=U-1,j=U^3-V^2\)
as regular local coordinates at each mark, since their differentials
are independent in characteristic zero. The normalized rows are
\[
 f=(1-\tau U^2)h+\tau(1-\tau V)j,\qquad
 g=(1+\tau UV)h+\tau(1+\tau U^2)j.
\]
Identity (11) of the example expresses their generic local ideal
as \((f,q_0h^2)\): indeed
\[
 (1+\tau U^2)^2f-(1+\tau q_0-\tau^2U^2V)g
   =\tau q_0h^2
\]
and the coefficient of \(g\) is generically a unit at either mark.
The two generic tangent lines cut out by the first row are
\[
 \ell_+(\tau)=h+\tau j,\qquad
 \ell_-(\tau)=(1-\tau)h+\tau(1+\tau)j,
\]
up to a nonzero scalar; each ranges densely in the dual projective
line. On the smooth \(f=0\) at \(p_+\),
\(h=-\tau j+O(j^2)\) and
\(q_0=(1+\tau)j/2+O(j^2)\) by
\(j=U^2h+(U+V)q_0\). Therefore the residual equation has order three.
At \(p_-\), \(q_0\) is a unit and \(h\) is a uniformizer on \(f=0\)
generically, so the residual equation has order two. This also
checks lengths three and two on the generic fibers.

If a fixed nonzero local function in the envelope ideal at \(p_+\)
had order \(d<3\), its first nonzero homogeneous term of order \(d\)
would have to vanish on the dense set of generic tangent directions:
otherwise its restriction to a smooth local curve \(f=0\) would have
that order, and would not vanish in the length-three quotient.
A homogeneous binary form cannot vanish on a dense set of directions.
The same argument at \(p_-\) with \(d<2\) applies. Conversely every
function of order at least the respective length vanishes generically,
hence in the whole family by flatness. Consequently
\[
 \boxed{K=\mathfrak m_+^3\cap\mathfrak m_-^2.}
\]
The coefficient scheme has ideal \((h,j)\) since the lowest and
highest coefficients of \(g\) give \(h,U^2j\); all coefficients
are in that ideal. Thus common-scheme lengths are \(1,1\),
actual slice lengths \(3,2\), minimal-envelope lengths \(6,3\).
The canonical cycle envelope equals the minimal one in this example,
but the latter forgets the moving choices inside both fat points.

Identity (11), multiplied by \(r^5\), also gives directly the
homogeneous identity
\[
 QH^2=(zx+y^2)^2F-(z^3+x^2y-zxw-y^2w)G.
\]
All terms agree on the dense torus and hence globally. This
annihilator eigenform has degree eight, consistent with exclusion
through degree five only.

For a generic singleton of length \(n\) and nilpotence index
\(\rho\) for its normal maximal ideal, flatness gives
\(\mathfrak m^\rho\subset K\). If its embedding dimension is two,
its Hilbert function starts \(1,2\) and all remaining layers before
nilpotence are nonzero. Thus \(n\ge\rho+1\), ruling out \(K=\mathfrak m^n\).
Equality in the smaller envelope \(K=\mathfrak m^\rho\) would require
enough variation of all its jets, not just of the first tangent
directions. There is no general such equality established.

## The source Koszul extension

Take actual minimal homogeneous generators \(P_i\) of \(\widehat K\).
From its containment in \((F,G)\), choose homogeneous
\(P_i=A_iF+B_iG\). If \(\sum L_iP_i=0\) is a homogeneous syzygy
of total degree \(T\), exactness of the regular-sequence Koszul
complex ([Stacks 062F](https://stacks.math.columbia.edu/tag/062F))
forces
\[
 (\sum L_iA_i,\sum L_iB_i)=H(-G,F),
 \qquad H\in S_{T-a-b}.
\]
In particular both sums vanish if \(T<a+b\). Universal polynomial
identities between \(Q,H,K_3,J\) do not by themselves give syzygies
of actual envelope generators; the cofactor maps above must be supplied
by the actual CI.

Let \(t_1(\widehat K)\) denote the maximum (not the minimum) total degree of a minimal
first syzygy of the homogeneous ideal. Then
\[
 \boxed{t_1(\widehat K)\ge a+b.}
\]
Indeed at least one minimal syzygy has a nonzero image under the
cofactor map to the CI's relation module. Otherwise all relations
would map to zero, so the cofactor map would descend to a
degree-zero \(\widehat K\to S(-a)\oplus S(-b)\) lifting the nonzero
inclusion. For an ideal of height at least two in the polynomial
ring, \(\operatorname{Hom}_S(\widehat K,S)=S\): any homomorphism
extends over the fraction field to multiplication by a rational
function, whose denominator in lowest terms must divide all ideal
elements, impossible for a nonunit denominator. Both negatively
graded homomorphism spaces are zero. This contradicts the lift.
This portion of the argument is characteristic-free and needs
neither a singleton nor curvilinearity.

A more exact condition is the nonzero class of the **actual**
pulled-back Koszul extension. The inclusion of ideal sheaves
\(\mathcal I_{Y_{\rm env}}\to\mathcal I_Z\) pulls back that extension
to a class in
\[
 \operatorname{Ext}^1_{\mathbf P^3}
   (\mathcal I_{Y_{\rm env}},\mathcal O(-a-b))
 \simeq H^1(\mathcal O_{Y_{\rm env}}(a+b-4))^\vee
 \simeq H^0(\omega_{Y_{\rm env}}(4-a-b)).
\]
The first isomorphism follows from the ideal sequence, vanishing of
\(H^1,H^2\) of the corresponding projective-space line bundle, and
Serre duality on \(\mathbf P^3\); the second is
[CM curve duality](https://stacks.math.columbia.edu/tag/0E31).
Splitting would lift the inclusion to
\(\mathcal O(-a)\oplus\mathcal O(-b)\). The same height-two argument
locally on the normal smooth ambient projective space identifies
\(\mathcal H om(\mathcal I_{Y_{\rm env}},\mathcal O)=\mathcal O\),
so such a lift is zero by negative-degree section vanishing. Hence
the extension is nonsplit. Equivalently the surjection
\(\mathcal O_{Y_{\rm env}}\to\mathcal O_Z\) induces
\[
 H^1(\mathcal O_{Y_{\rm env}}(a+b-4))
 \twoheadrightarrow H^1(\mathcal O_Z(a+b-4))=k
\]
because the kernel sheaf of \(\mathcal O_{Y_{\rm env}}\to\mathcal O_Z\)
is supported in dimension at most one, so its \(H^2\) vanishes.
The last equality
is CI adjunction and connectedness \(H^0(\mathcal O_Z)=k\) from the
Koszul resolution. Thus
\[
 \boxed{H^0(\omega_{Y_{\rm env}}(4-a-b))\ne0.}
\]
In fact the cohomology map is surjective for every twist, by the
same dimension-of-support argument. This supplies the same
cohomology inequality as [R-0115](../../results/pure_boundary_section_cohomology.md)
for a different reason (actual containment, not flat specialization).
Its BC2–BC3 compute the left side for the constant image; the
equal-rank comparison BC5 need not apply. Naturality of the
connecting Ext isomorphism identifies the actual pulled-back Koszul
extension with the image of the CI adjunction generator under the
dual of the cohomology surjection. Equivalently, by [closed-immersion duality](https://stacks.math.columbia.edu/tag/0E31),
\[
 \omega_Z=\mathcal Hom_{Y_{\rm env}}(\mathcal O_Z,\omega_{Y_{\rm env}})
 \subseteq\omega_{Y_{\rm env}}.
\]
The induced canonical section in the displayed twist therefore has
annihilator precisely the ideal of \(Z\) in \(Y_{\rm env}\), since the
corresponding generator freely generates the twisted canonical module
on \(Z\). An arbitrary nonzero section need not do this.

This condition tests the whole relation complex, not just a large
first-syzygy degree. A high-degree relation need not give a
nonzero extension after higher syzygies. No ACM or Gorenstein
condition on \(Y_{\rm env}\) is required. A vanishing of this
dual space (or a failure of the coarser syzygy-degree condition)
would exclude that proposed envelope, but no universal failure for
singleton envelopes is shown.

## The quadric block constraint is already intrinsic

For a singleton with spectral value \(q\), write
\(\kappa=U/V-q\), let \(\ell\) be its nilpotence index on \(E_0\),
and let \(h=\dim_{k(r)}A_\eta/\kappa A_\eta\), where \(A_\eta\)
is the generic transverse algebra. The first is the maximum
Jordan-block length (readable from \(K\)); the second is the number
of blocks (readable from the generic pencil kernel). Neither is
in general the maximal-ideal nilpotence index or the total length.
The [same-cofactor quadric theorem, (L13)--(L16)](minimal_spectral_annihilator_layers.md#what-the-same-two-equations-force-on-each-used-quadric)
already proves
\[
 ab/4\le\ell h,\qquad 1\le h\le\lfloor a/3\rfloor,
 \qquad 2\ell+h\ge a+b.
\]
In geometric terms the minimal power \((xy-qzw)^\ell\in I_Z\)
has homogeneous cofactors. On the smooth occupied quadric, after
removing the common divisor of type \((3h,h)\), the coprime
residual sections force a nonzero Koszul multiplier of bidegree
\((2\ell-a-b+3h,2\ell-a-b+h)\). It cannot vanish identically
by minimality. This yields the last inequality; block count and
ruling degrees give the other two. In particular \(\ell\ge\lceil 3b/4\rceil\) and \(2\ell\ge a+b-\lfloor a/3\rfloor\). This is a
previously proved restriction newly readable from the endpoint
package, not another independent bound.

The next problem is whether the actual recovered envelope and
its full relation complex can support the nonzero extension and
all source constraints simultaneously for singleton support.
Neither the cost test nor an extra identity between the
opposite nets resolves it.

**Source comparison.** Consolidated from
`STCI-223-envelopes-pencil-syzygies-2026-12-18.md` (source review
PR #223). The [pencil and homogeneous recovery](orbit_endpoint_interpolation.md),
[restricted syzygy first layer](fixed_surface_restriction_lifts.md#relations-recover-the-first-annihilator),
opposite-polarization saturation and canonical fat-point image
already own their respective arguments. The distinct additions are
the minimal-vs-common constant schemes, exact cost, generic
moving-tangent envelope proof and actual Koszul extension.
