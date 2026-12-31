# Double sextics and contact through order six

> **Historical source.** The [later withdrawal](../git-passages.md) applies to the claimed classification in §4. The program checks selected pencils. The text itself distinguishes individual basis elements from general combinations. See the [recovery notes](README.md) for scope, replay and qualifications.

[Original lines 236–386](https://github.com/markluxton1/STCI/blob/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9/research/supplements/SEXTIC_ADE_REDUCTION.md#L236-L386)

## Double-sextic kernel, torus weight grading, and higher contact maps through order six

The numerical invariants in the table above admit a geometric and torus-equivariant refinement that explains the \(23\) vs. \(24\) joint-rank split and extends the contact analysis on \(\bigwedge^2 V_{\mathrm{triple},6}\) through orders four, five, and six (verified in [`verify_sextic_triple_toric_vgit.py`](verify_sextic_triple_toric_vgit.py)).

### 1. Identification of \(\ker(h)\) and the \(23\) vs. \(24\) joint-rank split

Let \(I_{\mathrm{triple}} \subset I_{C_0}\) be any of the three surviving \(\mathcal O(-6)\) primitive triple ideals, and write \(V_{\mathrm{triple},d} = H^0(\mathcal I_{\mathrm{triple}}(d))\). Along \(C_0\) in the dense affine chart \(x_0 = 1\), \(I_{C_0} = (m, y)\) and \(I_{\mathrm{triple}} = (q', y^3)\) where \(q' = m + \gamma(z) y^2 \equiv m \pmod{I_{C_0}^2}\).

- **Double-sextic kernel \(\ker(h) = V_{\mathrm{triple},6} \cap V_{6,2}\):** Sheaf-theoretically, \((\mathcal I_{\mathrm{triple}} + \mathcal I_{C_0}^2)/\mathcal I_{C_0}^2 = \mathcal I_{\mathrm{rib}}/\mathcal I_{C_0}^2 \cong M = \mathcal O_{\mathbf P^1}(-8)\). Twisting by \(\mathcal O_{\mathbf P^3}(6)|_{C_0} = \mathcal O_{\mathbf P^1}(24)\) gives the exact sequence of sheaves
  \[
    0 \longrightarrow \mathcal I_{\mathrm{triple}}(6) \cap \mathcal I_{C_0}^2(6) \longrightarrow \mathcal I_{\mathrm{triple}}(6) \xrightarrow{\;h\;} M(6) \cong \mathcal O_{\mathbf P^1}(16) \longrightarrow 0.
  \]
  Taking global sections identifies
  \[
    \ker\bigl(h: V_{\mathrm{triple},6} \to k[z]_{\le 16}\bigr) = V_{\mathrm{triple},6} \cap V_{6,2} = H^0\bigl(\mathcal I_{\mathrm{triple}}(6) \cap \mathcal I_{C_0}^2(6)\bigr),
  \]
  where \(V_{6,2} = H^0(\mathcal I_{C_0}^2(6))\) (\(\dim = 23\)). By the exact source-space computation above, \(h: V_{\mathrm{triple},6} \to k[z]_{\le 16}\) is surjective of rank \(17\) for all three orbits, so the double-sextic intersection \(\ker(h) = V_{\mathrm{triple},6} \cap V_{6,2}\) has dimension \(27 - 17 = 10\).
- **Cubic contact on \(\ker(h)\) and the quadric-tangency hyperplane:** Locally, \(\mathcal I_{\mathrm{triple}} \cap \mathcal I_{C_0}^2 = ((q')^2, q'y, y^3) = \mathcal I_{C_0}\cdot \mathcal I_{\mathrm{rib}}\) and \(\mathcal I_{C_0}\cdot \mathcal I_{\mathrm{triple}} = ((q')^2, q'y, y^4)\), with canonical quotient
  \[
    \frac{\mathcal I_{\mathrm{triple}} \cap \mathcal I_{C_0}^2}{\mathcal I_{C_0} \cdot \mathcal I_{\mathrm{triple}}} \cong L^{\otimes 3} = \mathcal O_{\mathbf P^1}(-18), \qquad L^{\otimes 3}(6) \cong \mathcal O_{\mathbf P^1}(6).
  \]
  Thus on \(\ker(h) = V_{\mathrm{triple},6} \cap V_{6,2}\), the cubic-contact map \(\Theta|_{\ker(h)}: \ker(h) \to H^0(L^{\otimes 3}(6)) \cong k[z]_{\le 6}\) (\(\dim = 7\)) is canonically defined with kernel \(\ker(h, \Theta) = H^0(\mathcal I_{C_0}\cdot \mathcal I_{\mathrm{triple}}(6))\), and because \(\operatorname{rank}(h) = 17 = \dim k[z]_{\le 16}\),
  \[
    \operatorname{rank}(h, \Theta) = \operatorname{rank}(h) + \operatorname{rank}\bigl(\Theta|_{\ker(h)}\bigr) = 17 + \operatorname{rank}\bigl(\Theta|_{\ker(h)}\bigr).
  \]
  Along the triple locus \(q' = 0\), the quadric \(q = U + \tfrac{1}{2} z V\) and transverse coordinate \(V = -S_0 m + B(z)y\) restrict to
  \[
    q \equiv \mu(z) y - \nu(z) y^2 \pmod{q'}, \quad V \equiv B(z)y + S_0\gamma(z)y^2 \pmod{q'},
  \]
  where \(\mu(z) := A(z) + \tfrac{1}{2} z B(z)\) and \(\nu(z) := (T_0 - \tfrac{1}{2} z S_0)\gamma(z)\). Via \(0 \to q\cdot H^0(\mathcal I_{C_0}(4)) \to V_{6,2} \to H^0(\mathcal O_Q(4,0)) \to 0\), every \(F \in V_{6,2}\) restricts on \(Q = \{q=0\}\) (where \(x_2/x_0 = z^3 + V\)) to \(P(z^3+V)V^2 = \alpha_0(z)V^2 + \beta_0(z)V^3 + O(V^4)\) for \(P(w) \in k[w]_{\le 4}\), so \(\alpha_0(z) = P(z^3)\) and \(\beta_0(z) = P'(z^3)\) satisfy the chain-rule identity \(\alpha_0'(z) = 3 z^2 \beta_0(z)\). Expanding \(F \equiv \alpha_2(z)q^2 + \alpha_1(z)qV + \alpha_0(z)V^2 + \beta_3(z)q^3 + \beta_2(z)q^2 V + \beta_1(z)q V^2 + \beta_0(z)V^3 \pmod{I_{C_0}^4}\), vanishing of the \(y^2\) coefficient modulo \(q'\) is \(\alpha_2\mu^2 + \alpha_1 B\mu + \alpha_0 B^2 \equiv 0\). At any root \(z_0\) of \(\mu(z_0) = 0\) with \(B(z_0) \ne 0\), this forces \(\alpha_0(z_0) = 0\) and \(\alpha_1(z_0) = -B(z_0)\frac{\alpha_0'(z_0)}{\mu'(z_0)} = -B(z_0)\frac{3 z_0^2}{\mu'(z_0)}\beta_0(z_0)\), leaving only the \(\alpha_1(z_0)qV + \beta_0(z_0)V^3\) contributions to \(y^3\) modulo \(q'\):
  \[
    -\Theta_F(z_0) = B(z_0)^2\left(\frac{3 z_0^2 \nu(z_0)}{\mu'(z_0)} + B(z_0)\right)\beta_0(z_0).
  \]
  1. For the two **algebraic orbits** \((A,B) = (rz, 1)\) (\(12r^2+4r+3=0\)), \(\mu(z) = (r + \tfrac{1}{2})z\) has no roots in \(k^\times\) and \(\gamma(z) \equiv 0\). Consequently, \(\Theta|_{\ker(h)}: \ker(h) \to k[z]_{\le 6}\) is **surjective of rank \(7\)**, yielding \(\operatorname{rank}(h, \Theta) = 17 + 7 = 24\) and \(\dim \ker(h, \Theta) = 10 - 7 = 3\).
  2. For the **principal orbit** \((A,B) = (1+z, -2-8z)\), \(\mu(z) = 1 - 4z^2 = (1-2z)(1+2z)\) vanishes at \(z_0 = -1/2\) and \(z_0 = +1/2\). At \(z_0 = -1/2\), \(\nu(-1/2) = 0\) and \(B(-1/2) = 2 \ne 0\), so \(-\Theta_F(-1/2) = 8\beta_0(-1/2)\) does not vanish identically. At **\(z_0 = +1/2\)**, \(\mu'(1/2) = -4\), \(\nu(1/2) = -32\), and \(B(1/2) = -6\), so
     \[
       \frac{3(1/2)^2 \nu(1/2)}{\mu'(1/2)} + B(1/2) = \frac{(3/4)(-32)}{-4} - 6 = 6 - 6 = 0 \implies \Theta_F(1/2) = 0 \quad \forall\, F \in \ker(h).
     \]
     Thus \(\operatorname{im}(\Theta|_{\ker(h)}) = \{p \in k[z]_{\le 6} : p(1/2) = 0\}\) has codimension \(1\) (**rank \(6\)**), explaining why \(\operatorname{rank}(h, \Theta) = 17 + 6 = 23\) and \(\dim \ker(h, \Theta) = 10 - 6 = 4\).
- **Universal containment of \(q \cdot V_{\mathrm{triple},4}\) in \(\ker(h, \Theta)\):** Since \(q \in H^0(\mathcal I_{C_0}(2))\) and \(V_{\mathrm{triple},4} = H^0(\mathcal I_{\mathrm{triple}}(4))\), their product \(q \cdot V_{\mathrm{triple},4}\) (\(2\)-dimensional) lies in \(H^0(\mathcal I_{C_0}\cdot \mathcal I_{\mathrm{triple}}(6)) = \ker(h, \Theta)\) for all three orbits.

### 2. Torus weight decomposition of the \(T\)-invariant algebraic orbits

Under the centered \(\mathbf G_m\)-weights \(\operatorname{wt}(x_0, x_1, x_2, x_3) = (-2, -1, 1, 2)\) (uncentered \((0, 1, 3, 4)\)), the affine substitution \(x_0 = 1, x_1 = z, x_2 = z^3 + y, x_3 = z^4 + (r + \tfrac{3}{2})zy + m\) for the algebraic orbits \((A,B) = (rz, 1)\) is strictly homogeneous of uncentered weights \(\operatorname{wt}(z, y, m) = (1, 3, 4)\). Therefore \(I_{\mathrm{alg}}\) is **\(T\)-invariant**, and its source spaces decompose into centered \(T\)-weight subspaces:

- **Degree \(4\) (\(\dim V_{\mathrm{alg},4} = 2\)):** Centered weights \(\{-4, +4\}\) (each \(1\)-dimensional), spanned explicitly by
  \[
    Q_- = (1 - \sqrt{-2}) x_0^2 q - x_1(x_0^2 x_2 - x_1^3), \qquad Q_+ = (1 + \sqrt{-2}) x_3^2 q - x_2(x_1 x_3^2 - x_2^3).
  \]
  Since \((1 - \sqrt{-2})(r + \tfrac{1}{2}) = 1\) for \(r = (-1 + 2\sqrt{-2})/6\), in the chart \(x_0 = 1\) the quartic \(Q_-\) satisfies the exact identity \(Q_-(1, z, z^3+y, z^4+(r+3/2)zy+m) = (1 - \sqrt{-2})m\) with zero pure-\(y\) tail to all orders.
- **Degree \(5\) (\(\dim V_{\mathrm{alg},5} = 11\)):** Centered weights \(\{-6, -5, -3, -2, -1, 0, 1, 2, 3, 5, 6\}\), each of dimension \(1\).
- **Degree \(6\) (\(\dim V_{\mathrm{alg},6} = 27\)):** Centered weights \(w \in [-8, 8]\) with symmetric profile
  \[
    \dim V_{\mathrm{alg},6}[w] = (1, 1, 1, 1, 2, 2, 2, 2, 3, 2, 2, 2, 2, 1, 1, 1, 1) \quad (w = -8, \dots, 8).
  \]
  More generally, for \(F \in V_{\mathrm{alg},6}[w]\), the coefficient of \((q')^a y^b\) in \(F\) is a scalar multiple of \(z^{w + 12 - 4a - 3b}\); in particular, \(h_F(z) = \alpha_F z^{w+8}\) (\(\deg_z h_F = w + 8 \in \{0, \dots, 16\}\)) and \(\Theta_F(z) = -K_F(z) = \beta_F z^{w+3}\) (\(\deg_z \Theta_F = w + 3 \in \{0, \dots, 11\}\) for \(w \ge -3\), and \(\Theta_F \equiv 0\) for \(w \in \{-8, -7, -6, -5, -4\}\)).
- **Endpoint proportionality at \(p_\infty\) and the \(3\)-dimensional joint kernel:** For \(w \in \{4, 5, 6, 7, 8\}\), \(V_{\mathrm{alg},6}[w]\) is spanned modulo \(\ker(h, \Theta)\) by \(M_{w-4} Q_+\) where \(M_{w-4}\) is a monomial quadric of centered weight \(w-4\) restricting to \(z^w\) on \(C_0\). Because \(Q_+ \in (m, y^3)\) has no \(y^1, y^2\) terms, multiplying by \(M_{w-4}\) scales both \(h_{Q_+}\) and \(\Theta_{Q_+}\) by \(z^{w-4}\), locking the top \(5\) coefficients of \(\Theta_F\) to the top \(5\) coefficients of \(h_F\):
  \[
    [\Theta_F]_d = \lambda_0 \, [h_F]_{d+5} \quad \text{for } d \in \{7, 8, 9, 10, 11\}, \qquad \lambda_0 = \frac{28 + 16\sqrt{-2}}{81}.
  \]
  The \(10\)-dimensional double-sextic subspace \(\ker(h) = V_{\mathrm{alg},6} \cap V_{6,2}\) is supported in weights \(w \in [-4, 4]\) with profile \((1, 1, 1, 1, 2, 1, 1, 1, 1)\), and the \(3\)-dimensional joint kernel \(\ker(h, \Theta)\) is supported in weights \(\{-4, 0, +4\}\) (spanned by \(q Q_-\) in weight \(-4\), \(q Q_+\) in weight \(+4\), and a unique weight-\(0\) generator).

### 3. Bilinear contact tower \(\Omega_3, \Omega_4, \Omega_5\), the non-proper quintic hull, and order-six exclusion on \(\ker(h, \Theta)\)

Along any generically curvilinear length-\(9\) intersection \(V(F, G)\) containing the triple locus \(I_{\mathrm{triple}} = (q', y^3)\) with \((h_F, h_G) \ne (0,0)\), the local parameter \(q' = m + \gamma y^2\) vanishes to order \(\ge 3\) in \(y\), so \((q')^2\) vanishes to order \(\ge 6\) in \(y\). Modulo \(y^6\), every \(F \in V_{\mathrm{triple},6}\) is therefore **strictly linear in \(q'\)**:
\[
  F(z, q', y) \equiv R_F(z, y) + A_F(z, y) q' \pmod{y^6}, \qquad
  R_F(z, y) = \sum_{n=3}^5 \Phi_{n,F}(z) y^n, \quad
  A_F(z, y) = h_F(z) + E_F(z) y + A_{2,F}(z) y^2,
\]
where \(\Phi_{3,F}(z) = -\Theta_F(z)\). Eliminating \(q'\) modulo \(y^6\) via \(A_F(z, y) R_G(z, y) - A_G(z, y) R_F(z, y) \equiv 0 \pmod{y^6}\) yields **three** alternating bilinear contact maps on \(\bigwedge^2 V_{\mathrm{triple},6}\) (\(\dim = \binom{27}{2} = 351\)):
\[
\begin{aligned}
  \Omega_3(F \wedge G) &= h_F \Phi_{3,G} - h_G \Phi_{3,F} \in H^0\bigl(M(6) \otimes L^{\otimes 3}(6)\bigr) = H^0\bigl(\mathcal O_{\mathbf P^1}(22)\bigr) \quad (\dim = 23), \\
  \Omega_4(F \wedge G) &= (h_F \Phi_{4,G} - h_G \Phi_{4,F}) + (E_F \Phi_{3,G} - E_G \Phi_{3,F}), \\
  \Omega_5(F \wedge G) &= (h_F \Phi_{5,G} - h_G \Phi_{5,F}) + (E_F \Phi_{4,G} - E_G \Phi_{4,F}) + (A_{2,F} \Phi_{3,G} - A_{2,G} \Phi_{3,F}).
\end{aligned}
\]
On \(\ker(\Omega_3)\), \(\Omega_4\) lands in \(H^0(M(6) \otimes L^{\otimes 4}(6)) = H^0(\mathcal O_{\mathbf P^1}(16))\) (\(\dim = 17\)), and on \(\ker(\Omega_3, \Omega_4)\), \(\Omega_5\) lands in \(H^0(M(6) \otimes L^{\otimes 5}(6)) = H^0(\mathcal O_{\mathbf P^1}(10))\) (\(\dim = 11\)).

1. **Exact joint surjectivity of \((\Omega_3, \Omega_4, \Omega_5)\) on all three orbits:**
   For both the principal orbit and the two conjugate algebraic orbits, the three stages \(\Omega_3\), \(\Omega_4|_{\ker(\Omega_3)}\), and \(\Omega_5|_{\ker(\Omega_3, \Omega_4)}\) are **surjective**, with exact cumulative ranks
   \[
     \operatorname{rank}(\Omega_3) = 23, \qquad
     \operatorname{rank}(\Omega_3, \Omega_4) = 23 + 17 = 40, \qquad
     \operatorname{rank}(\Omega_3, \Omega_4, \Omega_5) = 23 + 17 + 11 = 51,
   \]
   cutting out a linear subspace \(\ker(\Omega_3, \Omega_4, \Omega_5) \subset \bigwedge^2 V_{\mathrm{triple},6}\) of dimension \(351 - 51 = 300\). On the \(T\)-invariant algebraic orbits, \(\bigwedge^2 V_{\mathrm{alg},6}\) decomposes into \(31\) Plücker weight blocks \(W = w_1 + w_2 \in [-15, 15]\), on which \(\Omega_3\) has \(23\) rank-\(1\) blocks (\(W \in [-11, 11]\)), \(\Omega_4\) adds \(17\) independent rank-\(1\) conditions (\(W \in [-8, 8]\)), and \(\Omega_5\) adds \(11\) independent rank-\(1\) conditions (\(W \in [-5, 5]\)).
2. **Exact saturation of \(\ker(\Omega_3, \Omega_4, \Omega_5)\) by non-proper quintic-factor pencils:**
   Every non-proper sextic pair \((P_5 L_1, P_5 L_2)\) sharing a quintic factor \(P_5 \in V_{\mathrm{triple},5}\) (\(\dim = 11\), \(L_1, L_2 \in S_1\)) contains the surface \(V(P_5) \supset V(I_{\mathrm{triple}})\) and therefore vanishes identically under \(\Omega_3, \Omega_4, \Omega_5\). On the algebraic orbits, the image of \(\operatorname{Sym}^2 V_{\mathrm{alg},5} \otimes \bigwedge^2 S_1 \to \bigwedge^2 V_{\mathrm{alg},6}\) spanned by these non-proper quintic-factor bivectors \((P_5 L_1) \wedge (P_5 L_2)\) has exact dimension **\(300\)** (while non-proper quartic-factor bivectors \(\operatorname{im}(\operatorname{Sym}^2 V_{\mathrm{alg},4} \otimes \bigwedge^2 S_2)\) span a \(135\)-dimensional subspace). Consequently,
   \[
     \ker(\Omega_3, \Omega_4, \Omega_5) = \operatorname{span}\bigl\{(P_5 L_1) \wedge (P_5 L_2) : P_5 \in V_{\mathrm{alg},5},\; L_1, L_2 \in S_1\bigr\} \subset \bigwedge^2 V_{\mathrm{alg},6}.
   \]
   Thus **no linear map on the exterior square \(\bigwedge^2 V_{\mathrm{triple},6}\) can impose more than the \(51\) conditions \((\Omega_3, \Omega_4, \Omega_5)\)**. Any further reduction must restrict to decomposable \(2\)-vectors \(F \wedge G \in \operatorname{Gr}(2, V_{\mathrm{triple},6})\) (imposing the quadratic Plücker relations) and use the contact stages at orders \(6, 7, 8\), where the quadratic \((q')^2\) coefficient \(B_{0,F}(z) (q')^2\) enters at order \(y^6\).
3. **Order-six exclusion of basis pencils with \(F_0 \in \ker(h, \Theta)\) (\(\dim h(W) = 1\) regime):**
   If a pencil \(W = \langle F_0, G \rangle \in \operatorname{Gr}(2, V_{\mathrm{triple},6})\) has \(\dim h(W) = 1\) (with \(F_0 \in \ker(h) \setminus \{0\}\) and \(h_G \ne 0\)), then \(\Omega_3(F_0 \wedge G) = h_G \Theta_{F_0} = 0\) forces \(F_0 \in \ker(h, \Theta)\) (\(\dim = 3\) on algebraic, \(\dim = 4\) on principal):
   - For each basis generator \(F_0 = q Q_4 \in q \cdot V_{\mathrm{triple},4} \subset \ker(h, \Theta)\), imposing \(\Omega_4(F_0 \wedge G) = \Omega_5(F_0 \wedge G) = 0\) cuts out the \(10\)-dimensional subspace \(G \in Q_4 \cdot S_2\), where every pair shares the quartic common factor \(Q_4\) (\(\gcd(F_0, G) = Q_4\)).
   - For each remaining basis generator \(F_0\) of \(\ker(h, \Theta)\) outside \(q \cdot V_{\mathrm{triple},4}\) (the unique weight-\(0\) generator on the algebraic orbits, and the three generators \(F_{0,1}, F_{0,2}, F_{0,3}\) on the principal orbit), imposing \(\Omega_4(F_0 \wedge G) = \Omega_5(F_0 \wedge G) = 0\) leaves a \(2\)-dimensional subspace \(\langle F_0, G \rangle \subset V_{\mathrm{triple},6}\) (a unique pencil modulo \(F_0\), with \(\operatorname{rank}(h) = 1\)). Because \(h_{F_0} = \Phi_{3,F_0} = 0\), the \((q')^2\) coefficient \(B_{0,G}\) of \(G\) enters \(A_G F_0 - A_{F_0} G\) only at order \(y^7\), so the order-\(y^6\) contact resultant on \(\langle F_0, G \rangle\) is
     \[
       R_6(F_0, G) = h_G(z)\bigl[A_G(z,y) R_{F_0}(z,y) - A_{F_0}(z,y) R_G(z,y)\bigr]_{y^6} + B_{0,F_0}(z)\,\Phi_{3,G}(z)^2,
     \]
     which is **nonzero** on all four basis pencils. The general \(\dim h(W) = 2\) locus and arbitrary linear combinations in \(\ker(h, \Theta)\) remain open.

### 4. Ideal generation in degrees \(\le 6\), \((4,4)\) liaison structure, and complete classification of \(T\)-fixed pencils in \(\operatorname{Gr}(2, V_{\mathrm{alg},6})^T\)

Evaluating the graded multiplication maps \(\mu_{4,1}: V_{\mathrm{triple},4} \otimes S_1 \to V_{\mathrm{triple},5}\), \(\mu_{4,2}: V_{\mathrm{triple},4} \otimes S_2 \to V_{\mathrm{triple},6}\), and \(\mu_{5,1}: V_{\mathrm{triple},5} \otimes S_1 \to V_{\mathrm{triple},6}\) on all three surviving \(\mathcal O(-6)\) orbits (verified in [`verify_sextic_triple_toric_vgit.py`](verify_sextic_triple_toric_vgit.py)) establishes:

1. **Zero minimal generators in degree six on all three orbits:**
   For both the principal orbit and the two conjugate algebraic orbits,
   \[
     \dim(V_{\mathrm{triple},4} \cdot S_1) = 8 \subset V_{\mathrm{triple},5} \;\; (\dim 11), \qquad
     \dim(V_{\mathrm{triple},4} \cdot S_2) = 20 \subset V_{\mathrm{triple},6} \;\; (\dim 27), \qquad
     \dim(V_{\mathrm{triple},5} \cdot S_1) = 27 = \dim V_{\mathrm{triple},6}.
   \]
   Thus \(I_{\mathrm{triple}}\) is generated in degrees \(\le 6\) by **\(2\) quartics and \(3\) quintics**, with \(V_{\mathrm{triple},6} = V_{\mathrm{triple},5} \cdot S_1\) (zero minimal generators in degree \(6\)).
2. **Direct \((4,4)\) liaison structure and degree-six syzygies of \(I_{\mathrm{alg}}\):**
   On the algebraic orbit, the complete intersection \(V(Q_-, Q_+)\) of degree \(4 \times 4 = 16\) decomposes into the primitive triple curve \(Z_{\mathrm{alg}}\) (degree \(12\)) and a \(T\)-invariant smooth rational quartic curve \(C_{\mathrm{res}}\) (degree \(4\)), cut out on the smooth chart \(V(Q_-) \cap U_0 = \{q' = 0\}\) by
   \[
     Q_+|_{q'=0}(z, y) = y^3\left(\frac{20 - 4\sqrt{-2}}{27}\, z^3 + y\right).
   \]
   The three minimal quintic generators \(P_{-1}, P_0, P_{+1} \in V_{\mathrm{alg},5}\) in centered weights \(-1, 0, +1\),
   \[
   \begin{aligned}
     P_{-1} &= \tfrac{5+\sqrt{-2}}{3} x_0^2 x_1 x_3^2 + \tfrac{1-\sqrt{-2}}{3} x_0^2 x_2^3 - 3 x_0 x_1^2 x_2 x_3 + x_1^3 x_2^2, \\
     P_0 &= \tfrac{1-\sqrt{-2}}{3} x_0^2 x_2^2 x_3 - \tfrac{5+\sqrt{-2}}{9} x_0 x_1^2 x_3^2 + \tfrac{-7+4\sqrt{-2}}{9} x_0 x_1 x_2^3 + x_1^3 x_2 x_3, \\
     P_{+1} &= \tfrac{5-\sqrt{-2}}{3} x_0^2 x_2 x_3^2 - 3 x_0 x_1 x_2^2 x_3 + \tfrac{1+\sqrt{-2}}{3} x_1^3 x_3^2 + x_1^2 x_2^3,
   \end{aligned}
   \]
   are the liaison generators of \(I_{\mathrm{alg}} = ((Q_-, Q_+) : I_{C_{\mathrm{res}}})\), satisfying \(P_u|_{q'=0} = \alpha_u z^{u+1} y^3\) and linked in degree \(6\) by five linear syzygies (one in each weight \(w \in \{-2, -1, 0, +1, +2\}\)):
   \[
   \begin{aligned}
     w = -2:\quad & x_1 P_{-1} + 3 x_0 P_0 - x_2^2 Q_- = 0, \\
     w = -1:\quad & x_1 P_0 + \tfrac{7 - 4\sqrt{-2}}{9} x_0 P_{+1} - x_2 x_3 Q_- = 0, \\
     w = \phantom{+}0:\quad & x_2 P_{-1} - x_1 P_{+1} + \tfrac{1+\sqrt{-2}}{3} x_3^2 Q_- - \tfrac{1-\sqrt{-2}}{3} x_0^2 Q_+ = 0, \\
     w = +1:\quad & x_3 P_{-1} - x_2 P_0 - \tfrac{7 - 4\sqrt{-2}}{9} x_0 x_1 Q_+ = 0, \\
     w = +2:\quad & x_3 P_0 - \tfrac{7 - 4\sqrt{-2}}{27} x_2 P_{+1} + \tfrac{7 - 4\sqrt{-2}}{27} x_1^2 Q_+ = 0.
   \end{aligned}
   \]
   In particular, on \(U_0 = \{x_0 = 1\}\), \(I_{\mathrm{alg}}|_{U_0} = (Q_-|_{U_0}, P_{-1}|_{U_0}) = (q', y^3)\) is a global complete intersection, and for all \(w \le -4\) (resp. \(w \ge +4\)), \(V_{\mathrm{alg},6}[w] = (Q_- \cdot S_2)[w]\) (resp. \((Q_+ \cdot S_2)[w]\)).
3. **Complete classification of \(T\)-fixed pencils \(W_0 \in \operatorname{Gr}(2, V_{\mathrm{alg},6})^T\) through order six:**
   Over \(U_{01} = \{x_0 x_1 \ne 0\} \cong \mathbf G_m \times \mathbf A^2_{(Q', Y)}\) with dimensionless transverse coordinates \(Q' = z^{-4}q'\) and \(Y = z^{-3}y = X_2 - 1\), every \(F \in V_{\mathrm{alg},6}[w]\) factors as \(F(1, z, z^3 X_2, z^4 X_3) = z^{w+12}\Phi_F(Q', Y)\) with \(\Phi_F \in \mathbf Q(\sqrt{-2})[Q', Y]\). A \(T\)-fixed pencil \(W_0 \in \operatorname{Gr}(2, V_{\mathrm{alg},6})^T\) is either a \(2\)-plane inside a single weight space \(V_{\mathrm{alg},6}[w]\) (\(w_1 = w_2 = w\)) or a span \(\langle F_1, F_2 \rangle\) with \(F_i \in V_{\mathrm{alg},6}[w_i]\) (\(w_1 < w_2\)). Across all \(\binom{17+1}{2} = 153\) weight pairs \((w_1, w_2)\):
   - **Linear contact stages \((\Omega_3, \Omega_4, \Omega_5)\):** Every decomposable bivector \(F_1 \wedge F_2 \in \ker(\Omega_3, \Omega_4, \Omega_5)\) lies in the common-factor locus \(\Delta_{\mathrm{cf}}(4) \cup \Delta_{\mathrm{cf}}(5)\) (sharing a common factor \(Q_\pm \in V_{\mathrm{alg},4}\) or \(P_w \in V_{\mathrm{alg},5}\)), **except for three isolated coprime \(T\)-fixed pencils**:
     1. In \((w_1, w_2) = (0, 0)\): the unique \(2\)-plane \(W_0 \subset V_{\mathrm{alg},6}[0]\) in \(\ker(\Omega_3, \Omega_4, \Omega_5)\) cut out in the weight-\(0\) basis \((e_{12}, e_{13}, e_{14})\) by \(x_0 - \tfrac{17 - 56\sqrt{-2}}{81} x_1 + \tfrac{16 + 14\sqrt{-2}}{81} x_2 = 0\).
     2. In \((w_1, w_2) = (-1, 0)\) and symmetrically \((0, +1)\): the third root \(\tfrac{-262 - 1249\sqrt{-2}}{19683} u + \tfrac{-7 - 4\sqrt{-2}}{81} v = 0\) of the \(3 \times 3\) contact determinant \(\det(u A + v B) = 0\) on \(V_{\mathrm{alg},6}[-1] \times V_{\mathrm{alg},6}[0]\) (the other two roots \(u = 0\) and \(v = 0\) being \((x_2 x_3 Q_-) \wedge (x_3^2 Q_-)\) and \((x_0 P_{+1}) \wedge (x_1 P_{+1})\)).
     (On \((w_1, w_2) = (-1, +1)\), the \(2\)-dimensional kernel of \((\Omega_3, \Omega_4, \Omega_5)\) in \(V_{\mathrm{alg},6}[-1] \otimes V_{\mathrm{alg},6}[+1]\) is tangent to the Segre quadric \(\mathbf P^1 \times \mathbf P^1\) with discriminant \(0\), collapsing to the double root \((x_1 P_0) \wedge (x_2 P_0)\).)
   - **Order-six exclusion of all three coprime \(T\)-fixed pencils:** At order \(y^6\), all three isolated coprime \(T\)-fixed pencils fail the order-\(6\) contact condition and have exact local colength
     \[
       \dim_{\mathbf Q(\sqrt{-2})} \frac{\mathbf Q(\sqrt{-2})[[Q', Y]]}{(\Phi_{F_1}, \Phi_{F_2})} = 6 < 9
     \]
     along \(C_0\) (leaving a \(T\)-invariant residual curve of degree \(36 - 24 = 12\)).
   - **Consequence:** **Every \(T\)-fixed pencil \(W_0 \in \operatorname{Gr}(2, V_{\mathrm{alg},6})^T\) satisfying the contact conditions through order \(y^6\) is non-proper**, lying in the common-factor indeterminacy locus \(\Delta_{\mathrm{cf}}(4) \cup \Delta_{\mathrm{cf}}(5) \subset \operatorname{Gr}(2, V_{\mathrm{alg},6})\). Excluding moving coprime pencils \(W_t \to W_0 \in \Delta_{\mathrm{cf}}(4) \cup \Delta_{\mathrm{cf}}(5)\) therefore reduces to the blowup analysis of the common-factor strata recorded in [`vgit_surface_pairs_and_full_limits.md`, §8](vgit.md).
