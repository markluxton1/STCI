# Fixed-mark dualizing sections and an apolar realization criterion

**Source.** Reconstructed from the December 18–23 research note `STCI-apolarity-and-log-hyperplanes.md`, §§1–6, with its companion `verify_STCI_apolarity.py` (December 18–23, 2026). The proof below was reconstructed against repository head `8af4e82a782fdcc89040a2ff29ac243344c39718` and the supplied verifier replayed successfully. No new claim about the unrestricted STCI problem or priority of the inverse-system construction is made.

The [central length and socle criterion](chow_fiber_ci_recognition.md#the-central-length-and-socle-criterion) recognizes a CI *after specifying the embedded scheme*. Here one starts from an unweighted arrangement (or a prescribed multiplicity vector), takes a single explicitly bounded thickening of it, and cuts out the possible embedded CIs by rank conditions on the projective space of **dualizing sections of that thickening**. The key is an equality between a central binary apolar lower bound and a generic transverse rank upper bound. It forces the actual global quotient to be free over the projection base, rather than assuming it ACM or asking whether an arbitrary thickening is smoothable.

Classical inputs: Elias–Rossi, [The structure of the inverse system of Gorenstein k-algebras](https://arxiv.org/abs/1705.05686), Theorem 3.11, identifies positive-dimensional graded Gorenstein quotients with admissible homogeneous inverse systems; Kleiman–Kleppe, [Macaulay duality and its geometry](https://arxiv.org/abs/2210.10934), §3, develops relative dual-module annihilator constructions (with its requisite flatness hypotheses). These general results motivate the formulation; they do not imply freeness of an arbitrary candidate quotient. We prove that step directly below. We use [duality for proper curves](https://stacks.math.columbia.edu/tag/0E31) and the binary codimension-two Gorenstein/CI criterion as proved in the central-length owner. In particular the argument does not apply a relative-duality theorem assuming the flatness that it needs to prove.

## 1. Statement and proof

Work over an algebraically closed field of characteristic zero. Fix distinct marked translates of the rational quartic, with homogeneous factors \([w_i:u_i:v_i]\), all coordinates nonzero. In the chart \(w_i=1\), write
\[
 C_i=[s^4:s^3t:u_i st^3:v_i t^4],\qquad q_i=u_i/v_i,\quad h_i=1/v_i.
\]
Fix positive integers \(a\le b\), \(m=ab/4\in\mathbb Z\), and positive integers \(n_i\) with \(\sum_i n_i=m\). Denote by \(W\) the union defined by \(\bigcap_i\mathcal I_{C_i}^{n_i}\) as ideal *sheaves* (use saturated symbolic powers in the homogeneous ring). Put \(d=a+b-4\), \(e=a+b-2=d+2\), and
\[
 V=H^0(W,\omega_W(-d))=H^1(W,\mathcal O_W(d))^\vee.
\]
The curve \(W\) is pure and locally CM: powers of the ideal of a smooth codimension-two regular embedding have the standard locally free associated graded layers, so each thickening is locally CM, and a scheme union of pure curves has no embedded associated primes. No arithmetic CM assertion is made about \(W\). Every pure candidate CI on the prescribed cycle is contained in \(W\): its local Artin length \(n_i\) bounds its nilpotence index, and membership at the generic points extends to its pure scheme.

For \(0\ne\theta\in V\), let \(Y_\theta\subset W\) have ideal \(\operatorname{Ann}_{\mathcal O_W}(\theta)\). Write
\[
 r_i(\theta)=\operatorname{length}_{\mathcal O_{W,\eta_i}}
                      (\mathcal O_{W,\eta_i}\theta).
\]
These are the generic lengths of the cyclic quotient; they need not be the chosen caps. Projection from \(z=w=0\) is disjoint from the support. On the cover \(z\ne0,w\ne0\), set
\[
 L_\theta(f)=\left\langle\theta,\left[\frac{f(x,y)}{zw}\right]\right\rangle
    \quad(f\in k[x,y]_e),\qquad
 C_\theta=(L_\theta(x^{e-i-j}y^{i+j}))_{0\le i<a,\ 0\le j<b}.
\]
The brackets denote a degree-\(d\) Čech class. **The geometric points of the CI fiber of bidegree \((a,b)\) over the given cycle are in bijection with**
\[
 \boxed{[\theta]\in\mathbf P(V):\quad r_i(\theta)\le n_i\ \forall i,
                    \qquad \operatorname{rank}C_\theta=a.} \tag{A}
\]
At every such point all \(r_i=n_i\), and \(Y_\theta\) is the actual homogeneous CI with this cycle. This is a finite rank description of geometric points, not a statement of scheme-theoretic isomorphism of moduli.

**Proof.** Let \(P=k[z,x,y,w]\), \(B=k[z,w]\), \(R=P/I_W\) with the saturated ideal. Then \(R\) is a finite graded \(B\)-algebra by the disjoint center. Čech duality gives
\[
 H^1(W,\mathcal O_W(d))^\vee\simeq\operatorname{Hom}_B(R,B)_{-e}.
\]
Explicitly the functional \(\lambda\) corresponding to \(\theta\) acts on a homogeneous \(f\in R_l\) by
\[
 \lambda(f)=\sum_{i,j\ge0,\ i+j=l-e}
     \left\langle\theta,\left[\frac{f}{z^{i+1}w^{j+1}}\right]\right\rangle z^iw^j. \tag{B}
\]
Empty sums are zero. Multiplying by \(z,w\) shifts the coefficients, and terms regular on either chart drop out. Conversely apply the homogeneous \(B\)-linear map to each Čech representative and take the coefficient of \(1/(zw)\); this yields inverse maps. For homogeneous \(f\), naturality of (B) pairs \(f\theta\) with \(H^1(W,\mathcal O_W(d-\deg f))\). It vanishes exactly when \(\lambda(fg)=0\) for every homogeneous \(g\), by the same coefficient formula and its inverse. Localizing on the two base charts identifies the sheaf annihilator with the sheafification of this bilinear kernel.

Write \(K=k(z,w)\). The multiplication pairing \(H(f,g)=\lambda(fg)\) has rank over \(K\) equal to \(4\sum_i r_i\): over each generic point the image of the pairing is the cyclic dual module, and the residue extension of the projection has degree four (\(x^4=h_i z^3w\), Eisenstein at \(w\) over \(k(z)[w]\), and \(xy=q_i zw\)). Its local factor contributes \(4r_i\) to the rank over \(K\). Equivalently split the degree-four extensions and sum their conjugate equal ranks. The bilinear kernel \(\operatorname{rad}(H)=\{f:H(f,g)=0\text{ for all }g\}\) is an ideal of \(R\), not the ring-theoretic radical.

The reduction of \(\lambda\) modulo \((z,w)\) on binary monomials is \(L=L_\theta\), supported only in degree \(e\). Full row rank of the catalecticant excludes every homogeneous apolar relation of degree \(a-1\), hence also of lower degree by multiplication. The binary quotient \(A_L=k[x,y]/\operatorname{Ann}(L)\) is Artin Gorenstein of socle degree \(e\), by the perfect multiplication pairing to \(k\). Its two generator degrees are \(c\le e+2-c\); the rank condition gives \(c\ge a\). Thus
\[
 ab\le c(a+b-c)=\dim_k A_L
        \le\operatorname{rank}_K H
        =4\sum_i r_i\le ab. \tag{C}
\]
The middle inequality follows by lifting a homogeneous monomial basis of \(A_L\) to \(R\); its Gram matrix is invertible modulo \((z,w)\). All inequalities are equalities, so \(c=a\) and each cap is exact.

For the freeness step, let \(v_j\) be these lifts of degrees \(d_j\). The Gram determinant is homogeneous of degree \(2\sum_j d_j-eab=0\), because Artin Gorenstein duality pairs degrees \(j,e-j\) and hence \(\sum d_j=eab/2\). Being nonzero modulo \((z,w)\), the determinant is a unit in \(B\). The span of the lifts is free (test a dependence by pairing with the lifts) and splits off orthogonally. Its complementary orthogonal summand is the radical: by equality of ranks in (C) it is radical over \(K\), and a \(B\)-valued pairing zero over \(K\) is identically zero. Therefore \(R/\operatorname{rad}(H)\) is finite graded free over \(B\) with central Artin reduction \(A_L\). Freeness gives exact reduction of the ideal in \(P\); lift the two binary generators and apply graded Nakayama as in the existing CI recognition proof. Their ideal has height two, so they generate a regular sequence of degrees \(a,b\). This quotient is saturated, since finite graded freeness over \(B\) rules out irrelevant torsion. Its sheaf is the annihilator quotient \(Y_\theta\) above. This proves sufficiency.

Conversely, a homogeneous CI on the given cycle is contained in \(W\), and its coordinate ring is finite graded free over \(B\) with central binary CI of type \((a,b)\). Lift a homogeneous monomial basis of that reduction; the functional taking the coefficient of its unique top-degree basis element has degree \(-e\) and central perfect pairing. The same determinant argument gives a perfect \(B\)-pairing. Compose with \(R\) to get \(\lambda\), hence \(\theta\). Its radical defines the CI and (A) holds. Such a functional on the quotient is unique up to scalar: its graded free basis has precisely one element of degree \(e\), all others below \(e\); a map of degree \(-e\) must kill the latter. Thus the geometric points correspond bijectively. \(\square\)

For an **unweighted** support with \(N\) marks and \(N\le m\), use a single thickening of cap \(m-N+1\) at every mark. Replace the individual cap conditions in (A) by \(r_i>0\) and \(\sum r_i\le m\). Exactly the same proof supplies the cycle \(\sum r_i[C_i]\) and forces equality. These rank vectors are locally constant on this locus (ranks can only drop on specialization and their sum is fixed), so each connected component has one cycle. There is no asserted converse for components.

The section lies on \(W\), not on a marked stable rational test curve. It induces the weight vector of the separate logarithmic differential: in the moving affine pencil \(\tau_i(S)=q_i+Sh_i\),
\[
                   \Omega_\theta=\sum_i r_i\,\frac{dT}{T-\tau_i(S)}.
\]
Its residue at infinity is \(-m\); on the stable tree residues on opposite sides of a node are signed sums of the weights (Keel–Tevelev, [Equations for M0,n](https://arxiv.org/abs/math/0507093), Lemma 2.3, residue description). This attaches the actual tested multiplicities to the log hyperplane, rather than declaring every log hyperplane realizable. The [equation-first Jacobian decomposition](marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span) identifies the actual trace adjoints and their compression, whereas the [stable test curves](marked_pencil_test_curves.md) are defined for free cycles. This does not replace the central rank criterion. For a singleton there are only two punctures and no logarithmic zero divisor; the rank test nevertheless retains the transverse algebra. No all-degree nonemptiness/emptiness decision is made.

## 2. Finite endpoint interpolation from marked points

The two inequalities in (C) explain which information is still needed in a singleton: full binary central rank and sufficiently small **generic nonlinear** cyclic length. Both can be tested on a finite-dimensional vector space constructed solely from the marks. The following explicit recipe computes that space, without introducing unknown surface coefficients.

Use any fixed caps \(d_i>0\), with \(M=\sum d_i\), in place of the powers defining \(W\). On the base chart \(z=1,w=t^4\), write \(x=tX,y=t^3Y\). Over \(t\ne0\), the base change is the constant disjoint union of fat quartets with algebra
\[
 \mathcal A=\bigoplus_i k[X,Y]/(XY-q_i,X^4-h_i)^{d_i}.
\]
The two generators are étale normal coordinates on each reduced root (nonzero \(q_i,h_i\), characteristic zero). Each map in (B) decomposes uniquely, by longitudinal torus character, as
\[
 \lambda(x^i y^j)(1,t^4)=\sum_\rho t^{i+3j-\rho}\ell_\rho(X^iY^j),
                                  \qquad \ell_\rho\in\mathcal A^\vee .
\]
Indeed after scalar extension the monomials span \(\mathcal A\), and the homogeneous values of \(\lambda\) are Laurent polynomials; expansion in a fixed monomial basis of \(\mathcal A\) gives the finite Laurent sum. Polynomiality at the two endpoints says that an \(\ell_\rho\) must kill any monomial unless
\[
 i-j\equiv\rho\pmod4,\qquad i+3j\ge\rho,\qquad 3i+j\ge4e-\rho. \tag{D}
\]
This comes from the powers of \(t\) that occur in a homogeneous polynomial in \(z,w\) of degree \(i+j-e\). Conversely use \(z^{(3i+j+\rho-4e)/4}w^{(i+3j-\rho)/4}\) for each admissible monomial, with its specified coefficient. This extends \(B\)-linearly, and kills the homogeneous ideal relations because they vanish in the constant algebra on the dense parameter chart. Thus (D) is sufficient as well as necessary.

Only \(4e-(4M-1)\le\rho\le4M-1\) can occur. To see the upper bound, polynomials of ordinary degree \(\le M-1\) in \(XY,X^4\) interpolate the prescribed jets at the distinct points \((q_i,h_i)\): multiply a product of affine separators at the other marks to their required powers, then correct its invertible jet at the desired mark by a Taylor polynomial of degree \(d_i-1\). Adjoining \(1,X,X^2,X^3\) spans the fat quartets at weighted cost \(i+3j\le4M-1\). Reversal in \(X,Y\) similarly uses \(XY,Y^4\); the opposite marks \((q_i,q_i^4/h_i)\) remain distinct, giving the lower bound. The forbidden inequalities in (D) involve only finitely many nonnegative \(i,j\) in that range; each weight space is a kernel of a finite linear map.

The central moments are
\[
                L_\theta(x^{e-j}y^j)=\ell_{e+2j}(X^{e-j}Y^j).
\]
They are separately free scalars or forced zero, because their weights are distinct; hence the *central* full-rank feasibility check is just the generic rank of a Hankel matrix with those anti-diagonals available. The remaining constraints are not central: restrict \(\sum_\rho t^{-\rho}\ell_\rho\) to one of the four conjugate geometric branches of label \(i\) and form its multiplication-pairing matrix in the monomials of \(Q=XY-q_i,H=X^4-h_i\) of total degree below \(d_i\). Its rank over \(k(t)\) is \(r_i\). The local caps are polynomial conditions on the coordinates of \(V\): all excessive-size minors vanish identically in the Laurent parameter. Full rank at the center is open. Their joint vanishing with the central full-rank open defines a locally closed geometric rank locus; testing its nonemptiness is finite ideal/radical testing in each fixed bidegree, though no small-complexity bound is asserted.

For the numerical normalization below, write \(\gamma=\rho\bmod4\) in
\(\{0,1,2,3\}\) and \(\phi_{\rho,i}(P)=\ell_\rho(X^\gamma P)\)
on the corresponding label's summand. If \(\alpha_i^4=h_i\), the
idempotent selecting that root in the fat quartet is
\(\tfrac14\sum_{\gamma=0}^3 (X/(\alpha_i(1+H/h_i)^{1/4}))^\gamma\).
Putting \(t^{-1}=s\alpha_i\), the local functional \(\psi_i\) used
for its multiplication matrix has the root-free formula
\[
4\psi_i(P)=\sum_\rho s^\rho h_i^{\lfloor\rho/4\rfloor}
       \phi_{\rho,i}((1+H/h_i)^{-\gamma/4}P).
\]
The series are truncated modulo the chosen normal power. The control
uses this normalization, so its displayed minors concern \(4\psi_i\).

In particular, if all prescribed \(n_i\le2\), the local caps are automatic: on a double thickening \(k'[Q,H]/(Q,H)^2\), any multiplication pairing has rank at most two (its maximal-ideal-by-maximal-ideal block vanishes). The corresponding central rank test alone is exact. For higher caps, generic local rank is indispensable; no curvilinearity hypothesis is imposed.

### Conditional mixed-weight and parity obstructions

If a cap \(n_i\ge2\) is attained in top order \(n_i-1\), the top
normal functional must be a pure power in the binary dual normal plane:
the nonzero last maximal-ideal power forces each successive layer
through that order to be nonzero, and length at most \(n_i\) makes
each dimension one. If its projective direction is nonconstant in the
longitudinal parameter, its image spans the full degree-\((n_i-1)\)
binary dual space (the rational normal curve is nondegenerate).
Each contributing longitudinal weight supplies a single fixed top
vector, so at least \(n_i\) weights must contribute at that order.
Neither the top order nor a moving direction is assumed in the exact
rank test.

If all available weights \(\rho\) have the same parity, (D) makes
the homogeneous functional a sign eigenvector under
\((x,y)\mapsto(-x,-y)\). Its bilinear kernel is sign invariant.
For a rank-successful quotient, the [sign-invariant finite-flat
theorem](chow_acm_parity_vanishing.md) then forces
\(\sum_i n_i q_i=0\). In particular such a one-parity source cannot
realize a characteristic-zero singleton. Both arguments concern
functionals, not the assumption that either chosen equation is an
eigenform.

## 3. Opposite-pair control: central versus local information

The [existing quartic–quintic image theorem](../../results/quartic_quintic_cycle_image.md) already decides the full degree-\((4,5)\) image. The following recovers the opposite-pair portion without that classification, showing why the two rank conditions cannot be separated. For the fixed marks \(C_\pm=[s^4:s^3t:st^3:\pm t^4]\), \((q,h)=(\pm1,\pm1)\), the finite interpolation kernel computation gives:

| Prescribed caps | Available weight spaces (each 1D) | Available binary coefficients \(j\) |
| --- | --- | --- |
| \((3,2)\) | 9,14,19 | 1,6 |
| \((4,1)\) | 9,19 | 1,6 |

For both, writing end-weight coefficients \(A,C\), the central Hankel matrix has rank four iff \(AC\ne0\). In particular the same central image (a two-dimensional pencil) cannot distinguish \(3+2\) from \(4+1\). Let \(B'\) denote the intermediate weight coefficient in the \((3,2)\) row (distinct from the base ring \(B\)). The plus-branch top quadratic pairing determinant in the verifier's chosen basis is
\[
 4s^{28}(4AC-(B')^2).
\]
With \(AC\ne0\), the top part is nonzero, and the rank of the full pairing there is two plus the rank of the quadratic block, by the constant/top-order pair. At the minus label the double cap is automatic. Thus the exact projective locus is
\[
            (B')^2=4AC,\quad AC\ne0,
\]
a conic minus two points. The middle weight is invisible at the center, but allows the local quadratic to stay a square while its direction moves. For \((4,1)\) the top cubic has a first catalecticant minor \(768ACs^{28}\), nonzero whenever the center has full rank. The local length-four condition would require a pure cube (the nonzero cubic gives four nonzero successive maximal-ideal layers, so length four forces each dimension one and the cotangent space is one-dimensional); hence this rank locus is empty. Swapping labels gives the reverse possibilities. This is also consistent with the sign test when only even or only odd weights are available.

At \([A:B':C]=[1:2:1]\) the pairing recovers the known quartic–quintic equations, writing \(U=x^3-z^2y\), \(V=y^3-w^2x\):
\[
 F=zU+wV+x^2y^2-z^2w^2,\qquad G=(x^2-wy)U+(zx-y^2)V.
\]
The script independently checks lower bounds \(3,2\) for the generic
transverse colengths by truncation at those respective powers. It
checks coprimality of the central binary pair, so the projective
intersection is proper, and Bézout exhausts degree \(20\). Thus those
lower bounds are exact for the actual pair. For \((4,4)\) the same calculation finds no available weight for caps \((3,1)\), and a full central rank point for \((2,2)\). These are controls of the rank construction, not new low-degree classification results.

**Reproduction.** Run `python3 research/computations/verify_marked_apolar_realization.py` with Python 3 and SymPy (replayed 2026-12-23). [Verifier](../../computations/verify_marked_apolar_realization.py). It computes the interpolation kernels and local multiplication matrices, checks the two cap profiles, reconstructs the equations and independently tests generic colengths. The actual pilot replay completed with all assertions passing. The script is not a general arbitrary-bidegree eliminator.

**Scope.** For a specified full Chow cycle this supplies a fixed ambient projective space of functionals, not a known embedded scheme, and a concrete simultaneous *source* test yielding the two global equations. It complements the existing central length/socle and source equation criteria; it neither proves that central rank alone suffices for high multiplicities nor presumes that embedded CI data are determined by Chow or log coefficients. For the normalized singleton, take \(N=1\), \(n_1=m\). Its realization is exactly nonemptiness of (A); deciding this nonlinear rank locus for arbitrary \(a,b\) is open. The actual degree-\((4,5)\) example shows why replacing local rank by endpoint coefficients or the central pencil is inadequate. The source's larger discussion of stable log geometry and collision zeros is not needed for this conclusion and is not claimed as a new structural theorem about a moduli compactification.

**Scoped review (2026-12-23).** A fresh independent reviewer reconstructed the sheaf pairing, degree-rank comparison, constant Gram determinant, graded generator recovery, finite weight interpolation and opposite-pair test; the verifier was replayed successfully. Literature hypotheses were checked independently for proper-curve duality and the contextual graded inverse-system theorem. No relative-moduli flatness or general singleton decision is asserted.

The opposite-pair control recovers the geometric points of the earlier [opposite weighted pair fiber R-0147](../../results/quartic_quintic_ideal_fiber.md); the rank test here does not independently identify its scheme structure.

The [singleton weight spaces](singleton_weight_availability.md) and [extreme-rank obstructions](singleton_extremal_rank_bounds.md) specialize the same exact criterion. The [singleton common-cut discrepancy](singleton_determinant_cut_defect.md) identifies the middle determinant through inverse Gram images of the fixed reduced module dual; its abstract dimension and first jets are automatic consequences of successful rank realization, not independent rank tests.
