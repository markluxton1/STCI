# Recovering the embedded curve from the product of the endpoint projections

Work in characteristic zero with a closed subscheme \(X\subset\mathbf P^3_{[z:x:y:w]}\)
whose support is a union of translated quartics and whose curve cycle is
\(\sum_i n_i[C_{U_i,V_i}]\). The distinct translates have parameters
\([1:r:U_i r^3:V_i r^4]\) with \(U_iV_i\ne0\).
Put \(m=\sum_i n_i\), \(p_0=[1:0:0:0]\), \(p_\infty=[0:0:0:1]\), and
\(L=V(x,y)\). Use the
[paired projection](actual_pair_to_chow_transfers.md#the-product-of-the-two-point-projections)
and let \(P\) be the schematic closure of its restriction to \(X\setminus L\).

## Exactly what the product forgets

The marked \(P\) determines \(X\setminus L\) by inversion on the
incidence open. Write \(Z\) for the schematic closure of this inverse
in \(\mathbf P^3\). On ideal sheaves this is
\(\mathcal I_Z=\mathcal I_X:\mathcal I_L^\infty\), and
\[
0\longrightarrow T\longrightarrow\mathcal O_X\longrightarrow
\mathcal O_Z\longrightarrow 0,\qquad T=\mathcal I_Z/\mathcal I_X.
\]
The ideal \(T\) in \(\mathcal O_X\) consists of sections killed locally
by a power of the line ideal. It has finite length supported at
\(p_0,p_\infty\). In the endpoint charts its stalk is the parameter
power torsion in the original ring, since the vanishing locus of the
parameter on the source in that chart consists of the endpoint. Embedded
points off \(L\) are retained. Two sources yield the same paired image
exactly when their \(Z\) agree. All sources over a fixed \(Z\) arise by
taking kernels of quotients of \(\mathcal I_Z\) supported at the two
endpoints. This is the restriction of the [full-Chow quotient description](full_chow_scheme_fibers.md#exact-classification-by-generic-ideals-and-finite-quotients)
to the forgotten points, with any other punctual structure already fixed.

## Detecting a homogeneous complete intersection

The [endpoint plane-section test](endpoint_plane_section_ci_test.md) uses
one finite multiplication algebra and the original Euler characteristic.
It avoids calculating global equation spaces or choosing candidate
generators. The following reconstruction criterion explains the precise
scheme ambiguity and also applies when working with equation spaces.

The [first relations of fixed torus weight at both endpoints](endpoint_torus_weight_relations.md)
give a separate test for an invariant CI. The least weights can also be
defined for a moving pure scheme using the original coordinate functions
in the paired charts.

The paired image can rule out CI whenever its recovered \(Z\) fails the
CI test. It certifies that the original \(X\) is CI exactly when \(Z\) is
CI and the Hilbert polynomials of \(X\) and \(Z\) agree. Indeed their
difference is the constant \(\operatorname{length}T\), and a proper CI is
pure. This condition only requires the original Euler characteristic in
addition to the marked paired image. Without it or an independent
condition excluding endpoint torsion, the ambiguity is real. Take \(Z\)
to be the quartic–quintic CI below and take the kernel of any surjection
\(\mathcal I_Z\twoheadrightarrow k(p_0)\). This adds an embedded point of
length one and gives the same paired image as \(Z\).

The recovered equations can be tested degree by degree. For each candidate
type \((a,b)\) with \(ab=4m\), ask whether \((I_Z)_a,(I_Z)_b\) contain
forms \(F,G\) with no common factor. If so, \(Z\subset V(F,G)\), and both
have degree \(ab\). The kernel of \(\mathcal O_{V(F,G)}\to\mathcal O_Z\)
is then supported at finitely many points and vanishes by purity of the
CI. This proves equality even if purity of \(Z\) was unknown. Conversely,
the defining forms of a CI pass the test. Over an infinite field, for
\(a\le b\) this is equivalent to \((I_Z)_a\ne0\) and the forms in
\((I_Z)_b\) having no common factor. Fix a nonzero \(F\) in degree \(a\)
and choose \(G\) outside the finitely many proper subspaces of forms
divisible by the factors of \(F\). Conversely, if a factor divided all
degree-\(b\) forms, multiplying \(F\) by forms of degree \(b-a\) would
show that it divides \(F\) as well as \(G\). The
[central length and socle test](chow_fiber_ci_recognition.md#the-central-length-and-socle-criterion)
is an equivalent test on the recovered homogeneous algebra.

For example, four distinct translated quartics on the same smooth
spectral quadric have union of type \((4,12)\) on that quadric. Its
Hilbert polynomial agrees with a \((4,4)\) CI, and it is locally a CI.
Every quartic form vanishing on the union is divisible by the quadric
equation. The common-factor test detects the failure of global
two-generation. [The reduced quadric example](transverse_chow_quadric_graph_gluing.md)

## Reconstruction and global equations

The product is an isomorphism on \(\mathbf P^3\setminus L\) onto the
open of \(XY'=YX'\) where the two copies of \([x:y]\) are defined.
Its inverse gives \(Z\setminus L\) as an embedded scheme. Every associated
point of the recovered \(Z\) lies in this open by construction, so its
schematic closure is \(Z\). [Schematic density](https://stacks.math.columbia.edu/tag/01RA)

All reduced branches have the same limiting tangent direction at each
endpoint. In the paired chart at \(p_0\) the inverse extends as
\((r,Y,W)\mapsto[1:r:rY:rW]\). At \(p_\infty\) the opposite chart extends
as \((r',X',Z')\mapsto[r'Z':r'X':r':1]\), with \(r'=y/w\). The two
charts cover \(P\), since all four coordinates are nonzero on the
punctured reduced branches. The maps agree on the schematic dense open
and give a proper morphism \(P\to Z\) with a single point over each
endpoint, hence a finite morphism. Locally it is the strict transform
in the blowup of the point. [Affine blowup charts](https://stacks.math.columbia.edu/tag/01OF)

The full affine paired chart at \(p_0\) contains the whole image off
\(L\), so substitution there tests every global equation of \(Z\),
including conditions at any embedded points off \(L\). When \(Z\) is
pure the **completed marked chart** at \(p_0\) suffices. Write
\(B=\widehat{\mathcal O}_{P,\widetilde p_0}\) and \(S=k[z,x,y,w]\). Then
\[
(I_Z)_d=\ker\bigl(S_d\longrightarrow B,\quad
f\longmapsto f(1,r,rY,rW)\bigr).
\]
The local ring of \(Z\) injects in its completion, which in turn injects
in \(B\) by the calculation below. A homogeneous form vanishing in that
germ vanishes at every associated point of \(Z\), since every component
passes through \(p_0\). Thus the marked completed ring recovers the
homogeneous ideal, including its minimal generator spaces for a CI. For
an arbitrary \(Z\) the completed-chart kernel gives the pure hull and
the full affine chart retains the other associated points.

## The change in the local ring

Put \(R=k[[r]]\) and \(A=\widehat{\mathcal O}_{Z,p_0}\). Then
\[
 A=R[rY,rW]\ \subset\ B=R[Y,W]\ \subset\ A[1/r].
\]
The element \(r=x/z\) is a nonzerodivisor because \(Z\) has no associated
point at \(p_0\). It has order one on every reduced branch, so \(A\) is
finite free of rank \(m\) over \(R\). The strict transform adjoins
\(Y=(y/z)/r\) and \(W=(w/z)/r\).
Their reduced values are \(U_i r^2,V_i r^3\). Monic polynomials with
these roots vanish on the reduced generic algebra, so powers of the
polynomials vanish on the full algebra. This makes the two adjunctions
integral. The resulting ring is finite free of rank \(m\) and local,
since the reductions of \(Y,W\) modulo \(r\) are nilpotent. Flat
completion commutes with this affine blowup chart, and the finite
local algebra is already complete. The polynomial subalgebra
\(R[rY,rW]\) gives all of \(A\) because finite submodules over the
complete DVR are closed. The same argument uses \(r'\) at the other
endpoint.

Filter \(B/rB\) by total degree in the two marked generators. Choose
monomial lifts \(e_0,\ldots,e_{m-1}\) of an adapted basis, with degrees
\(d_i\) in increasing order. The filtration grows at every step until
it fills the algebra, since a stabilized piece is closed under both
generators and contains 1. Thus \(d_i\le i\). Nakayama gives an
\(R\)-basis of \(B\), and \(r^{d_i}e_i\in A\). In particular
\[
r^{m-1}B\subset A,\qquad
m-1\le \operatorname{length}_R(B/A)\le\sum_i d_i\le \binom m2.
\]
For the lower bound, the image of \(A\) in \(B/rB\) is just the constants,
so \((B/A)/r(B/A)\) has dimension \(m-1\). The full quotient measures the
change of arithmetic genus. If \(\delta_0,\delta_\infty\) are its lengths
at the two ends, then \(p_a(P)=p_a(Z)-\delta_0-\delta_\infty\) by the
finite pushforward exact sequence for the structure sheaves.

For an actual CI, [the first-blowup conductor and complementary
restriction](paired_endpoint_conductor_duality.md#2-the-exact-local-calculation)
strengthen the index bound using the maximal-ideal reduction number.
They distinguish this intermediate algebra from the full transverse
modification. The [joint line restriction](paired_endpoint_conductor_line.md#2-the-joining-line-gives-an-equation-test)
uses the two conductor quotients of the same curve to test homogeneous
orders along the line joining the endpoints.

## The quartic–quintic example

For the [actual \((4,5)\) CI](../../results/quartic_quintic_nonzero_first_moment.md#statement),
the carrier is smooth at \(p_0\) with formal parameters \(r,w/z\), since
the linear term of its local equation is \(y/z\). Its strict transform
has parameters \(r,W\), since division of the pulled-back carrier by
\(r\) leaves linear term \(Y\). On these surfaces the two branches have
equations \(w/z=\pm r^4\) and \(W=\pm r^3\), respectively. The mate
has orders 3 and 2 on these branches. Thus the local rings are monic
degree-five algebras in \(w/z\) and \(W\), with generators related by
\(w/z=rW\). The bases of powers give
\[
B/A\cong \bigoplus_{j=1}^4 R/(r^j).
\]
At the opposite endpoint the linear terms of the carrier and its strict
transform are \(x/w\) and \(X'\), and the same computation uses
\(z/w=r'Z'\). The defect is ten at each end, attaining the bound, and
the arithmetic genus changes from 51 to 31.

The two individual plane images are both triple cusps, defined by
\(H_h^3\) in the first plane and \(H_U^3\) in the second. At the generic
point of either branch, \(H_U,H_h\) are independent normal coordinates
in the ambient space. On the smooth generic carrier the relation
\(xF=(xz-y^2)H_U+(z^2-xw)H_h\) makes both uniformizers, since the
coefficients are generically units. The kernel at the generic point of
each projected cusp is therefore its parameter to the power
\(\max(3,2)=3\). The schematic image has the contraction of this generic
kernel everywhere. On each plane affine open, a function pulls back to
zero exactly when its pullback vanishes at every associated point of
the source over that open. Those points are the curve generic points
by purity. Applying \(w\mapsto-w\) interchanges the weights and preserves
both individual plane images as embedded schemes. The products still
distinguish which branch carries length three.
[The sign-conjugate CI](quintic_mate_family.md#two-opposite-realizations-in-one-pencil)

Even the two special fibers of the paired charts agree for this sign
comparison. They have ideals \((Y,W^5)\) modulo \(r\) and \((X',Z'^5)\)
modulo \(r'\) for either source. At the first endpoint, the monic
equation in \(W\) is \(W^5-r^3W^4\) modulo \(r^4\), and the sign conjugate
gives \(W^5+r^3W^4\). The weight difference appears in the variation
with \(r\) even when the central fiber is fixed.

## Review

Independent correctness review of the arbitrary-source case reconstructed
the endpoint saturation and quotient classification, the Hilbert
polynomial detection of the forgotten length, and the coprime-form test
using degree and purity of the containing CI.

Independent correctness review reconstructed the schematic closure and
marked chart kernel, the endpoint module bound, the length-ten quotient
at both ends, and the generic DVR proof for the two plane images.
As a separate calculation over \(\mathbf Q\), Singular elimination of
\(z\) and \(w\) from each actual CI ideal gave \((H_h^3)\) and
\((H_U^3)\), respectively, checked by mutual ideal reduction.

## The paired fibers and the half-turn

The [paired-projection rectangle](paired_projection_half_turn_rectangle.md) identifies the half-turn mismatch in a single generic fiber over the common ratio, and bounds the unused thickness using the actual cubic sections. It also separates preservation of the two plane cuts from preservation of the full paired image.
