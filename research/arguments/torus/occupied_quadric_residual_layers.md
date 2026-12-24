# Constant polar maps and powers of the occupied quadric

The polar map is constant exactly when all translated components have
the same supporting quadric. At an occupied mark its derivative measures
multiplicity on the other quadrics relative to the weight on this one.
The new information is a length identity and strict decreases of finite
residual schemes along the successive colons, conditional on an actual
whole-cycle CI. Constancy alone is not a singleton assertion.

## 1. The scalar criterion and the geometric meaning

Work over an algebraically closed field of characteristic zero. Let \(Y=V(F_a,G_b)\subset\mathbf P^3\) be a proper homogeneous complete intersection with entire cycle \(\sum_\alpha n_\alpha[C_{u_\alpha,v_\alpha}]\), where

\[
C_{u,v}=[s^4:s^3t:u st^3:v t^4],\qquad uv\ne0,\qquad
m=\sum_\alpha n_\alpha=ab/4.
\]

Write \([z:x:y:w]\), \(A=xy\), \(B=zw\), \(Q_T=A-TB\). Group the curves at the same mark \(c=u/v\) and call their total weight \(m_c\). Thus \(P(T)=\prod_c(T-c)^{m_c}\). For the homogeneous spectral polynomial \(H(U,V)\) with \(P(T)=H(T,1)\), the polar map is \([-\partial_V H:\partial_U H]\), after cancellation. In the affine chart the map and its derivative are

\[
\gamma(T)=T-m\frac{P}{P'},\qquad
\gamma'(T)=\frac{mPP''-(m-1)(P')^2}{(P')^2}.
\]

[Hägg–Shapiro–Shapiro, Lemma 7 and Remark 7](https://doi.org/10.1007/s40627-022-00112-4) give the pure-power criterion and Wronskian. For arbitrary multiplicities, \(P'/P=m_c/(T-c)+O(1)\) gives directly

\[
\gamma(c)=c,\qquad
\gamma'(c)=1-\frac{m}{m_c}=-\frac{m-m_c}{m_c}.
\tag{1}
\]

These are evaluations after cancellation. Consequently a zero derivative **at even one occupied mark** forces all the weight onto that mark. At an unused value a zero derivative can simply mean ramification. If \(P=(T-c)^m\), then \(\gamma\equiv c\). Several distinct translates can have the same mark.

Write \(J=F_xG_y-F_yG_x\) and \(N=2(F_zG_w-F_wG_z)\). The [actual Jacobian calculation](quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components) gives \(N=cJ\) on each generic local Artinian algebra over \(c\), where \(J\) is a nonzero socle generator. Purity and the saturated complete-intersection ideal therefore give

\[
\gamma\equiv c\quad\Longleftrightarrow\quad
N-cJ=UF+VG,\qquad \deg U=b-2,\quad\deg V=a-2.
\tag{2}
\]

For fixed \(F,G,c\) the cofactors are unique, since a difference would be a Koszul relation with multiplier of degree \(-2\). The identity says the ideal is involutive (\(\{I_Y,I_Y\}\subset I_Y\)) for the Poisson bracket with basic pairings \(\{z,w\}=1,\ \{x,y\}=-c/2\). It does not imply stability under the Hamiltonian of the quadric in the radical. See the [contact calculation and local counterexample](contact_jacobians_and_hamiltonian_actions.md).

Geometrically the punctured smooth parts of the affine cones are Lagrangian for \(c\,dz\wedge dw-2\,dx\wedge dy\). On \(z=1\), put \(x=r\) and impose \(w=ry/c\). The corresponding contact form \(c(z\,dw-w\,dz)-2(x\,dy-y\,dx)\) restricts to \(3y\,dr-r\,dy\). Its leaves in the torus are exactly \(y=u r^3\). Constancy puts every component in this one foliation. Compare [Kalinin, Theorem 4.3](https://arxiv.org/pdf/1607.07486) over \(\mathbf C\).

[Buczyński, Theorem 4.9](https://arxiv.org/pdf/math/0503528) excludes nonlinear irreducible normal Legendrian complete intersections over \(\mathbf C\). A multiple structure on a smooth support need not be normal. The same-mark case is necessarily nonreduced here, since \(m=ab/4\) while at most \(\min(a,b)/3\) distinct translates fit on one quadric. Indeed neither generator can contain that quadric, since the other would then cut a diagonal divisor on it supported on curves of class \((1,3)\). The [smooth-or-nodal carrier theorem](../carriers/quadric_rulings_and_nodal_carriers.md) already excludes a common mark if one integral defining surface is smooth or nodal along the support. For the fixed singleton the [quartic carrier exclusion](../../results/quartic_carrier_exclusion.md) already excludes smaller degree at most four. None of these results settles all larger degrees.

## 2. What differentiation tests on an unused member

At a finite nonzero unused \(T\) with finite \(\gamma(T)\) the [endpoint calculation](quadric_pencil_endpoint_residues.md) gives \(J\ne0\) on the cut and

\[
N-\gamma(T)J=Q_T H_T\quad\text{in }S/(F,G),
\qquad \deg H_T=a+b-4,
\]

where \(S=k[z,x,y,w]\). Both mixed-minor classes are in the endpoint socles: for the member \(B-T^{-1}A\), the normalization/dualizing-sheaf computation puts \(N\) in the socle, and the intrinsic plane Jacobian is \(J-T^{-1}N\) by (6) of that account (up to orientation sign at the other end). Hence \(J\) is also in the socle. Vanishing of the residues therefore tests the full Artin cut classes, not only a trace. The branch residues of \((N-c'J)/Q_T\) at one endpoint sum to \(4\sum_c m_c(c-c')/(c-T)\), zero precisely for \(c'=\gamma(T)\). The opposite endpoint gives the negative. The quotient varies regularly locally in \(T\), since multiplication by \(Q_T\) is injective there. Differentiating gives \(Q_TH_T'=BH_T-\gamma'(T)J\). Hence

\[
\gamma'(T)=0
\quad\Longleftrightarrow\quad
B\big(N-\gamma(T)J\big)\in(F,G,Q_T^2).
\tag{3}
\]

Here cancellation of \(Q_T\) uses that the member is unused. If the ratio is constant, (2) already implies every test (3). To obtain restrictions beyond this, the occupied member must be treated as a zero divisor.

## 3. The derivative at an occupied member from the two equations

Fix an occupied mark \(c\), write \(\kappa=A-cB\) and \(Q=V(\kappa)\). On each generic transverse algebra over this mark, multiplication by \(\kappa\) is nilpotent in a local frame. Combine all its Jordan block lengths, sorted as

\[
\lambda_1\ge\cdots\ge\lambda_h>0,\quad \lambda_{h+1}=0,
\qquad \sum_i\lambda_i=m_c .
\]

The [minimal annihilator calculation](minimal_spectral_annihilator_layers.md#what-the-same-two-equations-force-on-each-used-quadric) identifies \(h\) with the total divisorial order of the common part on \(Q\), so \(3h\le\min(a,b)\). There is no assumption of one block per branch.

For \(0\le j<\lambda_1\), put \(k=\#\{i:\lambda_i>j\}\), \(s_j=\sum_i\min(j,\lambda_i)\) and write \(d=a+b\). Use two ways of taking the next layer, keeping the ordinary and pure cuts distinct.

* **Divide, then restrict.** Let \(I_j\) be the image on \(Q\) of the ideal sheaf \((\mathcal I_Y:\kappa^j)\). Factor \(I_j=\mathcal O_Q(-D_j)\mathcal I_{W_j/Q}\), with \(W_j\) finite and \(D_j\) the divisorial part. Its class is \((k,3k)\). Put \(w_j=\operatorname{length}W_j\).
* **Cut, then remove the finite part.** Let \(X_j\) be the pure curve left after removing the maximal finite-length subsheaf of \(\mathcal O_Y/\kappa^j\mathcal O_Y\), and put \(X_0=\varnothing\). Define \(\mathcal L_j=\ker(\mathcal O_{X_{j+1}}\to\mathcal O_{X_j})\). Multiplication by \(\kappa^j\) gives an injection \(\mathcal O_{D_j}(-2j)\hookrightarrow\mathcal L_j\) with finite cokernel. Write \(p_j\) for its length.

Indeed at the generic points, both descriptions give \(\kappa^j E/\kappa^{j+1}E\) in the local algebra \(E\). This contributes one per surviving block. On the smooth surface \(Q\) these generic lengths specify the Cartier divisor \(D_j\), and \(\deg X_j=4s_j\). The map to \(\mathcal L_j\) kills the finite part by purity and is injective on \(\mathcal O_{D_j}(-2j)\) for the same reason. All twists without a second index are ambient twists.

**Identity.** For every such \(j\),

\[
\boxed{\displaystyle
 w_j+p_j
 =-8m_c\gamma'(c)
 +8\sum_{i=1}^k\lambda_i+6k^2-4dk .}
\tag{4}
\]

The derivative term equals \(8(m-m_c)\). It is the total intersection degree with \(Q\) of the cycle away from the mark. The other terms record the surviving blocks and the two degrees. The identity uses adjunction for the original CI. No Cohen–Macaulay or flatness assumption is made about the ordinary intermediate cuts; the pure curves are CM in dimension one.

### Proof

Write \(b_j=\chi(\mathcal O_Y/\kappa^j\mathcal O_Y)\) and \(x_j=\chi(\mathcal O_{X_j})\). A divisor of class \((k,3k)\) on a smooth quadric has Euler characteristic \(4k-3k^2\). The ordinary layer \(\kappa^j\mathcal O_Y/\kappa^{j+1}\mathcal O_Y\) is \((\mathcal O_Q/I_j)(-2j)\). Therefore

\[
 b_{j+1}-b_j=4k-3k^2-8jk+w_j,\qquad
 x_{j+1}-x_j=4k-3k^2-8jk+p_j .
\]

By [finite duality for curves, Stacks 53.4.5](https://stacks.math.columbia.edu/tag/0E33), the annihilator of \(\kappa^j\) in \(\mathcal O_Y\) is \(\omega_{X_j}(4-d)\). Here \(\omega_Y=\mathcal O_Y(d-4)\) by the two equations, and a map from a finite-length sheaf to \(\omega_Y\) vanishes. The kernel of \(\mathcal O_Y(-2j)\xrightarrow{\kappa^j}\mathcal O_Y\) has the further twist \(-2j\). Euler characteristics give

\[
 b_j=8jm-x_j+4s_j(4-d-2j).
\]

Take first differences and use \(s_{j+1}-s_j=k\) and \(m-s_j=m-m_c+\sum_{i\le k}\lambda_i-jk\). This gives (4).

At \(j=0\) we have \(p_0=0\) and \(w_0=2ab-4dh+6h^2\). This is just the intersection number of the residual sections of classes \((a-h,a-3h)\) and \((b-h,b-3h)\). The intermediate layers are the additional tests.

## 4. Strict decrease while the divisor stays fixed

If two consecutive positive widths are equal, then \(D_{j+1}=D_j\), since \(I_j\subseteq I_{j+1}\) and the effective divisor classes agree. Thus \(W_{j+1}\subseteq W_j\). In fact

\[
w_{j+1}<w_j,\qquad p_{j+1}>p_j .
\tag{5}
\]

To see strictness, suppose the two lengths were equal. Then \(I_j=I_{j+1}\). Let \(\mathcal M\) be the image of \((\mathcal I_Y:\kappa^j)\) in \(\mathcal O_{2Q}\). Locally, its intersection with \((\kappa)\) in \(\mathcal O_{2Q}\) is \(\kappa I_{j+1}\), whereas \(\kappa\mathcal M=\kappa I_j\). Equality gives

\[
\operatorname{Ann}_{\mathcal M}(\kappa)=\kappa\mathcal M,\qquad
\mathcal M/\kappa\mathcal M=I_j.
\]

The local free resolution of \(\mathcal O_Q\) over \(\mathcal O_{2Q}\) repeats multiplication by \(\kappa\), so all higher Tor groups of \(\mathcal M\) with \(\mathcal O_Q\) vanish. A minimal free resolution of \(\mathcal M\) at each stalk reduces to a minimal free resolution of \(I_j\) over the regular local ring of \(Q\). The latter has length at most one, since the surface ideal is torsion-free over the regular local surface ring. Thus \(\mathcal M\) is perfect of Tor-amplitude contained in \([-1,0]\). Its [determinant](https://stacks.math.columbia.edu/tag/0FJW) therefore restricts to \(\det I_j=\mathcal O_Q(-D_j)\), since the finite residual ideal has trivial determinant.

This is impossible. The [square-zero Picard sequence](https://stacks.math.columbia.edu/tag/0C6Q) for \(Q\subset 2Q\) has obstruction space \(H^2(\mathcal O_Q(-2,-2))=k\). The diagonal class lifts. The ruling class \((1,0)\) has nonzero obstruction, as the discrepancy of its two lifted transitions is \(zw/(xy)=1+(zw-xy)/(xy)\) after rescaling to \(c=1\). Its coefficient represents the product Čech generator. Thus only diagonal classes lift in characteristic zero. See [the explicit calculation](../normal-geometry/punctual_quadric_extensions.md#2-the-first-obstruction-and-its-characteristic-independent-normalization). Our class is \((-k,-3k)\) with \(k>0\). This proves the first inequality in (5), and (4) gives the second.

For a fixed \(k\) with \(\lambda_k>\lambda_{k+1}\) the indices with this width run from \(\lambda_{k+1}\) to \(\lambda_k-1\). The common value of \(w_j+p_j\) must be at least the number of strict decreases. Hence

\[
\boxed{\displaystyle
8(m-m_c)+8\sum_{i=1}^k\lambda_i+6k^2-4(a+b)k
\ \ge\ \lambda_k-\lambda_{k+1}-1.}
\tag{6}
\]

In particular if the left side without \(8(m-m_c)\) is too small, the equations require weight on another quadric. This forces \(\gamma'(c)\ne0\) by (1). For constancy the inequalities must hold with \(m-m_c=0\) at every strict break. They impose a condition on the largest \(k\) blocks together, even if there are multiple branches or noncurvilinear generic algebras.

## 5. Checks and limits

**The actual \((4,5)\) pair.** For [the quartic–quintic example](../../results/quartic_quintic_nonzero_first_moment.md) the map is \((T+5)/(5T+1)\). The two derivatives are \(-2/3\) at \(1\) and \(-3/2\) at \(-1\). There is one block per mark by the ruling bound. Formula (4) gives \(w_j+p_j=10\) at both marks.

One can check the terms separately. Along \([1:t:t^3:c t^4]\) the determinant of the \((y,w)\) gradients of \(F\) and \(\kappa\) is \(t^{10}-1\) at \(c=1\) and \(t^{10}+1\) at \(c=-1\). The entries of the first row have common factor \(t^5-1\) at \(1\) and are coprime at \(-1\). Where the first row vanishes the quintic row is nonzero. At infinity \(F_x=1\) in the \(w=1\) chart. Thus the primitive normal direction has contact of degree five at \(1\) and ten at \(-1\), all simple and away from the endpoints.

Locally on a smooth defining surface at a contact, let \(s\) cut the supported curve and let \(\kappa=s u\) with \(u\) having a simple zero along the curve there. The mate cuts \(s^{m_c}\) up to a unit. After the \(j\)th colon, restriction has local ideal \((su,s^{m_c-j})\), contributing \(m_c-j-1\) to \(w_j\). The endpoints contribute nothing since the defining surface and \(Q\) there cut just the smooth branch locally. This gives the following ordered lists, starting at \(j=0\).

| Mark | Block lengths | \(w_j\) | \(p_j\) |
|---|---|---|---|
| \(1\) | \((3)\) | \(10,5,0\) | \(0,5,10\) |
| \(-1\) | \((2)\) | \(10,0\) | \(0,10\) |

**Two impossible profiles.** For a hypothetical one-mark \((15,16)\) pair, \(m=60\). Both lists below meet the first ruling bound \(3h\le15\) and have \(w_0=10\). They are numerical tests, with no claim of realizability.

| Block lengths | Left side of (6) at \(k=2\) | Required minimum | Reason for exclusion |
|---|---:|---:|---|
| \((15,12,11,11,11)\) | \(-8\) | \(0\) | A sum of lengths cannot be negative. |
| \((15,13,11,11,10)\) | \(0\) | \(1\) | Two consecutive cuts would have the same ideal on the quadric. |

**Why this does not finish the singleton.** A hypothetical single block \((m)\) gives only \(8m+6-4(a+b)\ge m-1\) from (6). This is compatible with arbitrarily large degrees. For example at \((6,6)\) the available sum is \(30\) and eight strict decreases are required. The [sextic analysis](../../results/sextic_single_spectral_quadric.md) already forces a single curve if the spectrum has one mark there. The present tests leave its existence undecided.

The geometric difference from the scalar Wronskian is precise. Constancy makes every unused doubled-cut test automatic. On the occupied member it forces a sequence of genuine losses of finite residual length, whose total at each fixed width is constrained by the same two degrees. A universal exclusion would need an additional restriction on how the equations realize those losses.

The [one-block decrease budget](../normal-geometry/one_block_quadric_decrease_budgets.md)
identifies individual losses and bounds their extra contribution from
the common first normal rows. The [linked residual schemes](occupied_quadric_residual_linkage.md)
give a separate scheme-level condition for arbitrary block types.

## Provenance

December 20 consolidation of `STCI-constant-polar-map.md`. The block count
and total first-cut length agree with the prior minimal annihilator and
saturated flag owners; the new identity compares ordinary and pure
intermediate cuts and the Picard obstruction forces strict loss at
constant width. Independent review reconstructed the duality and
Picard step. The [exact replay](../../computations/verify_occupied_quadric_residuals.py)
checks the numerical profiles and normal gradients in the actual control.

The [whole-pencil homogeneous identity](logarithmic_adjoint_lifting.md#whole-pencil-homogeneous-identity-for-the-two-boundary-choices) retains a joint degreewise lift at occupied members without dividing by their zero divisors.
