# Which intersections of the endpoint curves are actual orbits?

Over an algebraically closed field of characteristic zero let the **whole**
cycle of a proper homogeneous pair of degrees \(a\le b\) in \(\mathbf P^3\) be
\[
 [Z]=\sum_p n_p[C_p],\qquad
 C_p=[s^4:s^3t:U_p st^3:V_p t^4],\qquad
 \sum n_p=ab/4.
\]
Use \(T=\{[1:U:V]:UV\ne0\}\) in the paired Chow plane. The homogeneous
spectral form is \(\prod_p(V_p A-U_p B)^{n_p}\), up to scale, and
\(q_p=U_p/V_p\). Allow just one \(p\). Put \(n_p=0\) at unused points.
The question is whether \(M_1=\sum_p n_p q_p\ne0\) forces another
mark, or even a nonempty subcycle of moment zero.

There are two distinct issues with selecting a pair of weight components.
Their intersection can have extra points, and their local intersection
numbers can differ from \(n_p\). The **schemes** forced by the two equations
at the two ends of a moving orbit address both issues. One fiber length
at each end detects membership. Interpolation on their infinitesimal
neighborhoods gives an exact test for how many copies survive. A separate
[homogeneous section bound](orbit_mark_forcing.md) can force another
orbit using information at just one point. The
[bound (14) using the extreme factors](orbit_resultant_bounds.md#forcing-a-contribution-outside-a-proposed-list)
requires no local lengths of the actual CI. It can
[give zero on an actual pair](orbit_endpoint_examples.md#a-change-of-thickening-with-fixed-cycle).
Both general questions remain open.

For a singleton, scaling \(y,w\) reduces to \(C_{1,1}\).
[Djaljapayan, Theorem 1.1](https://arxiv.org/pdf/2612.26121#page=2)
already forces \(a\ge5\) in this case. [Hellus–Hübl, Theorem 1.2](https://arxiv.org/pdf/1312.7661#page=4)
constrains the two extreme gcds. The argument below works in arbitrary
degrees and keeps the scheme structures along those factors. A
calculation with a quartic generator tests the mechanism on multiple
orbits.

## Keep the two ends of the same parameter

Restrict \(F,G\) to \([1:r:r^3U:r^4V]\), divide each by its least power
of \(r\) and homogenize in \([s:t]\), \(r=t/s\). Write \(f,g\) for the
result, of degrees \(d,e\) in that parameter, and \(D=d+e\).
These degrees are the respective weight widths. We use \(d,e>0\).
This follows when \(M_1=\sum n_p q_p\ne0\) by the
[eigenform argument](orbit_mark_forcing.md#why-small-eigenforms-survive).
For arbitrary pairs one may always replace \(f,g\) by \(tf,sg\) here
and use the new degrees throughout. This padding has disjoint zeros,
leaves the punctured family unchanged and keeps a nonzero equation
at the generic point of each end.

Let \(R=k[U^{\pm1},V^{\pm1}]\). The curve
\[
 Y=V(f,g)\subset T\times\mathbf P^1
\]
is a complete intersection. Over \(st\ne0\) the substitution is an
isomorphism onto the coordinate torus of \(\mathbf P^3\), and neither
whole endpoint surface belongs to \(Y\). Thus there is no common
divisor. Take the following unions of primary components, including
their generic scheme structures, by contracting from generic points.

* \(X\) is the closure from \(st\ne0\). The support assumption gives
  the disjoint union \(X=\coprod X_p\) with reduced components
  \(\{p\}\times\mathbf P^1\).
* \(W=W_0\amalg W_\infty\) consists of the components of the unsaturated
  pair over \(t=0\) and \(s=0\), respectively. To compute \(W_0\), take every prime
  factor \(H\) of \(\gcd(f(1,0),g(1,0))\) in \(R\), localize the
  two equations at \((H,r)\), contract and intersect. Use the reverse
  variable at infinity. This construction needs no list of actual marks.

All three pieces are pure Cohen–Macaulay curves when nonempty, by
unmixedness and contraction. The endpoint schemes are finite over \(T\)
since an endpoint parameter is nilpotent there. Their generic lengths
are the exponents in the orbit resultant, added if a prime occurs at
both ends. Indeed the degree-\((D-1)\) Sylvester matrix presents
the pushforward of \(\mathcal O_Y(D-1)\) by the Koszul sequence.
At a height-one prime of \(R\), only the finite endpoint pieces remain,
and the order of the determinant is the length over that DVR. Thus
a resultant can detect an entire curve of candidates while forgetting
a whole orbit above one of its points.

Projection \(X_p\to\mathbf P^1\) is finite flat. A fixed power of the
maximal ideal \(\mathfrak m_p\subset R\) kills its structure sheaf,
and purity gives torsion-freeness over the parameter. Consequently
\[
 B_p=(\operatorname{pr}_2)_*\mathcal O_{X_p}
     \simeq\bigoplus_{\nu=1}^{n_p}\mathcal O(\beta_{p\nu}),
 \qquad \beta_{p\nu}\ge0.
\]
Indeed it is a quotient of a constant finite algebra, and the rank
is the generic length of the original CI. The splitting is as a bundle.
The quotient map and its algebra structure matter as well.

## The interpolation formula

For \(j\ge D-2\) use only the two endpoint schemes to form
\[
 E_j=\operatorname{coker}\left(
 R[s,t]_j\longrightarrow H^0(W_0,\mathcal O(j))
           \oplus H^0(W_\infty,\mathcal O(j))\right).
\]
Here \(\mathcal O(j)\) is from the parameter line. In the endpoint charts
one evaluates a single binary form and its reversal. There are natural
\(R\)-module identifications, after fixing volume forms,
\[
 E_j^\vee=H^0(X,\mathcal O_X(D-2-j)),\qquad
 \ell_p E_{D-2+h}=\sum_\nu\max(\beta_{p\nu}+1-h,0)
 \quad(h\ge0),                                             \tag{1}
\]
where the dual is over \(k\). In particular the defects have finite
length. Their successive drops are
\[
 T_p(h):=\ell_p E_{D-2+h}-\ell_p E_{D-1+h}
        =\#\{\nu:\beta_{p\nu}\ge h\},\qquad T_p(0)=n_p.       \tag{2}
\]
The lengths of the endpoint *fibers* at \(p\) will be denoted \(s_0(p)\)
and \(s_\infty(p)\). Then
\[
 \begin{array}{ll}
 n_p=0 &\Longrightarrow\ s_0(p)+s_\infty(p)\le\max(d,e),\\[2mm]
 n_p>0 &\Longrightarrow\ s_0(p)+s_\infty(p)=D+\max_\nu\beta_{p\nu}.
 \end{array}                                                \tag{3}
\]
For an unused point where neither specialized equation is identically
zero the upper bound improves to \(\min(d,e)\). In particular a combined
fiber length greater than \(\max(d,e)\) forces a whole actual orbit,
and the entire interval strictly between that maximum and \(D\) is excluded.

**Proof.** The two unions are residual to each other in the Gorenstein
curve \(Y\). This can also be checked at generic points, since in a
pure curve an element vanishing at every generic stalk is zero.
Use the local proof of the [Noether linkage sequence,
Franco–Kleiman–Lascu, (2.1.1) and (2.3.2)](https://arxiv.org/pdf/math/0003075#page=3).
Their Setup (2.2) assumes completeness. Here the ambient space is
open, so apply adjunction locally. Its canonical bundle is
\(\mathcal O(-2)\), hence \(\omega_Y=\mathcal O_Y(D-2)\).
By [duality for the closed immersion](https://stacks.math.columbia.edu/tag/0ATZ)
\(\iota:X\hookrightarrow Y\) of equal-dimensional CM schemes,
\(\iota_*\omega_X=\mathcal H om_Y(\iota_*\mathcal O_X,\omega_Y)\).
The annihilator of the ideal of \(X\) in \(Y\) is the ideal of \(W\)
there, giving
\[
 0\longrightarrow\omega_X(j+2-D)
 \longrightarrow \mathcal O_Y(j)\longrightarrow\mathcal O_W(j)
 \longrightarrow0.
\]

In the Koszul resolution the middle twists \(j-d,j-e\) are at least
\(-1\). Since \(T\) is affine, higher cohomology of either middle term
vanishes and there is no cohomology above degree one in this resolution's
line bundles. Thus binary forms surject onto \(H^0(Y,\mathcal O_Y(j))\)
and \(H^1(Y,\mathcal O_Y(j))=0\). The cokernel is
\(H^1(X,\omega_X(j+2-D))\). [Duality on the proper CM curve](https://stacks.math.columbia.edu/tag/0E31) \(X\)
gives (1), compatibly with multiplication by regular functions from
\(T\) and by binary linear forms. This proves (2).

For (3), on reduction modulo \(\mathfrak m_p\) the target of evaluation
is the disjoint union of two jets on a projective line. Ordinary binary
interpolation gives
\[
 \dim_k E_j/\mathfrak m_p E_j
 =\max(0,s_0(p)+s_\infty(p)-j-1).
\]
At an actual mark, compare the last nonzero \(j\) with (1) by Nakayama.
Else at least one specialized polynomial is nonzero. Its zero divisor
contains both jets, giving the stated upper bounds.

The full pencil retains more. For a linear form \(L\) cutting
\(\lambda\in\mathbf P^1\), multiplication gives a surjection
\(E_{D-2}\to E_{D-1}\). Its kernel is the \(k\)-linear dual of the
fiber algebra with its natural \(R\)-action, so
\[
 \ker(L) \simeq H^0(X_\lambda,\mathcal O_{X_\lambda})^\vee. \tag{4}
\]
Indeed the dual map is multiplication from \(H^0(X,\mathcal O_X(-1))\)
to \(H^0(X,\mathcal O_X)\). Flatness and \(H^1(B_p(-1))=0\) give
the assertion. Taking the annihilator in \(R\) recovers the actual
ideal of this slice, including at either limit.

### The full algebra bundle from the pencil

Put \(B=\bigoplus_p B_p\). Write \(E_0=E_{D-2}, E_1=E_{D-1}\) and use \(k\)-linear duals. For basis \(s,t\)
of binary forms let \(\mu_s,\mu_t:E_0\to E_1\) denote multiplication.
There is an \(R\)-equivariant evaluation resolution
\[
 0\longrightarrow E_1^\vee\otimes\mathcal O(-1)
 \xrightarrow{t\mu_s^\vee-s\mu_t^\vee}
 E_0^\vee\otimes\mathcal O\longrightarrow B\longrightarrow0.
\]
This is the projective-line diagonal resolution ([Beilinson,
1978, §4](https://www.mathnet.ru/eng/faa2009)); it can be checked
on each summand \(\mathcal O(\beta)\), \(\beta\ge0\) by the exact
evaluation sequence for binary forms of degree \(\beta\).
The sheaf annihilator of this recovered module over
\(R\otimes\mathcal O_{\mathbf P^1}\) is the entire
embedded ideal on \(T\times\mathbf P^1\), not merely the fiberwise
support. The corresponding quotient of \(R\otimes\mathcal O\) recovers
the algebra and the unit.

**Recovery of the homogeneous equations.** The embedded schemes
\(W_0,W_\infty\) and \(D\) thus determine the whole homogeneous ideal
when the support is entire. Put \(\beta_*=\max_{p,\nu}\beta_{p\nu}\),
readable from (2). For any degree-\(c\) homogeneous \(P\), test
\[
 P(1,\lambda,\lambda^3 U,\lambda^4 V)\in\operatorname{Ann}_R\ker(L_\lambda)
\]
at \(4c+\beta_*+1\) distinct \(\lambda\in k^\times\), where
\(L_\lambda=t-\lambda s\) acts as in (4). Indeed the substitution,
homogenized to degree \(4c\) in \(s,t\), is a section of
\(\bigoplus_p B_p(4c)\). Passing every test means it vanishes on
more fibers than the degree of every summand, hence identically.
Conversely vanishing on the punctured chart suffices by flatness.
Purity and the absence of boundary components extend that vanishing
to \(Z\), whose CI ideal is saturated. Thus these are exactly the
linear conditions for membership in \((F,G)_c\). The same
\(4b+\beta_*+1\) parameters suffice to recover the degree-\(a,b\)
spaces, which generate the ideal.

The input here includes the two primary unions **in the product**
before removal of endpoint components. It is stronger than knowing
the two special fibers of \(X\). It also differs from prescribing the
[two families of plane sections through the endpoint lines](chow_endpoint_spectral_module_and_cores.md#3-global-joint-recovery-in-terms-of-two-cores).

## Testing a proposed multiplicity without computing the full family

Fix \(k_0\ge1\). Compute the drop (2) at \(h=0\) after tensoring **both**
endpoint evaluation cokernels with \(R/\mathfrak m_p^{k_0}\).
Denote this difference of dimensions by \(\Delta_p(k_0)\). Then
\[
 \boxed{\quad n_p\ge k_0\quad\Longleftrightarrow\quad
                         \Delta_p(k_0)\ge k_0.\quad}         \tag{5}
\]
The required input consists of the two contracted endpoint schemes
modulo \(\mathfrak m_p^{k_0}\). Contract before truncating.

To see this, dualize the two reductions in (1). Their difference
is the rank of evaluation of global sections of
\(L_{k_0}=\operatorname{Ann}_{B_p}\mathfrak m_p^{k_0}\) at a general
parameter. Indeed it is \(h^0(L_{k_0})-h^0(L_{k_0}(-1))\).
This rank is at most \(n_p\). If \(\ell\) is the generic nilpotence
index of \(\mathfrak m_p\) in \(B_p\), then
\(\mathfrak m_p^\ell B_p=0\) everywhere by torsion-freeness.
For \(\ell\le k_0\) the rank is \(n_p\). Otherwise the image
\(\mathfrak m_p^{\ell-k_0}B_p\) is generated by global sections,
lies in \(L_{k_0}\), and has rank at least \(k_0\) by the strictly
decreasing powers in the generic local algebra. This proves (5)
without assuming constant Hilbert function. At an unused point both
defects are zero.

For an auxiliary intersection, account separately for any components
on the boundary. On the interior, take a proposed effective zero-cycle
\(\sum k_p[p]\) with \(\sum k_p>0\) and \(\sum k_p q_p=0\).
Test (5) at each positive coefficient. All tests pass exactly when
this proposal is a subcycle. No embedding of the proposed auxiliary
scheme in a general slice is required.

## What is intrinsic and what uses all of projective space

The numbers \(d,e\), the endpoint curves and their thickenings can change
with the displayed generators. But \(X\) is the schematic closure of the
same punctured scheme in a fixed product. Consequently the indexed
modules \(E_{D-2+h}\), their multiplication pencil, the excess in (3)
at actual points and the truncated tests (5) are invariant under generator
changes, up to the choice of duality frames. Even the local lengths of
the common coefficient scheme are intrinsic to the ideal. Expanding
a homogeneous generator change expresses its coefficients in the
old coefficient ideal and the inverse gives equality. Varying the
thickening while retaining the cycle is different.

The linkage calculation uses exactly **verticality on the coordinate
torus**. A moving residual curve there invalidates the finite vertical
description of \(X\). A residual curve in a coordinate plane can be
invisible there. For example set \(H=z^2y-x^3,\ K=z^3w-x^4\) and take
\[
 F=z^{a-3}H+x^{a-4}K,\qquad
 G=z^{b-4}K+x^{b-a}F,\qquad b\ge a+2,\quad a\ge5 .
\]
On \(z=1\) these generate \((H,K)\), with one reduced orbit. At \(z=0\)
both are pure powers of \(x\) up to sign. This is a proper pair with a
residual line there. Write \(h=U-1,\ k'=V-1\), \(d=a-3,\ e=b-4\).
The zero chart gives \(W_0=\varnothing\). At \(u=1/r\) the reversed
ideal is \((k'+u^d h,u^{d+e}h)\), so \(W_\infty\) has ideal
\((k'+u^d h,u^{d+e})\). The single orbit has \(s_\infty=D\)
and the torus calculation gives just one copy. The
global check \(4\sum T_p(0)=ab\) fails. When the coordinate-torus
intersection is vertical, this equality excludes **every** boundary
curve by Bézout, and purity excludes any additional isolated support.

For the [actual homogeneous restriction](orbit_mark_forcing.md) the
absence of boundary components is also used to turn nonmembership
in the two-generator ideal into a nonzero action at some orbit.
[Examples and checks](orbit_endpoint_examples.md) exhibit both sorts of
information loss.

The [longitudinal parameter and one-sided covers](longitudinal_parameter_and_one_sided_covers.md) extract the fields of the moving embedded ideals from this endpoint pencil (not from the pencil kernels themselves), compare the two physical charts by nilpotent transport, and use actual CI socle degrees to test one-sided compression. For the minimal extra-ramification cover, the [two-row remainder test](longitudinal_recurrence_and_sheet_descent.md) identifies the precise embedded descent condition, including the other sheets at each special target.

The [one-end two-cut test](orbit_endpoint_root_survival.md) recovers the generic length at a prescribed mark from two local intersection lengths in the raw family; it cancels the vertical curve contributions without requiring the full saturated endpoint fibers or the extreme forms alone to specify the algebra.

The [joint coefficient-ideal upper bound](orbit_positive_summand_bound.md)
uses the top splitting degree and plane multiplicity for singleton pairs.
The [first-order relation bundle](orbit_tangent_attachment_reconstruction.md)
retains the actual vertical attachments before truncation and reconstructs
the tangent of a generically curvilinear singleton by residual linkage.

The [weighted cutoff and regular-end duality](weighted_endpoint_conductor_cutoffs.md) compare the saturated fiber monomial degrees with the full projective conductor, independently of the positive-rank estimate; they apply to whole arrangements. The [fixed endpoint curve contact test](weighted_endpoint_curve_contact.md) recovers the quartic–quintic multiplicities using the weighted cutoff and primitive normal rows.

For a distinct elimination route rather than endpoint-fiber interpolation, see the [moving orbit resultant](moving_orbit_resultant.md): the pole correction and separated endpoint divisors recover the whole paired cycle, not the complete local primary algebras.

The [linked horizontal quadric trace comparison](horizontal_quadric_trace_lattices.md) retains the actual two endpoint ideal lattices and torsion-residual extension, with normal jet ranks from the same coefficient intervals. It does not imply that one extreme must be vertical.
