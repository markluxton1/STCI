# Longitudinal parameter and one-sided covers of embedded transverse quotients

Work over an algebraically closed field \(k\) of characteristic zero. Let \(Z=V(F_a,G_b)\), \(a\le b\), be a proper homogeneous CI whose **whole** cycle is \(\sum_p n_p[C_p]\), where
\[
 C_p=[1:r:r^3U_p:r^4V_p],\quad U_pV_p\ne0,\qquad m=\sum_p n_p=ab/4.
\]
The punctured family in the fixed coordinates \(U,V\) of the torus chart extends by flat closure to the parameter line. The [endpoint interpolation](orbit_endpoint_interpolation.md) reconstructs its embedded ideals, and [transverse motion](transverse_neighborhood_motion_and_conormal.md) identifies their embedded velocity. The embedding matters: the cycle, abstract fiber algebras, and even bundle splitting alone can forget the parameter. The results below concern the actual embedded ideal, and the singleton deductions are conditional on existence of such a pair.

## 1. The field and ramification recovered from the embedded quotient

Let \(R=k[U^{\pm1},V^{\pm1}]\), \(A_p=R/\mathfrak m_p^{n_p}\). Each local flat piece \(B_p\) is a quotient of the constant algebra \(A_p\otimes\mathcal O_{\mathbf P^1}\) (generic annihilation extends by flatness). Its generic kernel \(J_p(r)\subset A_p\otimes k(r)\) can be recovered from the endpoint pencil: if \(D\) is the sum of weight widths (with disjoint padding in the zero-width case), use
\[
 W(r)=\ker(t-rs:E_{D-2}\to E_{D-1}),\quad
 J_p(r)=\operatorname{Ann}_{A_p\otimes k(r)} W_p(r).
\]
Here \(W_p\) is its primary summand. The dual pencil computes multiplication on \(B(-1)\to B\) in global sections; global generation gives \(H^1(B(-1))=0\), and the annihilator of the dual fiber equals that of the fiber. Thus it suffices to record Plücker ratios of the **ideals**, or rational entries \(x_i=P_i/Q_i\) of their row-reduced matrices over all marks. The moving pencil kernel itself is not the intrinsic parameter: even an evaluation line of \(\mathcal O(5)\) distinguishes all parameters.

For nonconstant motion, the resulting field \(K_+=k(x_i)=k(h(r))\subset k(r)\) is rational by Lüroth, and \(n=[k(r):K_+]=\deg h\). The map \(h:\mathbf P^1\to\mathbf P^1\) is to the normalized image of the product Grassmannian map, unique up to a target Möbius transformation. Constant motion instead gives \(K_+=k\). The exact gcd calculation is
\[
 \Gamma(s,r)=\gcd_i(P_i(s)Q_i(r)-P_i(r)Q_i(s)).
\]
Use reduced fractions, discard zero polynomials and remove content. For \(h=P/Q\) reduced, the remaining gcd is proportional to \(P(s)Q(r)-P(r)Q(s)\): a generic joint fiber is the reduced separable fiber of \(h\), with no fixed factors. Thus \(\deg_s\Gamma=n\) and two independent coefficient polynomials give \(h\) by their ratio. This ignores isolated coincidences at singular image points. See [Chèze, §4](https://arxiv.org/pdf/1004.5285) on recovering Lüroth generators by coincidence-polynomial gcds. This is a standard reparametrization technique, not a new STCI obstruction.

The pullback of the universal quotient from the normalized image gives \(B_p=\bigoplus_i\mathcal O(n\gamma_{pi})\) by splitting on the projective line. Consequently \(n\) divides every positive splitting degree in all marks, but these degrees need not determine \(n\). Homogenizing \(P,Q\) to degree \(n\), their binary Jacobian cuts the ramification divisor; its degree is \(2n-2\) by [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) for separable smooth curves. If the normalized image branch first departs at order \(c\), the first embedded source departure has order \(e_x c\), where \(e_x\) is the ramification index. Stationarity of the embedded Hilbert point need not mean ramification.

The ambient scaling stabilizer for the nonconstant whole family is \(\mu_d\) under weights \((0,1,3,4)\): by purity the punctured ideal determines the projective ideal. Thus
\[
 \lambda\in\mu_d\iff h(\lambda r)=h(r)
   \iff (s-\lambda r)\mid\Gamma(s,r),\quad h=H(r^d),\quad d\mid n.
\]
Equivalently \(d\) is the gcd of the positive exponents of the primitive polynomial Plücker vectors across the marks: any scaling preserving those vectors is up to a constant factor, which is one since each primitive vector is nonzero at zero. One has \(n=d\) exactly when \(h\) is totally ramified at both ends, equivalently when its interior ramification vanishes. These criteria refer to the specified ambient scalings, not arbitrary automorphisms of the source. For nonzero first moment, \(a\ge3\), the [one-eigenform obstruction](orbit_mark_forcing.md#why-small-eigenforms-survive) gives \(d\le4a-6\): a \(\mu_d\)-eigenvector in the degree-\(a\) generator space has at least two weights congruent modulo \(d\), and weights 0,1,2 and their reversals have unique monomials so cannot occur in a form vanishing on a torus orbit.

## 2. What passes between the physical endpoint charts

The opposite parameter \(u=y/w=q/r\), where \(q=U/V\), is different from merely reversing the first base. The opposite transverse coordinates \((V^2/U^3,V^3/U^4)\) are a fixed monomial coordinate change. Transport them back, and at mark \(p\) align reduced parameters with \(x=q_p/u\), \(q_p=U_p/V_p\). On the full envelope the parameter substitution is \(r=x(q/q_p)=x\exp(N_p)\), \(N_p=\log(q/q_p)\in A_p\) (finite nilpotent series). It gives
\[
 J^-_p(x)=\exp(N_p x\partial_x)J^+_p(x).
\]
The automorphism extends over the projective line of the finite envelope and preserves schematic closure. The limiting ideals match after reversal and transport, and the first departure order at each end is unchanged: its first changing coefficient is multiplied by \((q/q_p)^{\pm l}\) at departure order \(l\), a unit. Thus agreement of these orders does not identify the two normalized covers.

**Paired-field criterion.** Write \(\nu_p:J_p\to A_p(r)/J_p\) for embedded velocity \(v\mapsto r\partial_rv\bmod J_p\). If \((q-q_p)\nu_p\ne0\) at some mark, the compositum of the forward field and all opposite fields aligned individually is exactly \(k(r^d)\). If \((q-q_p)\nu_p=0\) at every mark, the aligned ideals equal the forward ideals and the common field is \(K_+\). Aligning separately for different \(q_p\) is not evaluation at a common \(u\).

Indeed \(N_p\) and \(q-q_p\) differ by a unit. If \(N_p\nu_p=0\) then \(N_p r\partial_r\) preserves the ideal and so does its exponential. Otherwise take the function field \(L\) of any component of the generic paired coincidence correspondence, with coordinates \(r,s\). The Euler derivations \(D_r,D_s\) extend uniquely to this common finite separable extension. At a mark of nonvanishing the equalities are \(J(r)=J(s)=J\) and \(\exp(ND_r)J=\exp(ND_s)J\) in \(A_p\otimes L\). The operator \(T=\exp(-ND_s)\exp(ND_r)\) preserves \(J\). Its finite logarithm is an \(A_p\)-linear derivation preserving \(J\): the polynomial \(\sum_i\binom zi(T-1)^i\) is multiplicative at all nonnegative integers, hence identically, and differentiating at zero proves this assertion. Separability implies that this derivation is \(bD_r\), with
\[
 b=(\log T)(r)/r\equiv N(1-D_s r/r)\pmod{N^2}.
\]
If the parenthesis were nonzero, \(b\) would be \(N\) times a unit and \(N\nu_p=0\), a contradiction. Hence \(D_s(r/s)=0\), so \(s=\lambda r\) over the algebraically closed constant field. The forward equality forces \(\lambda\in\mu_d\), and every such scaling preserves the aligned opposite ideals too. These are precisely the generic coincidences; separability gives the claimed field. No Galois hypothesis on either individual cover was used.

**Singleton application.** Scale the mark to \((1,1)\). Constant motion is impossible by purity and the one-eigenform obstruction (a scaling-invariant ideal has an eigenvector in its minimal generator space). By [R-0001 and its factor-degree consequence](../../results/quartic_carrier_exclusion.md), \(a\ge5\), including repeated and reducible equations; this is the fixed characteristic-zero curve only. Put \(Q=xy-zw\) and \(\mathcal D=x\partial_x+3y\partial_y+4w\partial_w\). If \((q-1)\nu=0\), then \(Q\mathcal DF\in(F,G)\) by sole support and unmixedness. Write it as \(AF+BG\), with \(\deg A=2,\deg B=a+2-b\le2\). Neither generator vanishes identically on \(Q=0\), since an eigenfactor gives a nonempty balanced subcycle, impossible for a singleton. Their common divisor on the smooth quadric is \(cC\). Cancel it; the remaining bihomogeneous rows \(f_0,g_0\) are coprime, with \(f_0\) of bidegree \((a-c,a-3c)\) in the ruling where \(C\) has class \((1,3)\). Thus \(f_0\mid B|_Q\); yet \(a-c\ge\lceil2a/3\rceil>2\). Hence \(A|_Q=B|_Q=0\). Cancel \(Q\) upstairs. For \(a<b\) this yields \(\mathcal DF\in kF\); for \(a=b\) apply the same proof to \(G\). Either gives an eigenform generator, contrary to nonzero first moment. Therefore
\[
 K_+K_-^{\rm aligned}=k(r^d).
\]
Every common refinement of the two normalized covers (an intermediate field containing their compositum) is equivalent to a power map \(r\mapsto r^e\), \(e\mid d\), by cyclic Galois correspondence. Each common refinement has degree dividing every splitting degree in both charts. This conclusion is **not** a statement that either one-sided cover has degree \(d\), or that \(d=1\).

## 3. One-sided compression: the extra ramification cost

Keep the singleton hypotheses and one chosen chart, and denote the resulting covering degree by \(n\). Let
\[
 R_{\rm int}=2n-e_0-e_\infty=\sum_{r\in\mathbf G_m}(e_r-1).
\]
Since \(h=H(r^d)\), \(n,e_0,e_\infty\) are multiples of \(d\). Here \(d\) is odd by the [one-sign theorem](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient). Thus \(n>d\) forces \(R_{\rm int}\ge d\). The minimal extra case \(R_{\rm int}=d\) forces indices \(n-d,n\), in suitable order, hence \(h=r^{n-d}(A+Br^d)\), \(AB\ne0\), up to reversing the base and changing target coordinates. For general constant \(\lambda\), the coincidence divisor \(h(\lambda r)=h(r)\) has degree \(2n\), with endpoint multiplicities \(e_0,e_\infty\): it is the pullback of the diagonal, and local expansion gives the multiplicities. Its interior part has degree \(R_{\rm int}\), and the entire embedded ideals, including infinitesimal coincidence structure, agree there.

### Charge a zero divisor against the actual CI socle

For a homogeneous polynomial \(P'\) of degree \(c'\) surviving in the generic algebra of \(Z\), let \(l=\max\{i:\mathfrak n^i[P']\ne0\}\). Suppose it is divisible on the interior by an effective base divisor \(D'\). The actual CI gives a nonzero map
\[
 \operatorname{Sym}^l N_C^*\longrightarrow
 \mathcal Hom_Z(\mathcal O_C,\mathcal O_Z)(c')
 =\mathcal O_{\mathbf P^1}(14-4(a+b-c')).
\]
Purity extends annihilation by \(I_C^{l+1}\) from the generic point. The target identification is CI adjunction and closed-immersion duality. On each interior DVR write \(P'=t^jv\); base torsion-freeness shows \(v I_C^l\) is still killed by \(I_C\), so the map factors through the target twisted by \(-D'\). Since \(N_C^*=\mathcal O(-7)^2\), comparison of degrees yields
\[
 \deg D'\le7l+14-4(a+b-c').\tag{1}
\]
Choose a degree-\(a\) generator \(F\) with \(\mathcal DF\notin(F,G)\); otherwise the minimal generator space is \(\mathcal D\)-stable and has an eigenform. Take \(M=\mathcal DF\), or a general scaling translate \(F_\lambda\). The first vanishes to at least the ramification order on the entire fiber: the derivative of a pulled-back kernel is its second fundamental form times \(dh\); terms differentiating row coefficients vanish modulo the ideal. The second vanishes on the interior coincidence divisor above. With \(t(M)=\dim_{k(r)}[M]A_{\rm gen}\) and \(l(M)+1\le t(M)\), (1) gives
\[
 R_{\rm int}\le 7l(M)+14-4b\le7t(M)+7-4b.\tag{2}
\]
Thus the generic embedded velocity rank \(v\) satisfies \(v\ge\lceil(4b-7+d)/7\rceil\) if \(n>d\). When \(7\mid b\) and the velocity attains the minimum \(4b/7-1\) allowed by [R-0072](../../results/torus_quotient_movement_bounds.md), (2) forces cyclicity. For example, in hypothetical degrees \((8,14)\) rank seven forces cyclicity, not existence. If the two derivatives never vanish simultaneously on any interior fiber, the cover is cyclic. The converse fails for a normalized image with singular branches.

Write \(T(j)=\#\{i:\beta_i\ge j\}\) for the splitting profile. For \(1\le j\le\lfloor b/a\rfloor\), the lowest-weight coefficient of the polynomial family \(F_\lambda^j\) is a nonzero eigenform of degree at most \(b\). It cannot lie in the ideal by the one-eigenform obstruction, so a general \(F_\lambda^j\) survives. It vanishes along \(j\) times the interior coincidence divisor. The multiplicative splitting filtration from R-0072 puts its entire image ideal in \(B_{\ge jn}\), since weight components of \(F\) lie in \(B_{\ge1}=B_{\ge n}\). Equation (1) therefore yields
\[
 jR_{\rm int}\le7T(jn)+7-4(a+b-ja).\tag{3}
\]
A right-hand side below \(jd\) excludes \(n>d\) for the proposed splitting. A right-hand side below \(2jd\) forces any extra ramification to have \(R_{\rm int}=d\), since it is a positive multiple of \(d\). This retains the zero divisors missing from the generic rank bound in R-0072.

### Endpoint Gorenstein and numerical tests for the same cover

Every punctured transverse fiber is a finite plane CI, hence Gorenstein. If a flat endpoint algebra is not Gorenstein its entire \(h\)-fiber is supported at the endpoints. For \(n>d\):

- Both endpoints non-Gorenstein with distinct embedded ideals: impossible (both fibers would be totally ramified).
- Both non-Gorenstein with equal embedded ideals: their **normalized** values must coincide, so \(e_0+e_\infty=n\), \(R_{\rm int}=n\); the map is Laurent polynomial with poles at both ends after a target choice.
- Exactly one non-Gorenstein: that endpoint is totally ramified and the other has an interior preimage of its value. With the bad endpoint at infinity the cover is polynomial in \(r^d\).
- Both Gorenstein: for distinct normalized endpoint values at least one endpoint recurs in the interior; a shared normalized value gives \(R_{\rm int}\ge n\).

Equality of embedded ideals alone does not imply equality on the normalization. These refer to **flat endpoint algebras in one fixed family**, not the two directly specialized rows or opposite-chart comparison.

Define \(\omega=\operatorname{Hom}_{\mathcal O}(B,\mathcal O)\) as a \(B\)-module, \(\kappa_i=\ell_k(B/\operatorname{Fitt}_1^B(\omega))_i\). The quotient is supported at the bad fibers: the finite-flat dualizing module is invertible exactly on the Gorenstein locus \([Stacks 0C16](https://stacks.math.columbia.edu/tag/0C16)\); a local cyclic generator gives a surjection \(B\to\omega\) of base-free equal-rank modules, hence an isomorphism. Both finite-flat duals and Fitting ideals commute with base change (Stacks [Lemma 15.8.4](https://stacks.math.columbia.edu/tag/07Z6)). Hence \(\kappa_i=e_i\bar\kappa_{h(i)}\) for the descended family: pullback of a torsion module on a DVR multiplies its length by the ramification index. One bad endpoint implies \(n\mid\kappa_i\); two bad endpoints sharing a value give \(n\mid(\kappa_0+\kappa_\infty)\) and \(e_0:e_\infty=\kappa_0:\kappa_\infty\).

If both endpoints are Gorenstein, the descended family is Gorenstein everywhere. Its relative dual is invertible with some integer degree \(w\) on its reduced section. Filtering by the nilradical and using the effect of tensoring by a line bundle on reduced-section Euler characteristics gives \(\deg(\bar B^\vee)-\deg\bar B=mw\) (torsion graded pieces contribute zero degree difference). Consequently
\[
 nm\mid 2\sum\beta_i.
\]
This divisibility and (3) test different features. The minimal extra case still requires both recurrence on a full interior \(\mu_d\)-orbit at \(r^d=-A/B\) and zero embedded velocity at \(r^d=-(n-d)A/(nB)\). Neither the tests nor the paired-field result preclude this for a singleton.

## 4. Actual multicomponent controls

The [quartic–quintic example and shear](orbit_endpoint_examples.md) already compute lengths and splittings. Their parameter fields are distinct calculations. The original lengths are 3 and 2; the squared and sheared pairs have lengths 12 and 8. With \(h_0=U-1,j_0=U^3-V^2,q_0=U-V,\tau=r^5\), the original normalized generators are
\[
 f=(1-\tau U^2)h_0+\tau(1-\tau V)j_0,\quad
 g=(1+\tau UV)h_0+\tau(1+\tau U^2)j_0.
\]
At \(p_+=(1,1)\) the linear relation \(h_0+\tau j_0\) recovers \(\tau\); at \(p_-=(1,-1)\) it is \((1-\tau)h_0+\tau(1+\tau)j_0\), of degree two in \(\tau\), with critical points \(\tau=1\pm\sqrt2\). Thus the joint covering degree is five; the negative mark alone has degree ten. The projective shear \((F^2+z(Q+cz^2)G,G^2)\), \(Q=xy-zw\), has normalized ideal \((f^2+(c/r+r^3q_0)g,g^2)\), and for fixed \(c\) recovers \(\tau\) from the linear ideal at the positive mark if \(c\ne0\), or the common linear factor of the quadratic equations if \(c=0\). Since \(f,g\) are a regular sequence, its colon by \(g\) is \((f^2,g)\). The classes \(1,q_0\) are independent in this quotient, so expressing \(-[f^2]\) in the independent classes \([g],[q_0 g]\) recovers \(r^3\) and hence \(r=(r^3)^2/\tau\). The same argument works after the opposite substitution \(r=x(q/q_p)\): the linear ideal or common quadratic factor reads off \(x^5\) and the independent coefficient classes can be chosen as \(q^{-1}g,q^3q_0g\) at the positive mark. The unsheared squared pair \((f^2,g^2)\) recovers the same \(\tau\) from the common linear factor of its quadratic relations at the positive mark and depends only on \(\tau\); the opposite chart works identically. Thus within the multiplied cycle the covering degree changes from five to one in both charts.

A separate modification of the [four-mark degree-\(8,8\) pair](residue_cycle_and_scheme.md) gives noncyclic one-sided compression with unchanged splitting in both charts. Set \(F_4=x^4-z^3w,G_4=y^4-zw^3,H_4=z^4+z^3x\). The pair \((F_4^2+H_4G_4,G_4^2)\) is actual with four copies of each of the four marks \((\zeta,1)\), \(\zeta^4=1\): radical unchanged and lengths by complete intersection additivity. Write \(f=1-V,g=U^4-V^3\). At every mark the forward ideal is \((f^2+(r^4+r^5)g,g^2)\); its colon by \(g\) recovers the scalar, degree five with trivial scaling and ramification indices \(4,2,5\) at \(0,-4/5,\infty\). In the aligned opposite chart \(q/q_p=1+f/4\bmod(f^2,g)\), giving shear coefficient \(a(x)+b(x)f\), \(a=x^4+x^5,b=x^4+5x^5/4\). Independence of \(g,fg\) recovers \(x=(4b-4a)/(5a-4b)\). Each orientation has splitting \((0,0,5,5)\): in the constant quotient by \((f^4,f^2g,g^2)\), besides the free basis \(1,f\), the last four basis vectors have rank-two quotient
\[
 \begin{pmatrix}-\bar a&0&S^5&0\\-\bar b&-\bar a&0&S^5\end{pmatrix}:\mathcal O^4\to\mathcal O(5)^2,
\]
where bars homogenize to degree five in \([S:T]\), and \(b=0\) forward. Surjective at infinity because \(\bar a(0,1)=1\). This zero-moment four-mark control realizes \(R_{\rm int}=d=1,n=5\), not a singleton. It shows why splitting or one-sided endpoint departure alone cannot exclude compression.

## Provenance and limits

December 22–23 consolidation of `STCI-longitudinal-parameter.md`, `STCI-one-sided-compression.md` and `verify_longitudinal.py`. The verifier was replayed with SymPy (23 December 2026, exit 0); it reconstructed compressed endpoint annihilators, printed defects \((6,3,1,0),(4,2,1,0)\), verified the shear and critical points and the noncyclic control, and recovered coefficients \((0,8),(1/2,8)\) at \(r=2,c=0,1\). These are computational checks of the examples, not verification of the all-degree necessity claims, whose proofs are above.

These calculations use Chèze §4 for rational reparametrization, Riemann–Hurwitz for smooth normalized projective curves in characteristic zero, and the finite-flat Gorenstein and Fitting base-change results for the one-sided tests. The earlier preprint degree lower bound is not needed: canonical R-0001 already supplies \(a\ge5\) at the fixed-curve scope. Independent mathematical critic review reconstructed the paired-field argument, the quadric divisibility step, the socle charge, and the four-mark control, and clarified the direction of the common refinement of covers. No priority claim is made. The one-sided noncyclic singleton question remains open; the [recurrence and sheet-descent argument](longitudinal_recurrence_and_sheet_descent.md) supplies the exact two-row test and forward-orientation moving-factor constraint in the minimal extra case. The [low-degree plane recovery and unit argument](singleton_degree_reduction_and_plane_units.md) identifies what the transverse ideal determines when the second degree is large. Neither gives a general bound on the ordered degree ratio.
