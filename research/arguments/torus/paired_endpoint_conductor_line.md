# The joint conductor map and the line joining the endpoints

**Source:** December 23, 2026 research note `STCI-joint-conductor-and-the-endpoint-line.md`, reconciled with the actual paired modification.

Two questions have different answers. The intersection of two Veronese spans measures all the sections that require changing both endpoints. Filtering the full added-section module by the ideal of the joining line detects orders of vanishing of a defining equation. Under the support condition below those classes inject into the mixed quotient.

## 1. The exact contribution of the second endpoint

Let \(X=V(F_a,G_b)\subset\mathbf P^3_{[z:x:y:w]}\) be an actual proper CI supported on the translated quartics, \(ab=4m\), \(s=a+b-4\). Use the [paired modification](endpoint_projection_product_recovery.md) \(\nu:P\to X\) and put \(H=\nu^*\mathcal O_X(1)\). Write \(P_i\) for the modification at endpoint \(i\) only. All spaces of sections are viewed inside those on \(P\). Write \(E_i=\operatorname{Spec}(A_i/\mathfrak c_i)\subset X\), where \(\mathfrak c_i=A_i:B_i\). Put \(E=E_0\sqcup E_\infty\), \(S=k[z,x,y,w]\), and let \(I_i\) be the saturated homogeneous ideal of \(E_i\). Let \(\delta_i=\ell(E_i)\).

Define
\[
 K_n=H^0(P,H^n)/H^0(X,\mathcal O_X(n)),\qquad
 M_n=\frac{H^0(P,H^n)}
 {H^0(P_0,H^n)+H^0(P_\infty,H^n)} .
\]
The spaces \(K=\bigoplus_n K_n\) form a graded \(S\)-module by multiplication, and each \(K_n\) identifies with the image in the two local discrepancy modules. Write \(\mathrm{ev}_{i,j}:S_j\to H^0(E_i,\mathcal O_{E_i}(j))\) for restriction; duals are over \(k\). The denominator in the second formula uses pullbacks of the hyperplane bundle on each curve. The [complementary conductor restriction](paired_endpoint_conductor_duality.md#4-compatibility-across-the-two-endpoints) gives
\[
 K_n^\vee=\operatorname{coker}\big(S_j\longrightarrow H^0(E,\mathcal O_E(j))\big),\qquad j=s-n .
\]
Indeed the connecting morphism for the finite modification sequence is dual to restriction to the conductor, using \(\omega_X=\mathcal O_X(s)\). The CI resolution gives the lift from ambient forms. This applies also to the two individual modifications and is compatible with multiplication. The two individual section spaces intersect in sections downstairs, by descent at both points.

Consequently, for \(j\ge0\),
\[
 \boxed{ M_{s-j}\simeq
 \operatorname{im}(\mathrm{ev}_{0,j}^\vee)\cap
 \operatorname{im}(\mathrm{ev}_{\infty,j}^\vee)
 =\big(S/(I_0+I_\infty)\big)_j^\vee.}                  \tag{1}
\]
The images in \(S_j^\vee\) are affine cones over the linear spans of the two Veronese images. A pair of linear functionals annihilates the joint evaluation precisely when their pullbacks sum to zero. Modding out by relations at one end alone leaves their common value, up to sign. In particular each common direction contributes one section that cannot be expressed as a sum of sections from the two separate modifications. Formula (1) is an identity of graded pieces with multiplication on the left dual to multiplication in the Artin quotient on the right.

## 2. The joining line gives an equation test

Set \(L=V(x,y)\), \(I=(x,y)\). At least one generator restricts nontrivially to \(L\), since \(X\) does not contain \(L\). Call that generator \(F\) of degree \(\alpha\) and the other \(G\) of degree \(\beta\). Thus \(\{\alpha,\beta\}=\{a,b\}\), with no ordering required; \(\alpha\ge2\) since no plane contains a translated quartic. Let \(D=V_L(F)\) have length \(\alpha\).

For \(k\ge1\) put
\[
 Z_k=V(F,I^k),\quad E^{(k)}=E\cap V(I^k)\subset Z_k,\quad
 j_k=\alpha+k-3,\quad n_k=\beta-k-1 .
\]
Here \(j_k+n_k=s\). Consider the subspace
\[
 W_k=\{h\in K_{n_k}:I^k h=0\},\qquad r_k=\dim W_k .
\]
A representative of \(h\) descends after multiplication by every degree-\(k\) product of planes through \(L\). This is a subspace of the full quotient \(K\) before removing individual endpoint contributions. Duality identifies \(W_k^\vee\) with the cokernel of degree-\(j_k\) evaluation on \(E^{(k)}\). Indeed the local duality pairs \(B_i/A_i\) perfectly with \(A_i/\mathfrak c_i\), and annihilation by \(I^k\) is dual to taking the quotient by \(I^k\).

**Critical degree test.**
\[
 \boxed{\quad r_k\le k,\qquad r_k=k\ \Longleftrightarrow\ Z_k\subset E.\quad} \tag{2}
\]
If \(D\) meets both endpoints then both individual evaluations on \(E_i^{(k)}\) are onto in degree \(j_k\). Thus \(W_k\) injects into \(M_{n_k}\). If \(D\) also meets the complement of the endpoints then all \(r_k\) vanish. When \(D\) is supported at just one endpoint the test is one-sided.

**Proof.** The top normal layer of \(Z_k\to Z_{k-1}\) is
\[
 \mathcal I_{Z_{k-1}/Z_k}
   =\mathcal O_D(1-k)\otimes\operatorname{Sym}^{k-1}\langle x,y\rangle .
\]
Take \(Z_0\) empty. The formula follows by filtering by \(I\) and using that \(F|_L\) is a nonzerodivisor in \(k[z,w]\). Each \((F,I^k)\) is saturated, since \(S/I^k\) is free over \(k[z,w]\) and \(F\) is regular on it. Twisting by \(j_k\), all lower layers come from binary forms on \(L\) of degree at least \(\alpha-1\), so are filled by ambient forms. On the top layer the degree is \(\alpha-2\). Saturation at \(k-1\) shows that the top layer contributions of forms vanishing below come exactly from \(I^{k-1}\) modulo \(F\). Thus the cokernel on \(Z_k\) consists of \(k\) copies of
\[
 \operatorname{coker}\big[H^0(L,\mathcal O_L(\alpha-2))\to
 H^0(D,\mathcal O_D(\alpha-2))\big]\simeq H^1(L,\mathcal O_L(-2)).
\]
Its dual is the residue functional on \(D\), up to scale. It detects every nonzero ideal in \(\mathcal O_D\), by the perfect product pairing for the Cartier divisor \(D\). Equivalently, dropping any length-one subscheme condition makes binary interpolation surjective.

Any nonzero ideal in \(\mathcal O_{Z_k}\) meets the top layer nontrivially. Locally multiply by \(x\) or \(y\) until reaching that layer, using the polynomial description of the associated graded in normal degrees below \(k\). Project the intersection onto a nonzero coefficient. Its image is a nonzero submodule of a line bundle on \(D\), detected by the residue functional. Thus passing to any proper subscheme strictly lowers the cokernel dimension. Removing a whole support point kills all \(k\) obstructions, as each copy can be tested separately at that point. This proves (2) and the assertions on support.

## 3. What the same equations must do

If \(r_k=k\), then \(Z_k\subset E\subset X\). Saturation gives
\[
                  G-AF\in (x,y)^k,\qquad A\in S_{\beta-\alpha}.       \tag{3}
\]
Use \(A=0\) for negative degree. One homogeneous change of generator works simultaneously on the whole line. The condition \(Z_k\subset X\) on its own does not ensure inclusion in the conductor.

There is a partial version. After choosing the residue frame, \(W_k\) lies in \((\operatorname{Sym}^{k-1}\langle x,y\rangle)^\vee\). Multiplication by \(x,y\) contracts these binary functionals (the dual maps of multiplication) into \(W_{k-1}\). This follows by applying multiplication to the two top normal layers and then using the same residue on \(D\). In particular a nonzero \(W_k\) forces \(W_1\ne0\), hence a generator containing \(L\). If at some lower order \(h\) the contractions span all \(h\) dimensions, (3) holds to order \(h\). In characteristic zero two independent contractions of a binary quadratic functional (first partials in divided-power coordinates) in \(W_3\) suffice for order two. A pure square alone gives only one first partial direction.

Write \(\lambda_i=\ell(D_{p_i})\). The same top layer proof yields
\[
                  \delta_i\ \ge\ \lambda_i\sum_{k\ge1}r_k .           \tag{4}
\]
Indeed the kernel on the top layer when passing to \(E^{(k)}\) is an \(\mathcal O_D\)-submodule. Every functional in \(W_k\) kills this kernel after taking residue. Multiplying by arbitrary local functions on \(D\) and using perfection shows that the corresponding binary coefficient contraction vanishes already on \(D\). The surviving layer therefore maps onto \(r_k\) copies of the local line bundle on \(D\). Its length at \(p_i\) is at least \(\lambda_i r_k\). The layers are consecutive quotients of the \(I\)-adic filtration of \(E\), proving (4). At full rank \(k\) every lower rank is also full, giving \(\delta_i\ge\lambda_i k(k+1)/2\). Thus for \(\operatorname{Supp}D\subseteq\{p_0,p_\infty\}\) one has \(\alpha\sum r_k\le \delta_0+\delta_\infty\). The local upper bounds can be applied on the two sides separately.

## 4. The quartic–quintic pair

Use the [actual equations STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md#statement). The quartic restricts to \(-z^2w^2\) on \(L\). Both conductors downstairs are fourth maximal-ideal powers. In the two ten-dimensional quotients the jets are
\[
 (1,R,T^2+R^3,T),\qquad (T,T^2+R^3,R,1)
 \quad\bmod (R,T)^4 .
\]
The [exact verification](../../computations/verify_paired_endpoint_conductor.py) checks the following over \(\mathbf Q\).

| \(k\) | \(j_k\) | \(n_k\) | Lengths of the two truncated schemes | Separate deficiencies | \(r_k\) |
|---:|---:|---:|---|---|---:|
| 1 | 2 | 3 | 2, 2 | 0, 0 | 1 |
| 2 | 3 | 2 | 6, 6 | 0, 0 | 2 |
| 3 | 4 | 1 | 9, 9 | 0, 0 | 0 |
| 4 | 5 | 0 | 10, 10 | 0, 0 | 0 |

For \(k=2\), \(Z_2\) has length 12 and is contained in \(E\). Locally at zero, on the quartic, \(I=(R,T^2)\) in the completed surface parameters, so \(I^2\) contains \((R,T)^4\). The reversed description holds at infinity. The joint cubic rank on the full conductor is 18, with rank 10 at each end, so these two classes exhaust the extra quadratics. Formula (3) predicts the double line, and the given quintic itself belongs to \(I^2\).

The two sections have a direct description in the common rational section space:
\[
      h_0=\frac{z^2w+y^3}{x},\qquad h_\infty=\frac{w^2z+x^3}{y}.
\]
For \(U=z^2w+y^3\), the quintic is \(G=y^2U-xV\), where
\[
 V=y^2w^2-zy^3-xz^2y+x^4+x^2yw+zxw^2.
\]
Thus \(h_0=V/y^2\) on the common open. At zero \(U/x\) is regular on the blowup. At infinity \(V/y^2\) is regular there because \(x/w\) has order at least two in the local maximal ideal by the quartic. In fact \(V/y^2\) reduces to 1 on the exceptional fiber at infinity, whereas \(U/x\) reduces to \(W\) at zero. Reverse the coordinates for the second section. These nonconstant exceptional values at opposite ends prove independence modulo downstairs sections. The identities also give \(xh_0,y^2h_0,yh_\infty,x^2h_\infty\) downstairs.

## 5. Scope and references

The first equality is standard [duality for proper curves](https://stacks.math.columbia.edu/tag/0E31) and the exact sequence for a union. The computation on the line is a filtered application of ordinary interpolation and the nonreduced Cayley–Bacharach principle. Compare [Davis–Geramita–Orecchia](https://doi.org/10.1090/S0002-9939-1985-0776185-6) and [Niu, Theorem 2.2](https://arxiv.org/pdf/1306.6535) for general separation by Loewy length. The thickened line cut \(Z_k\) need not itself be Gorenstein, so the proof used the individual layers on \(D\). No priority claim is made.

The [repository’s conductor and core comparison](chow_endpoint_spectral_module_and_cores.md) concerns different endpoint ideals. The section test above uses the point blowups. It requires neither a smooth carrier nor a curvilinear transverse algebra. Ambient lifting was used only for an actual CI. The calculation does not force a positive coupled rank from the cycle alone. It constrains the geometry whenever such a rank is present, and provides a test of proposed embedded structures.


Run `python3 research/computations/verify_paired_endpoint_conductor.py`
with Python 3 and SymPy. It checks the length, separate and joint
deficiency for each listed power of the line ideal, the cubic rank, and
the homogeneous multiplication identities for the two fractions. Replayed with Python 3.12 and SymPy 1.14; every listed rank and identity agreed.

**Independent proof review.** Reconstructed the complementary restriction, intersection-of-spans identity, top-layer residue and strictness test for all powers of the line ideal, saturation and generator change, contraction and local length inequality. Checked both fractional sections at both endpoint charts and replayed the exact truncated jet computation. The line cut must be contained in the conductor for equality; neither a positive coupled rank nor a general singleton obstruction follows from the cycle.
