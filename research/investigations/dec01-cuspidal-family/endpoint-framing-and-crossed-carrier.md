# Endpoint-framed extension, reciprocity, and crossed equation pencils

This account reconstructs the endpoint-extension branch of the December 1
cuspidal-family discussion through its crossed-carrier construction. Sections
1–3 give the local extension, marked lattice and framed trace calculation.
The companion note treats [simultaneous equation restrictions and moving
cuts](endpoint-extension-and-reassessment.md). Work in characteristic zero over
an algebraically closed field \(k\).

## 1. Actual functions and endpoint extension

The extension question compares functions on the two actual surfaces with
sections of line bundles on their intersection. Write
\([z:x:y:w]=[x_0:x_1:x_2:x_3]\) and \(Z=V(F_a,G_b)\) for a proper CI with
entire cycle \(\sum_i n_i[C_{u_i,v_i}]\). Put \(m=\sum_i n_i\),
\(ab=4m\), \(q_i=u_i/v_i\), \(P=xy\), \(D=zw\), \(q=P/D\), and
\(L=V(z,w)\). All calculations concern the actual embedded \(Z\) unless
explicitly qualified.

In an ambient local ring A the regular-sequence identity gives
\[
 A/(FG)= A/(F)\times_{A/(F,G)}A/(G).
\]
The tensor product \(A/(F)\otimes_A A/(G)=A/(F,G)\) describes their actual
intersection. Agreement there is exactly the condition for the two surface
functions to lift to a common ambient function. At an endpoint, \(q\) extends
if and only if \(P\in(D,F,G)A\). Since \(D\) is a nonzerodivisor on \(Z\),
the full Cartier endpoint divisor \(B=V_Z(D)\) gives
\[
 0\to O_Z(d)\xrightarrow{D^r}O_Z(d+2r)
 \to O_{rB}(d+2r)\to0.
\]
Koszul and the vanishing of intermediate cohomology on \(\mathbf P^3\)
give the surjection \(H^0(\mathbf P^3,O(d))\to H^0(Z,O_Z(d))\) and
identify its kernel with the degree-\(d\) part of \((F,G)\). Thus a
homogeneous rational section \(H/D^r\) of degree \(d\) extends globally
if and only if \(H=D^r H_0+FU+GV\) in the indicated degrees. For \(a,b>2\)
this criterion rules out global extension of \(q\) even for a balanced
source. Because \(H^0(O_Z)=k\), such an extension would put
\(xy-czw\) in the degree-two CI ideal. For sole support \(q_i\) is
constant on the reduction and can still fail to extend on the thickening.

## 2. Ordinary versus framed Cech classes

The two affine opens \(U_z,U_w\) cover \(Z\). Splitting \(q\) as a
difference of functions regular on those opens is equivalent to the
vanishing of its ordinary class \([q]\in H^1(O_Z)\). This is the
connecting class of \(xy\) for
\[
 0\to O_Z\to O_Z(1)^2\xrightarrow{(z,w)}O_Z(2)\to0.
\]
Take the Čech difference of the \(U_w\)-lift and the \(U_z\)-lift with
kernel map \((-w,z)\). For \(a,b>2\) the class is nonzero by ambient
section lifting and degree two. On the reduction it vanishes exactly
when all \(q_i\) agree. A decomposition into functions regular on the
respective opens pulls back on each normalized branch to a difference
of polynomials in the two standard affine coordinates. Both polynomials
must be constant since their difference is \(q_i\). Their values at the
shared endpoints must agree across the branches. In hypothetical sole
support, \([q]\) lies in the kernel of restriction to \(H^1(O_C)=0\).

The first-order unit 1-epsilon q (epsilon^2=0), with the specified
endpoint trivializations, instead determines the framed tangent class
\[
 \gamma_q=[xy/(z^2w^2)]\in H^1(O_Z(-B))=H^1(O_Z(-2)).
\]
The frame sign can be chosen consistently with this representative.
It is the connecting image of xy in the exact sequence
\[
 0\to O_Z(-2)\xrightarrow{(-w^2,z^2)}
 O_Z^2\xrightarrow{(z^2,w^2)}O_Z(2)\to0.
\]
Forgetting frames is multiplication by D on cohomology.
The shift q -> q+c leaves the ordinary class unchanged but adds
c[1/(zw)] to the framed class. Its trace changes by 4mc times the
generator. Thus the distinguished spectral zero matters.

On X=P^3 minus L, every coherent sheaf has cohomological dimension at
most one, by the two affine charts. The restriction map
H^1(X,O_X(-2)) -> H^1(Z,O_Z(-2)) is surjective by the ideal sequence.
Consequently every such first-order framed class lifts to X and to
both surfaces compatibly, without any additional moment constraint.
On \(Z\) the framing uses the full Cartier divisor \(B\). On the base
it uses the two reduced endpoints, and the two-point rigidified Picard
group has degree-zero part \(\mathbf G_m\). The spectral generalized
Jacobian with modulus \(2\infty\) and the ordinary cuspidal Picard group
are additive. Their comparison with the longitudinal framing uses the
additive tangent coordinate of \(\mathbf G_m\).

## 3. Endomorphism, lattices, and the commuting trace square

The finite flat projection pi:Z -> P^1_[z:w] has degree 4m.
E=pi_*O_Z is an algebra bundle, and multiplication X_i by each
coordinate maps E to E(1). On the punctured base,
\[
 \Phi=(X_0X_3)^{-1}X_1X_2,\qquad
 \operatorname{Tr}\Phi=4M_1,\quad M_1=\sum n_iq_i.
\]
See [fixed surface and endpoint algebras](../../arguments/torus/fixed_surface_and_endpoint_algebras.md)
for the actual graded free module and the degree-four projection.
Multiplying the trace identity by \(D\) gives
\(\operatorname{Tr}_\pi(P)=4M_1zw\) as a section of
\(O_{\mathbf P^1}(2)\) across both endpoints.

On each normalized translated quartic, the four coordinate hyperplanes
have the following orders at \(p_0=[1:0:0:0]\) and
\(p_\infty=[0:0:0:1]\).

| Hyperplane | \(p_0\) | \(p_\infty\) |
|---|---:|---:|
| \(z=0\) | 0 | 4 |
| \(x=0\) | 1 | 3 |
| \(y=0\) | 3 | 1 |
| \(w=0\) | 4 | 0 |

These orders determine the Cartier lengths on the fundamental cycle.
In the chart \(z=1\) at \(w=0\), let \(\Lambda\) be the full endpoint
algebra over \(k[[t]]\), with \(t=w/z\). The quotient by
\((x^iy^jt^\ell)\) is the actual local quotient by
\((F,G,x^iy^jt^\ell)\) in the ambient ring and has length
\(m(i+3j+4\ell)\). Use \(w=1\), \(z/w\), and the reversed \(x,y\) weights
at the other endpoint. Both families of quotients come from the same
homogeneous equations. In particular \(t\Lambda\) and \(xy\Lambda\) both
have colength \(4m\), although their embedded Cartier divisors may
differ even when their reduced orders agree.

In this chart \(\Phi=t^{-1}X_1X_2\), so \(\Phi(t\Lambda)=xy\Lambda\).
Regular extension means \(xy\Lambda\subseteq t\Lambda\), hence equality
by the colengths. Multiplication by \(t\) identifies the extension
defect with
\[
 (\Lambda+\Phi\Lambda)/\Lambda
 \simeq \operatorname{im}\bigl(X_1X_2:\Lambda/t\Lambda\to\Lambda/t\Lambda\bigr).
\]
The right side is the image of a nilpotent multiplication operator on
the actual plane CI algebra. On the doubled endpoint fiber the relative
trace is \(\operatorname{Tr}(X_1X_2)=4M_1t\bmod t^2\). A shift
\(\Phi\mapsto\Phi+cI\) preserves the defect quotient and changes the
marked trace by \(4mc\) on the punctured base. The framed scalar uses
the marked \(xy\) multiplication and distinguished spectral origin.
Vanishing of \(M_1\) gives no equality of the whole endpoint ideals.
For a related trace on a nonreduced endpoint module, see the
[marked cusp modules](../../arguments/torus/marked_cusp_trace_modules.md).

Naturality of the square-section connecting sequence in section 2
under the finite-flat trace and projection formula yields
\[
 \operatorname{Tr}_\pi(\gamma_q)=
 \delta_{\mathbf P^1}(\operatorname{Tr}_\pi(xy))
 =4M_1[1/(zw)].
\]
The finite locally free norm is the determinant of multiplication
([Stacks 0BD2](https://stacks.math.columbia.edu/tag/0BD2)).
Its first-order value on \(1-\epsilon q\) is
\(h_\sigma(\epsilon)^4=1-4M_1\epsilon\), where
\(h_\sigma(\epsilon)=\prod_i(1-q_i\epsilon)^{n_i}\) and \(\epsilon^2=0\).
The underlying degree-zero line is trivial on the base, and this scalar
compares its two norm frames. The trace has a canonical unit splitting
in characteristic zero. Membership of \(\gamma_q\) in the trace-free
summand is equivalent to \(M_1=0\) for the source. In [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md) its trace is \(4[1/(zw)]\). The two bases are
related through this scalar comparison with the first coefficient of
the normalized spectral polynomial. See the [coalescing boundary
marks](../../arguments/torus/spectral_cusp_pole_and_addition.md),
[spectral boundary modulus](../../arguments/torus/spectral_boundary_modulus.md)
and [equation bundles](../../arguments/torus/plane_pencil_equation_bundles.md).

## 4. Simultaneous equation compatibility and pole reduction

The CI Koszul resolution injects H^1(O_Z(-2)) into
H^3(P^3,O(-a-b-2)). In ordered generalized-fraction conventions the
representative is [xy/(z^2w^2FG)]. This means the local-cohomology
fraction on the affine cone (equivalently the iterated connecting
class), not a rational section of the indicated line bundle on all
of projective space. The radical of (z,w,F,G) is the vertex ideal.

For the ordered comparison take the affine cover in the order
\(z,w,F,G\) and the Koszul maps \((-G,F)\) and \((F,G)\). Set
\(H=xy/(z^2w^2)\). The cochain supported on \(zw\) with entry \(H\)
has alternating Čech boundary \(H\) on both \(zwF\) and \(zwG\).
Lift the two entries through \((F,G)\) to \((H/F,0)\) and
\((0,H/G)\). The next boundary on \(zwFG\) is
\[
 (0,H/G)-(H/F,0)=(-G,F)H/(FG),
\]
which gives the positive ordered fraction.

Pairing gamma_q with the relative Jacobian J_xy under adjunction
gives the top-degree Serre class
\[
 [xy J_{xy}/(z^2w^2 FG)]
 =2[J_{zw}/(zwFG)]\in H^3(P^3,O(-4)).
\]
The equality is the established full-support identity
xy J_xy=2zw J_zw mod (F,G); adding multiples of F,G kills the
corresponding generalized fractions. Here J_ij=F_iG_j-F_jG_i.
This reduces the pole order at both endpoint planes. Normalize the
ambient Serre trace by \([1/(zxyw)]\mapsto 1\). The order \(z,w,x,y\)
differs by an even permutation. After pole reduction the change of
denominators from \((z,w,F,G)\) to \((z,w,f,g)\) has determinant one,
so the Serre trace of the reduced fraction uses the binary residue
in the order \(x,y\).

Expand at the disjoint line:
\[
 F=f+zp+wp'+F_2+\cdots,\qquad G=g+zr+ws+G_2+\cdots .
\]
The established [spectral-Jacobian first-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
gives Theta=Res_{f,g}(ps-p'r)=2M_1, hence the ambient Serre trace is
\(2\Theta=4M_1\). The centered
[differential and endpoint-socle theorem](../../arguments/torus/normal_motion_endpoint_restriction.md)
already shows that J_zw on the full endpoint scheme is the socle
class (2M_1/ab)J_xy in the appropriate local frames; the logarithmic
differential on the normalized components is 2n_iq_i dlog(r_i)
with opposite residues. Further pole cancellation is equivalent to \(M_1=0\) for the source.
The ordinary residue theorem gives cancellation of the opposite poles
even on the nonzero-moment source. The ordered Čech-to-Koszul sign was independently checked.
The [centered Serre pairing](../../arguments/torus/spectral_jacobian_first_jet_bridge.md#serre-duality-makes-the-pairing-intrinsic-to-the-disjoint-line)
gives the established scalar. For generalized fractions see
Cattani–Dickenstein–Sturmfels,
[Computing Multidimensional Residues](https://arxiv.org/abs/alg-geom/9404011).

## 5. Carrier reciprocity and mixed boundary residue

For a general longitudinal plane Pi_lambda=V(w-lambda z), lambda
nonzero, use the plane carrier Gamma=V(F)|Pi_lambda. The spectral
function there is q=xy/(lambda z^2). If D_G,D_G' are proper mate
cuts avoiding the boundary line, classical one-dimensional residue
reciprocity gives
\[
 \operatorname{Tr}_{D_G}(q)-\operatorname{Tr}_{D_{G'}}(q)
 =-\sum_{p\mid L}\operatorname{Res}_p(q\,d\log(G/G')).
\]
Work on the normalizations of the reduced carrier components and weight
by their multiplicities. For a double pole q=A/r^2+B/r+..., with
log of the normalized ratio equal to l_1 r+l_2 r^2+..., the local
term is B l_1+2A l_2. A pole of order e needs jets modulo r^{e+1};
use modulus sum (e+1)[p] over poles (or a larger modulus). The
carrier generalized Jacobian maps by the additive evaluation
functional to G_a; for nonconstant q this is also spectral pushforward.
A constant q gives zero on degree-zero divisors. This is classical
Rosenlicht--Serre reciprocity, not a vanishing reference cut.

For any proper pair (H,K) with the same central restrictions, denote
by T_lambda(H,K) the weighted plane-cut sum of q. The reference pair
(f,g) has all support at x=y=0 and trace zero. There are two exact
reciprocity routes from (f,g) to (F,G), via (F,g) or (f,G).
Their mixed difference is
\[
 I_\lambda=T_\lambda(F,G)-T_\lambda(F,g)-T_\lambda(f,G)+T_\lambda(f,g).
\]
In the plane use the rational two-form
\[
 \eta=q\,d\log(F/f)\wedge d\log(G/g).
\]
Classical iterated residue reciprocity (Parshin/Lomadze; see e.g.
[Osipov, n-dimensional local fields and adeles on n-dimensional schemes](https://arxiv.org/abs/math/0509189))
moves this difference to L. With normal differential first,
\[
 I_\lambda=\sum_{p\in V_L(f)}
 \operatorname{Res}_p\operatorname{Res}_L\eta .
\]
To check the sign, along F and f the first logarithmic factor gives
the opposite signed carrier residues; at their points over L the
second ratio is a unit at a general flag. Apply curve reciprocity
to the sum along those components and point reciprocity at the
boundary. The f- and g-zero sets on L are disjoint, so no flag
through both sets is needed. Shared factors within a ratio cancel;
singular flags are summed on their branches. Use the normalizations
and divisor multiplicities for the possibly repeated curves. In
the chart x=1 put xi=y/x,h=z/x and
\[
 A_\lambda=(p+\lambda p')/f,\qquad
 B_\lambda=(r+\lambda s)/g.
\]
Then F/f=1+h A_lambda+O(h^2), G/g=1+h B_lambda+O(h^2), and
\[
 \operatorname{Res}_L\eta =
 (\xi/\lambda)(A_\lambda dB_\lambda-B_\lambda dA_\lambda).
\]
The wedge starts in normal degree one and \(q\) has a double pole, so
second layers drop out of this mixed term. The chart expression transforms
as a rational differential on \(L\). The individual mate variations
still contain second layers. Independent checks recovered the normal-first
sign, the unit condition at the \(f\)-zero flags, and this local
differential. The [sign check and plane control](coverage-and-second-pass.md#4-check-on-the-two-reciprocity-routes-and-their-signs)
give the details. The algebraic comparison in §6 uses the established
second-layer trace theorem directly.

## 6. What the second-layer theorem already settles

Let Tr mean the relative multiplication trace of xy in the graded
finite free algebra over k[z,w]. Its degree is two. The inherited
[six-layer trace formula](../../arguments/torus/fixed_surface_and_endpoint_algebras.md)
and [second-layer compatibility theorem](../../arguments/torus/second_layer_source_compatibility.md)
give exactly
\[
 \operatorname{Tr}_{F,G}(xy)=U_F+U_G+\mathcal B(zp+wp',zr+ws),
\]
where U_F,U_G are the traces of (F,g),(f,G), and the mixed pairing
is bilinear in the first layers. On the plane the mixed difference
above is the specialization of this pairing divided by zw.
The second-layer response to corrections U,V is
Res_{f,g}(U Dg-V Df) for D=x partial_x-y partial_y. It vanishes
identically iff the binary central ideal is generated by powers
of the distinguished x,y axes, as proved in the linked theorem.
The simultaneous quadratic response has a different exceptional
locus (powers of arbitrary independent linear forms). For a,b>=5
the same theorem realizes arbitrary Theta at every regular binary
center, through actual containing pairs satisfying the five linear
and quadratic trace requirements and the leading spectral-Jacobian
class. Those controls have not been shown to have entire translated
support. The later actual whole-cycle example establishes the stronger
failure of universal vanishing. [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)

Let tau(z,x,y,w)=(z,-x,-y,w), and normalize its action on each
homogeneous equation by (-1)^degree, so the central restriction
is fixed. It reverses first layers and preserves second layers.
For the crossed pair (F,tau G) (normalization by a scalar does
not alter the ideal),
\[
 2\mathcal B=\operatorname{Tr}_{F,G}(xy)-
                    \operatorname{Tr}_{F,\tau G}(xy),\qquad
 \Theta(F,\tau G)=-\Theta(F,G).
\]
Both pairs are proper and center-avoiding; no assumption about
the crossed support is implicit. If its entire cycle is translated,
then M_1'=-M_1. Same cycle would imply M_1=0. For sole support,
crossing introduces residual curves, since a translated curve
contained in one equation is contained in its tau-transform and
the set of common translated curves is unchanged. The crossed
trace need not be a moment of a translated-only cycle otherwise.
If both cycles are translated, the individual contributions
satisfy U_F+U_G=0, but this does not force the mixed term zero.

## 7. Independent parity pencils and the fixed carrier

This is the final new direction in the branch. The established
[diagonal parity homotopy](../../arguments/torus/sign_source_controls.md#3-a-parity-homotopy-preserving-the-central-binary-ci)
uses a single parameter. Instead write F=F_++F_-, G=G_++G_- for
the normalized parity decomposition and put
\[
 F_s=F_++sF_-,\quad G_t=G_++tG_-,\quad Z_{s,t}=V(F_s,G_t).
\]
All finite s,t yield proper CIs, flat over the parameter plane
by the fixed binary center and homogeneous basis lifting.
The four sign corners are the original, its conjugate, and
the crossed pair and its conjugate. The actual symplectic residue
satisfies Theta(s,t)=st Theta(1,1). The mixed trace likewise scales
by st, while the individual terms have constant and quadratic
dependence on their own parameter. There is no moment interpretation
of arbitrary residual fibers without the entire-cycle hypothesis.

For s,t nonzero, the possible translated quartics are exactly those
contained in the original pair: invariance of every such curve under
tau separates the parity restrictions. Thus if Theta(1,1) is nonzero,
the full-support locus in G_m^2 is contained in a finite union of
hyperbolas st=c, since there are finitely many multiplicity vectors
of total m on the fixed list of components. In sole support only
st=1 is possible, not necessarily sufficient. In particular the
crossed sign corners necessarily have residual support. The
coordinate axes have zero Theta but may acquire new translated
components; the fixed-list argument does not apply to them.

For fixed c nonzero define the degree-(a+b) carrier
\[
 K_c=F_+G_+-cF_-G_-.
\]
It is nonzero because its central restriction is fg. The entire
hyperbola family lies on K_c, where the rational map to the
parameter line is rho=-F_+/F_-=-cG_-/G_+ on the open where these
ratios make sense. This is a map componentwise, possibly constant
or undefined on some components; do not silently assume a morphism
or a reduced integral carrier. The equation identity
K_c=F_sG_+-sF_-G_{c/s} holds everywhere. When F_+,F_- are coprime
(which follows for integral F with both parts nonzero), the
intersection with F_s is proper: F_s shares no factor with F_-
or G_{c/s}. Cartier-divisor additivity on V(F_s) gives
\[
 [V(K_c,F_s)]=[V(F_+,F_-)]+[Z_{s,c/s}].
\]
This holds with cycle multiplicities, even if K_c or F_s is not
reduced. The common cycle is the complete intersection of the
two parity parts, not a claim about scheme-theoretic disjointness.
The same construction can be made with G if its parity parts
are coprime. No coprimality is assumed for the earlier hyperbola
necessary condition.

### Cross-parity factors

Set \(A=\gcd(F_+,G_-)\) and \(B=\gcd(F_-,G_+)\) in this
factorization. When both gcds are nonconstant, \(V(A,B)\)
is a proper CI of parity eigenforms and cuts out a balanced
subcycle of the original source. Since \(nq(C)\ne0\) for
\(n>0\) in characteristic zero, at least one gcd is constant
for a hypothetical sole-support source. See the
[crossed-pencil proof](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil).

When both factors have positive degree, write
\(F_+=AP,\ F_-=BQ,\ G_+=BR,\ G_-=AS\). The two equations
along \(st=c\) are rows \((P,sQ)\), \((tS,R)\) applied to
\((A,B)\). Their determinant \(PR-cQS\) is independent of the
position on the hyperbola, and
\[
 K_c=AB(PR-cQS).
\]
Off the determinant the row operation is invertible and the
actual local ideal is \((A,B)\). This identifies the fixed
piece and the locus where further branch contributions can
occur. For the
[endpoint Jacobian transfer](../../arguments/torus/endpoint_jacobian_transfer.md#what-general-nesting-retains),
the outer fiber and \(V(A,B)\) must both have entire translated
cycles on the same reduced support. A single scalar transfer
then requires the ratio of outer to inner generic local
lengths to equal the same number \(N\) on every branch.

## 8. Divisorial branches and a precise remaining problem

The [crossed-pencil specialization](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil)
forces generic residual support on \(st=c\ne0\) whenever the
original cycle has no nonempty balanced subcycle. For a
hypothetical sole-support source this gives generic multiplicity
on \(C\) less than \(m=ab/4\) along \(st=1\). The
[later exact-incidence comparison](../../arguments/torus/sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
uses Chow closedness to show finiteness in the parity-parameter torus
when the original cycle has no nonempty balanced subcycle. The
sole-support specialization also gives a resultant degree bound.

Assume now that the parity parts of \(F\) are coprime, as in the
Cartier comparison in §7, or use \(G\) when its parity parts
are coprime.
Normalize each reduced irreducible component of K_c and retain
its surface multiplicity. Along a prime divisor E mapping onto
a marked quartic, use the DVR valuations of the two sections
in a common local frame. If their orders differ, the order of
F_++sF_- is the minimum for all nonzero s. If their orders agree,
the order can jump at one value s only, namely the residue of
-F_+/F_- if this residue is a nonzero constant in k. This is
just the valuation cancellation rule; it also works with a
vanishing section identically on a carrier component by treating
its order as infinite. Properness excludes both identically zero
on a carrier component when the coprimality hypothesis holds.
Push forward these Cartier divisors under the finite
normalizations with residue-field degrees and carrier weights;
subtract the fixed cycle in section 7 to recover the actual
generic intersection multiplicities.

Under this parity coprimality hypothesis, if the generic
multiplicity on \(C\) along \(st=1\) is \(k<m\) for a
hypothetical sole-support source, then both \(s=1\) and \(s=-1\)
have excess \(m-k\). These excesses require distinct divisorial
branches over \(C\) on the normalization of \(K_1\), assigned
to the two parameter values. The involution \(\tau\) exchanges
the conjugate fibers.

On the open \(F_-G_+\ne0\) of a carrier component the
hyperbola fibers are the fibers of \(\rho\). If \(\rho\) is
nonconstant there, its generic fiber has dimension one.
A fixed marked curve in the open either maps to one scalar
or meets the generic fiber in dimension zero. The finitely
many marked curves therefore cannot account for the generic
curve fiber. In particular, on a component where all four
parity parts are generically nonzero, \(\rho\) is nonconstant:
a constant nonzero value would place the whole component
in one of the proper CIs. This gives a sufficient condition
for generic residual support, with existence of the requisite
component a separate issue.

For the actual determinantal carrier \(K_1\), the remaining
question is whether its normalization and conductor can
accommodate the distinct branches needed to recover the full
multiplicities of the two conjugate fibers.
Use existing [fixed carrier descent and Cartier models](../../arguments/carriers/fixed_carrier_descent_and_cartier_models.md)
and [fixed-surface multiplicity comparisons](../../arguments/torus/fixed_surface_restriction_lifts.md)
before any new carrier classification. Do not infer impossibility
from a conductor or branch-count observation alone. The
[relative Picard-zero chart](relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
applies to its specified invariant carrier and provides a separate
realization comparison.

## 9. Preservation, corrections, and scope

The [crossed-pencil proof](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil)
establishes the generic drop used in §8. The Cartier comparison
and distinct-branch deduction use coprimality of the two parity parts
of a generator. Whether the actual carrier's normalization and
conductor can account for both excesses remains open. Section 4
distinguishes the established residue scalar from the connecting-map
conventions in the generalized-fraction comparison.
