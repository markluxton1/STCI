# Residue moments and the paired transverse spectrum

**Status (2026-11-23):** focused deductions from the accepted
spectral–Jacobian identity, relative CI residue duality and finite-source
filtration. **Independent review (2026-11-23):** correctness reconstructed
the Laurent tower, finite extraction, layer bounds, collision recovery and
actual quartic controls, including later deductions. Separate geometry and
generalizations reviews checked the interpretation and broader consequences;
editorial, primary-literature and research-picture reviews checked the
explanation, classical overlap and affected current accounts. The mechanism is
classical trace/residue and Newton theory; this note makes their joint
transverse-coordinate application explicit. It proves neither universal
first-moment vanishing nor an unrestricted STCI exclusion.

## 1. Three coordinate systems that must be distinguished

Work over an algebraically closed field of characteristic zero. Let
\(J=(F_a,G_b)\) be a proper homogeneous complete intersection with entire
fundamental cycle
\[
 [Y]=\sum_i n_i[C_{[W_i:U_i:V_i]}],\qquad
 C_{[W:U:V]}=[Ws^4:Ws^3t:Ust^3:Vt^4],
 \quad n_i>0,\quad ab=4m,\quad m=\sum_i n_i,
\]
where \(W_iU_iV_i\ne0\). Distinct indices denote distinct support curves.
Put
\[
 A=x_1x_2,\quad B=x_0x_3,\quad C_4=x_1^4,\quad D=x_0^3x_3.
\]
The affine *linear* transverse coordinates are
\[
 \xi_i=U_i/V_i,\qquad \rho_i=W_i/V_i.
\]
The cubic quotient character used in the
[spectral–Jacobian bridge](spectral_jacobian_first_jet_bridge.md#1-set-up-and-the-two-intrinsic-quotient-characters)
is instead
\[
 \eta_i=U_i^2/(W_iV_i)=\xi_i^2/\rho_i.
\]
Thus \((\xi,\rho)\) and \((\xi,\eta)\) are both torus coordinates, but
\(\eta\) is not the second affine linear coordinate of
\([W:U:V]\). Neither pair denotes the section coordinates
\(x_1/x_0,x_2/x_0\) in (CHN8)–(CHN10) of the
[section-norm account](chow_arrangement_moments.md#multiplication-matrices-and-all-transverse-moments).

Every translate avoids \(L=V(x_0,x_3)\). The accepted finite-flat projection
makes \(E=S/J\) finite free of rank \(ab\) over
\(T=k[x_0,x_3]\). Over \(K=k(x_0,x_3)\), define commuting elements
\[
 X=A/B,\qquad R=C_4/D\quad\text{in }E_K.
\]
Their residue values on component \(i\) are exactly \(\xi_i,\rho_i\).
They are units, since those residue values are nonzero. The corresponding
cubic character is \(X^2R^{-1}\), whose ambient expression is
\(x_0x_2^2/(x_1^2x_3)\).

## 2. The joint residue tower

Write \(M_{ij}=F_iG_j-F_jG_i\), and let
\(\mathcal R=\operatorname{Res}_{F,G}:E\to T\) be the relative residue,
oriented by \(dx_1\wedge dx_2\). Extend it to \(E_K\).
The accepted identities are
\[
 \operatorname{Tr}_{E/T}(h)=\mathcal R(hM_{12}),
 \qquad AM_{12}=2BM_{03}\quad\text{in }E.
 \tag{R1}
\]
The second identity requires the full translated-cycle hypothesis;
it is not an identity for arbitrary containing pairs.
The trace/residue and base-change inputs have algebraic forms in
[Stacks, Lemma 49.12.4](https://stacks.math.columbia.edu/tag/0BWH) and
[Proposition 49.13.2](https://stacks.math.columbia.edu/tag/0FKD).

Define Laurent moments
\[
 \mu_{r,s}=\sum_i n_i\xi_i^r\rho_i^s,\qquad r,s\in\mathbf Z.
\]
Then
\[
 \boxed{\mu_{r,s}=\tfrac14\mathcal R(X^rR^sM_{12})
 =\tfrac12\mathcal R(X^{r-1}R^sM_{03}).}
 \tag{R2}
\]
For the first equality, filter each generic local Artinian factor by a
composition series. Multiplication by \(X^rR^s\) acts on every residue-field
quotient by \(\xi_i^r\rho_i^s\); that field has degree four over \(K\),
and its number of occurrences is \(n_i\). Trace additivity gives
\(4\mu_{r,s}\). The second equality follows from (R1) and invertibility
of \(B,X,R\) over \(K\). This proof retains arbitrary CI nilpotents.

In particular, for \(r,s\ge0\),
\[
 \boxed{\mathcal R(A^rC_4^sM_{03})
       =2B^rD^s\mu_{r+1,s}.}
 \tag{R3}
\]
At \(r=s=0\), this is precisely
\(M_1=\mu_{1,0}=\mathcal R(M_{03})/2\), not a different obstruction.
For the cubic coordinate the dictionary is the integral reindexing
\[
 \sum_i n_i\xi_i^r\eta_i^s=\mu_{r+2s,-s}.
 \tag{R4}
\]

Equivalently, as a formal power series in \(z,w\),
\[
 \begin{aligned}
 \tfrac14\mathcal R\!\left(
   \frac{M_{12}}{(1-zX)(1-wR)}\right)
  &=\sum_{r,s\ge0}\mu_{r,s}z^rw^s\\
  &=\sum_i\frac{n_i}{(1-z\xi_i)(1-w\rho_i)},\\
 \tfrac12\mathcal R\!\left(
   \frac{M_{03}}{(1-zX)(1-wR)}\right)
  &=\sum_{r,s\ge0}\mu_{r+1,s}z^rw^s.
 \end{aligned}
 \tag{R5}
\]
The residues in (R2) and (R5) can be computed from the actual equations
using their finite multiplication algebra. They remember the cycle and its
multiplicities, but not the shape of each local nilpotent algebra.

## 3. A finite normal-layer extraction extending the first-jet formula

Write \(b_0=x_0,b_3=x_3,x=x_1,y=x_2\), and decompose the actual equations
by degree in \((b_0,b_3)\):
\[
 F=\sum_{i\ge0}f_i,\qquad G=\sum_{i\ge0}g_i.
\]
The binary leading forms \(f_0(x,y),g_0(x,y)\) have no common projective
zero, so their common affine zero is the origin. Set
\[
 F_\epsilon=\sum_i\epsilon^if_i,
 \quad G_\epsilon=\sum_i\epsilon^ig_i,
 \quad N_\epsilon=\epsilon^{-2}
  (\partial_{b_0}F_\epsilon\partial_{b_3}G_\epsilon
   -\partial_{b_3}F_\epsilon\partial_{b_0}G_\epsilon).
 \tag{R6}
\]
This is a polynomial in \(\epsilon\): both derivatives of \(f_0,g_0\)
vanish. By the chain rule,
\(N_\epsilon=M_{03}(\epsilon b_0,x,y,\epsilon b_3)\).

For \(r,s\ge0\), put \(H=(xy)^rx^{4s}\) and \(e=2r+4s\). Then
\[
 \boxed{
 2B^rD^s\mu_{r+1,s}
 = [\epsilon^e]\operatorname{Res}_{0}
   \frac{H N_\epsilon}{F_\epsilon G_\epsilon}\,dx\wedge dy .}
 \tag{R7}
\]
Here \(\operatorname{Res}_0\) means formal expansion about the special
binary fiber, not a local residue at the fixed origin for nonzero
\(\epsilon\). It has a concrete finite meaning: expand the two
denominators geometrically about \((f_0,g_0)\), retain terms through
\(\epsilon^e\), and take the ordinary Grothendieck residues for the
resulting ordered powers of \((f_0,g_0)\). No roots of the full equations
are required. This is the classical deformation and expansion mechanism of
[Cattani–Dickenstein–Sturmfels, §1 (1.12), (1.17), (1.20)](https://arxiv.org/html/alg-geom/9404011v1).

To prove (R7), after inverting \(\epsilon\) change fiber variables to
\(x=\epsilon X_1,y=\epsilon X_2\). Homogeneity gives factors
\(\epsilon^a,\epsilon^b\) from the equations,
\(\epsilon^{a+b-2}\) from \(N_\epsilon\),
\(\epsilon^e\) from \(H\), and \(\epsilon^2\) from the differential.
Thus the relative residue is exactly
\(\epsilon^e\mathcal R(HM_{03})\). Finite-free residue base change
extends the identity across \(\epsilon=0\). Extracting the coefficient
and applying (R3) proves the formula.

The coefficient of \(\epsilon^j\) in \(N_\epsilon\) uses pairs of layers
\(f_i,g_k\) with \(i,k\ge1\) and \(i+k=j+2\). Therefore (R7) uses only
\[
 \boxed{f_0,\ldots,f_{e+1},\quad g_0,\ldots,g_{e+1}.}
 \tag{R8}
\]
The denominator expansions need only layers through \(e\). This is a
sufficient bound, not a claim of minimal depth. Directly tracing
\(A^{r+1}C_4^s\) gives the existing bound \(e+2\); (R8) saves one layer
on the translated-cycle incidence by using its Jacobian identity.

For \(e=0\), write
\(f_1=b_0p+b_3q\), \(g_1=b_0r_1+b_3s_1\). Formula (R7) reduces to
\[
 2M_1=\operatorname{Res}_{f_0,g_0}(ps_1-qr_1),
\]
the accepted first-jet pairing. Higher moments generally require higher
normal layers; there is no assertion that all are first-jet invariants.
With varying \(f_0,g_0\), these expressions are regular on their
binary-resultant open, allowing resultant denominators. Fixing the leading
forms gives polynomial expressions in the remaining source coefficients.

Negative indices in (R2) are computed in the generic algebra. Inverting
\(X\) or \(R\) does not extend across the binary special fiber, where
\(x,y\) are nilpotent; consequently (R7)–(R8) assert no corresponding
finite-layer bound for arbitrary Laurent indices.

## 4. From moments to the spectral form and the full paired form

The quadric spectral form is
\[
 H_Z(A,B)=\prod_i(A-\xi_iB)^{n_i}.
\]
Its affine version \(h(t)=H_Z(t,1)\) is recovered from
\(\mu_{1,0},\ldots,\mu_{m,0}\) by Newton identities. Explicitly, if
\(h(t)=\sum_{j=0}^m(-1)^je_jt^{m-j}\), then \(e_0=1\) and
\[
 je_j=\sum_{k=1}^j(-1)^{k-1}e_{j-k}\mu_{k,0}.
\]
In particular \(e_1=M_1\). This records the weighted distribution of
\(\xi\), while forgetting how the second coordinate is attached.
Combining Newton with (R8), the \(j\)-th coefficient of \(H_Z\) uses
source layers only through \(2j-1\); the entire \(H_Z\) uses layers
through \(2m-1\). These are sufficient bounds on the full translated
incidence, with absent source layers understood as zero.

For the homogeneous transverse Chow polynomial
\(\mathcal C_Z(X,Y,Z_0)=\prod_i(W_iX+U_iY+V_iZ_0)^{n_i}\),
the paired polynomial is
\[
 P(S,T,Z)=\prod_i(S+T\xi_i+Z\rho_i)^{n_i}
 =\frac{\mathcal C_Z(Z,T,S)}{\mathcal C_Z(0,0,1)}.
\]
Its degree-\(\le m\) coefficients are recovered from mixed moments of
total degree at most \(m\) using
\[
 \log P(1,T,Z)=
 \sum_{r+s>0}\frac{(-1)^{r+s-1}}{r+s}
   {r+s\choose r}\mu_{r,s}T^rZ^s.
 \tag{R9}
\]
Exponentiate and discard terms of degree greater than \(m\).
This mixed-moment reconstruction is the weighted two-variable case of
[Cattani–Dickenstein–Sturmfels, §5 (5.4)–(5.9)](https://arxiv.org/html/alg-geom/9404011v1).
The generic finite-algebra determinant is \(P(S,T,Z)^4\), the uncentered
version of (CHD4) in the
[existing paired determinant account](chow_arrangement_moments.md#a-two-operator-determinant-recovers-the-full-transverse-chow-polynomial).
Thus (R2)–(R9) add a residue extraction route to that accepted norm
dictionary, rather than a new determinant recognition theorem.

### The shifted residue tower also resolves spectral collisions

The \(M_{03}\) probes in (R3) give only positive \(\xi\)-powers.
Nevertheless they alone determine the full paired cycle; the missing pure
\(\rho\)-moments need not be supplied independently. In fact the finite set
\[
 \nu_{r,s}:=\mu_{r+1,s},\qquad r,s\ge0,\quad r+s\le m
 \tag{R9a}
\]
suffices. First recover \(h(t)\) by Newton from
\(\nu_{0,0},\ldots,\nu_{m-1,0}\). Let its distinct roots be
\(\lambda_1,\ldots,\lambda_d\), with multiplicities \(N_j\).
Let \(\ell_j(t)=\sum_{r=0}^{d-1}c_{jr}t^r\) be the Lagrange polynomial
equal to one at \(\lambda_j\) and zero at the other distinct roots.
Since \(\lambda_j\ne0\),
\[
 \sum_{\xi_i=\lambda_j} n_i\rho_i^s
 =\lambda_j^{-1}\sum_{r=0}^{d-1}c_{jr}\nu_{r,s}.
 \tag{R9b}
\]
For \(1\le s\le N_j\), every index used satisfies
\(r+s\le d-1+N_j\le m\). Newton identities recover the degree-\(N_j\)
polynomial \(\prod_{\xi_i=\lambda_j}(t-\rho_i)^{n_i}\).
Doing this for every group recovers every paired point and its multiplicity,
even when distinct curves have the same quadric parameter. This is a
cycle reconstruction, with no assumption of distinct \(\xi_i\).

For comparison, in the existing
[paired interpolation form](spectral_interpolation_and_polar_saturation.md#2-kh-is-a-partial-fraction-interpolation-function),
\(1/u_i=\rho_i/\xi_i\), so the residue of \(K(t,1)/h(t)\) at
\(\lambda_j\) is just
\(\lambda_j^{-1}\sum_{\xi_i=\lambda_j}n_i\rho_i\).
Thus \((H,K)\) retains the **first** second-coordinate moment in each
spectral group; the higher moments above resolve exactly the collision
information it forgets. This does not replace source ideal membership or
the actual norm condition. Nor is (R8) a uniform improvement of the direct
depth bound for every paired coefficient: its indices and the additional
interpolation steps must be retained.

### A degree bound for recovering paired marks from Chow polars

For an actual proper \((a,b)\) CI in the setting of §1, put
\(R=\lfloor\min(a,b)/3\rfloor\). The
[quadric ruling bound](canonical_quadric_pencil_geometry.md#what-the-same-two-ci-equations-add)
allows at most \(R\) distinct support quartics over each spectral mark.
Let \(N_q\) be the multiplicity of \(q\) in \(h(T)=H_Z(T,1)\). Then
\(h\), together with the coefficients through order
\[
 J=\max_{q\colon h(q)=0}\min(N_q,2R-1)
\]
in \(s\) of the normalized paired Chow polynomial
\[
 P(T,-1,-s)=\prod_i(T-\xi_i-s\rho_i)^{n_i},
\]
determines the full weighted paired cycle. The order counts coefficient
polynomials in \(T\), each retaining all its coefficients.

For \(j\ge1\), the coefficient of \(s^j\) in the formal logarithm over
\(k(T)\) of
\(P(T,-1,-s)/h(T)\) is
\[
 -\frac1j\sum_i\frac{n_i\rho_i^j}{(T-\xi_i)^j}.
\]
At \(T=q\), the coefficient of \((T-q)^{-j}\), multiplied by \(-j\),
gives the moment \(\sum_{\xi_i=q}n_i\rho_i^j\). Its order-zero moment is
\(N_q\). Newton identities recover the multiset in this group from the
first \(N_q\) positive-order moments. Alternatively, if two groups of at
most \(R\) distinct values agree through order \(2R-1\), subtract their
weights on the union of their values. There are at most \(2R\) distinct
values, so the Vandermonde equations starting at order zero force every
weight difference to vanish. Characteristic zero lets us read the integer
weights from their values in \(k\). Either bound suffices at each \(q\).

For \(\min(a,b)\le5\) one recovers the known first-polar result. In larger
degrees the bound exploits the number of distinct supports allowed on each
quadric even when its cycle multiplicity \(N_q\) is large. The recovery
concerns the weighted cycle. The equation ideal still carries the local
multiplication of the thickening.

#### First polars can coincide on different actual cycles

For \(c\in k^\times\), take the \((8,8)\) pair
\[
 F_c=x_1^8-c^2x_0^6x_3^2,\qquad
 G_c=x_2^8-c^{-2}x_0^2x_3^6.
\]
Their restrictions to \(L\) are coprime, so the pair is proper. On a
translate with \(W=1\), the two equations become \(\rho^2=c^2\) and
\(\xi^8/\rho^2=c^{-2}\). Thus the pair contains sixteen distinct
quartics, one for each \((\xi,\rho)\) with \(\xi^8=1\) and \(\rho=\pm c\).
They exhaust the Bézout degree \(64\), each with multiplicity one.
Every \(c\) gives \(H_Z=(A^8-B^8)^2\) and the first paired polar \(K=0\),
since the two values of \(\rho\) over each mark sum to zero. The second
moment over each mark is \(2c^2\), so choosing different \(c^2\) gives
different actual paired cycles with the same \((H_Z,K)\) in fixed ambient
coordinates. The family is obtained by diagonal scalings of \(x_1,x_2\)
that preserve \(\xi\). Two positive polar orders suffice by the degree
bound and one is insufficient in these coordinates.

Independent reconstruction checked the logarithmic pole extraction,
the ruling, Newton and Vandermonde bounds, and the degree exhaustion
and second moments in the two-position example.

## 5. Equal marginal spectra, different actual CI cycles

The loss of pairing by marginal spectra occurs even for actual reduced
invariant quartic CIs. Put \(D'=x_0x_3^3\) and take the two pairs
\[
 F_\pm=x_1^4-D\mp x_0^2A,\qquad
 G_\pm=x_2^4-D'\pm x_3^2A.
 \tag{R10}
\]
Their restrictions to \(L\) are \(x_1^4,x_2^4\), so the pairs are proper
and their finite projection algebras have rank sixteen. Let
\(q(t)=t^4+t^2-1\). Its four roots are distinct and nonzero; none is
\(1\) or \(-1\). For each root \(\xi\), set \(\rho=1\pm\xi\).
The translated quartic with transverse point \([\rho:\xi:1]\) lies in
the corresponding pair: the two equations reduce to
\[
 \rho=1\pm\xi,\qquad \xi^4=\rho(1\mp\xi)=1-\xi^2.
\]
These four distinct quartics exhaust the degree sixteen of the CI.
Unmixedness and generic degree exhaustion show that this is its entire
cycle, each component with multiplicity one, and the CI is reduced.

Both cycles have the same \(\xi\) marginal \(q(t)\) and the same
\(\rho\) marginal \(q(t-1)\), since the roots of \(q\) are closed
under negation. Their rank-sixteen multiplication characteristic
polynomials are the fourth powers of these marginals. Nevertheless,
\[
 \mu_{1,0}=0,\qquad \mu_{0,1}=4,\qquad
 \mu_{1,1}^{\pm}=\sum_{q(\xi)=0}\xi(1\pm\xi)=\mp2.
 \tag{R11}
\]
The last equality uses \(\sum\xi^2=-2\). In fact their cubic-character
\(\eta=\xi^2/\rho\) marginal spectra also agree by the same negation
bijection; this does not restore pairing.

With \(q_h(L,M)=L^4+L^2M^2-M^4\), their different full paired forms are
\[
 P_\pm(S,T,Z)=q_h(S+Z,T\pm Z).
 \tag{R12}
\]
For example the coefficient of \(S^2TZ\) is \(\pm2\).
Both pairs have zero first normal layers and hence zero first-jet skew
residue. Their common ambient minor is
\(M_{03}=8B^3-4BA^2\), but (R3) distinguishes the source residues:
\[
 \operatorname{Res}_{F_\pm,G_\pm}(C_4M_{03})=\mp4D.
\]
Thus even an identical numerator must be paired with the actual source
equations. The two marginal polynomials and the scalar first residue do
not recover the paired spectrum. Mixed residues do, while still forgetting
scheme structure beyond the cycle multiplicities.
