# The linked line in the elliptic section specializes with an embedded point

The [elliptic line section](elliptic_line_and_translated_quartics.md#one-line-and-one-quartic-surface)
gives a flat family of actual \((4,5)\) complete intersections. Its three
translated quartics and its complementary curve of cycle \(8L\) have
flat specializations with matching punctual lengths. The comparison is
inside the original \(\mathbf P^3\). On the collinearity arc the two
punctual modules have different coordinate actions, even after duality.

## The two specializations of the once-link

Work over an algebraically closed field of characteristic zero. Use the
two traits of the [endpoint calculation](elliptic_line_endpoint_limits.md#the-flat-limit-on-the-nodal-arc)
over \(V=k[[s]]\), namely the nodal arc \((\delta,\lambda)=(s,0)\) and
the collinearity arc \((\delta,\lambda)=(s^2-s,s)\). Write \(\mathcal X=V(G,F)\)
for the full relative CI and \(\mathcal T\subset\mathcal X\) for the
flat closure of the three generic quartics. The generic \(\mathcal T\)
is reduced and pure. Let \(\mathcal R\subset\mathcal X\) have ideal
\(\mathscr{Hom}_{\mathcal X}(\mathcal O_{\mathcal T},\mathcal O_{\mathcal X})\)
inside \(\mathcal O_{\mathcal X}\) by evaluation at one. This is the
annihilator of the ideal of \(\mathcal T\), or the ambient colon by that
ideal. It is \(s\)-saturated because \(s\) is regular on
\(\mathcal O_{\mathcal X}\). Hence \(\mathcal R\) is the flat closure of the
generic once-link. That generic link is pure and has cycle \(8L\), by
[CI linkage](spectral_subcycle_linkage.md#deletion-inside-a-specified-actual-complete-intersection).

Put \(H=z^2y-x^3\). On the special fiber \(\mathcal X_0=V(G,Hw^2)\),
the pure hull of \(\mathcal T_0\) is the reduced \((3,4)\) CI \(C=V(G,H)\).
The colon in \(\mathcal X_0\) is the same whether taken against
\(\mathcal T_0\) or \(C\). Every map from the finite-length kernel of
\(\mathcal O_{\mathcal T_0}\twoheadrightarrow\mathcal O_C\) to the pure curve
\(\mathcal O_{\mathcal X_0}\) is zero. The colon against \(C\) is
\(R_*=V(G,w^2)\), by cancellation of the nonzerodivisor \(H\) on the
integral quartic surface \(V(G)\), whose equation is primitive and
linear in \(z\). In particular \(R_*\) is pure.
The inclusion of the specialized relative annihilator in the special
annihilator gives a surjection
\(\mathcal O_{\mathcal R_0}\twoheadrightarrow\mathcal O_{R_*}\).
Off \(p_z=[1:0:0:0]\) the specialized colons agree since the support of
\(\mathcal R_0\) is contained in the closure of the generic line and
\(\mathcal T_0\) meets that line only at \(p_z\). Thus \(R_*\) is the pure
hull of \(\mathcal R_0\), and the kernel is supported at \(p_z\).

The lengths follow from the Hilbert polynomials. Since
\(\omega_{\mathcal X_\eta}=\mathcal O_{\mathcal X_\eta}(5)\), the linkage
sequence has kernel \(\omega_{\mathcal T_\eta}(-5)\) in the map to
\(\mathcal O_{\mathcal R_\eta}\). Serre duality on the pure generic
curve gives
\[
 P_{\mathcal R_\eta}(n)=P_{\mathcal X_\eta}(n)+P_{\mathcal T_\eta}(5-n).
\]
Here \(P_{\mathcal X_\eta}(n)=20n-50\) and the two polynomials of
\(\mathcal T_\eta\) are \(12n-13\) and \(12n-15\). Thus the linked
polynomials are \(8n-3\) and \(8n-5\). The pure \((4,2)\) link \(R_*\)
has polynomial \(8n-8\). Flatness shows that \(\mathcal R_0\) has
embedded length five on the nodal arc and length three on the
collinearity arc, matching the lengths on \(\mathcal T_0\). The special
colon removes the punctual term which the flat complementary family
retains.

## What duality pairs at the endpoint

Let \(B\) be the completed local ring of \(\mathcal X\) at \(p_z\),
\(M=\mathcal O_{\mathcal T,p_z}^{\wedge}\), and \(D=H^1_{\mathfrak m_B}(M)\).
Write \(E_T,E_R\) for the punctual kernels of the two specializations.
With the trait parameter \(s\) and a local dualizing frame fixed, there
are natural identifications
\[
 E_T=D[s],\qquad E_R=\operatorname{Ext}^1_B(M,B)[s]
                       =(D/sD)^\vee,
\]
where the dual is Matlis duality. The first follows from local cohomology
for \(M\xrightarrow{s}M\). Applying \(\operatorname{Hom}_B(M,-)\) to
\(B\xrightarrow{s}B\) identifies the failure of the annihilator to
specialize with the indicated torsion in \(\operatorname{Ext}^1\). The
last equality uses local duality on the two-dimensional Gorenstein ring
\(B\). Intrinsically the first formula uses
\(\operatorname{Tor}^V_1(D,k)\) and the duality formula uses the local
dualizing line. See [special-colon base change](../normal-geometry/source_specialization_and_linkage.md#once-linkage-and-the-special-colon)
and [local duality](../local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers).

The actual lattices distinguish the kernel and the cokernel of
multiplication by \(s\). At \(z=1\), the three branches give an inclusion
\(M\subset N=V[[x]]^3\) via \(y=x^3\mathbf u, w=x^4\mathbf v\).
The coefficient lattice \(M_n\subset V^3\) at \(x^n\) is spanned by
\(\mathbf u^i\mathbf v^j\) with \(3i+4j\le n\), using componentwise
products. Since the three \(v_i(0)\) are distinct, \(\mathbf1,\mathbf v,\mathbf v^2\)
form a basis and \(x^8N\subset M\). The Čech complex on \((s,x)\)
therefore gives
\[
 D=\bigoplus_{n<8}\frac{(M_n\otimes_V k((s)))\cap V^3}{M_n}.
\]
Indeed the Čech numerator is \(M[1/s]\cap M[1/x]\), and
\(M[1/x]=N[1/x]\). The other intersection condition is saturation of
each coefficient lattice in \(V^3\). The ideals \((s,x)\) and
\(\mathfrak m_B\) have the same radical on \(M\).

- On the nodal arc \(u_i=(1-sq_i)^{-1}\). The determinant of
  \(\mathbf1,\mathbf u,\mathbf v\) has order one in \(s\) because the
  evaluations of \(1,q,q^{-1}\) on the distinct nonzero central roots
  are independent. The weight-three lattice spanned by \(\mathbf1,\mathbf u\)
  has torsion quotient of length one in its saturation, and the full-rank
  lattices in weights four and five have determinant ideal \((s)\). The added vectors
  \(\mathbf u^2\) and \(\mathbf u\mathbf v\) in weights six and seven
  reduce to \(\mathbf1\) and \(\mathbf v\), so the determinant ideal stays \((s)\). Hence
  \(D[s]=D=D/sD\) and the two punctual modules are dual in the fixed frames.
- On the collinearity arc one has \(\mathbf u=A\mathbf1+B'\mathbf v\)
  with \(A=(1+s)/(1+s^3)\) and \(B'=s/(1+s^3)\). To see this,
  substitute \(u=(q+1)/q^3, v=u/q\) and use
  \[
  q(q+1)-Aq^4-B'(q+1)
  =-\frac{(q-s)\mathcal H(q,1)}{1+s^3}.
  \]
  In weight three the saturation quotient is \(V/(s)\) in the
  \(\mathbf v\) direction. In weights four and five the lattice already
  spans \(\mathbf1,\mathbf v\). In weights six and seven the
  \(\mathbf v^2\) coefficients of \(\mathbf u^2\) and
  \(\mathbf u\mathbf v\) give respectively \(V/(s^2)\) and \(V/(s)\).
  Multiplication by \(x\) on \(D\) is zero except for the reduction
  \(V/(s^2)\to V/(s)\) from weight six to weight seven. Thus \(x\) kills
  \(D[s]\) but acts nontrivially on \(D/sD\). The differing \(x\)-actions
  exclude Matlis duality between \(E_R\) and \(E_T\) as modules over the
  special embedded curve, even up to a line-bundle twist.

## Comparison with the canonical spectral colon

For the translated triple itself, the normalized first coefficient
\(c_1=(\delta+2\lambda)/(1+\lambda)\) equals \(s\) on **both** traits.
Their central normalized polynomial \(E_0\) is the same. The
[relative image formula](spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect)
therefore gives precisely \(E_0\mathfrak p\) as the canonical special
ideal on each trait. It has length one over the pure curve at the
canonical cusp in the \(w=1\) chart. The actual degree-twelve
closures, and their linked degree-eight curves, have the two different
lengths at \(p_z\) computed above.

The [one-gap canonical model](spectral_subcycle_linkage.md#the-embedded-cusp-point-changes-the-special-residual)
has a length-one version of the same colon direction. When both factors
have a first coefficient equal to a uniformizer up to a unit, the flat
special ideals are \(E_{i,0}\mathfrak p\), each with an embedded cusp
point of length one. In the examples there, taking the special colon
against \(E_{1,0}\mathfrak p\) gives the pure \(E_{2,0}A\). The
complementary factor specializes flatly to \(E_{2,0}\mathfrak p\). In the
[example lifting that comparison from an actual pair](spectral_subcycle_linkage.md#the-discrepancy-can-occur-over-a-family-of-actual-proper-pairs),
each canonical factor has first coefficient \(\pm s\) and both boundary
terms occur at the canonical cusp in the \(w=1\) chart. The actual
linked pieces of that example both stay pure. Here the defects are
already present in the actual link in \(\mathbf P^3\) at \(p_z\), and
their lengths depend on the trait. The two calculations identify the
same difference between the special colon and the flat complementary
curve, with distinct embedded sources for it. Transferring the punctual
modules between the constructions would require a separate comparison.

The [fixed-cycle sheared CI](actual_ci_chow_deformation_geometry.md#identical-chow-cycles-with-different-actual-source-differentials)
gives a different source comparison. Linking its fixed reduced quartet
\(Y=V(P,Q)\) gives \(I_\tau:I_Y=(P^2+\tau HQ,Q^2,PQ)\) by the regular
sequence \(P,Q\): first \(I_\tau:Q=(P^2,Q)\), then a remaining class \(bQ\)
annihilates \(P\) exactly when \(b\in(P,Q)\). The relative colon commutes
with specialization, since the marked quartet is a constant complete
intersection, but its generic transverse algebra changes from
\(k(C)[p,q]/(p^2,q^2,pq)\) to \(k(C)[p]/(p^3)\) at the generic point
of each component \(C\) when \(\tau\) becomes nonzero. Its residual
cycle is fixed.
