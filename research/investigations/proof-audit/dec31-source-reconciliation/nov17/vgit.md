# Surface pairs and common-factor limits

> **Historical source.** Keep the raw-limit saturation qualification in §7.1. The general argument for (12) in §8.3 has a [recorded counterexample](../git-passages.md). Two blowup examples do not settle that objection. See the [recovery notes](README.md) for scope, replay and qualifications.

[Original lines 418–569](https://github.com/markluxton1/STCI/blob/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9/research/synthesis/vgit_surface_pairs_and_full_limits.md#L418-L569)

## 7. Common-factor rank-drop law, prime-ideal boundary dichotomy, and the double-sextic sub-Grassmannian

We now record the exact multiplication-map rank drop across the common-factor boundary \(\Delta_d^{\mathrm{cf}} = X_d \setminus U_d\), the boundary dichotomy forced by \(J_0 \subset I_C\) on \(\Gamma_6^{\mathrm{supp}}\), and the VGIT Plücker weight range on the double-sextic sub-Grassmannian \(\operatorname{Gr}(2, V_{6,2}) \subset X_6\) (verified in [`verify_vgit_surface_pairs.py`](verify_vgit_surface_pairs.py)).

### 7.1 Universal rank-drop and degreewise cancellation-degree lemma on \(\Gamma_d\)

Stratify the non-proper boundary \(\Delta_d^{\mathrm{cf}} = X_d \setminus U_d\) by the common-factor degree \(e = \deg \gcd(W_0) \in \{1, \dots, d-1\}\):
\[
  \Delta_d^{\mathrm{cf}}(e) := \bigl\{[W_0] \in X_d : \deg \gcd(W_0) = e\bigr\}.
\]
Every \(W_0 \in \Delta_d^{\mathrm{cf}}(e)\) factors uniquely up to scalars as \(W_0 = D_e \cdot W'_{d-e}\), where \(D_e = \gcd(W_0) \in S_e\) and \(W'_{d-e} = \langle A_{d-e}, B_{d-e} \rangle \in \operatorname{Gr}(2, S_{d-e})\) is a coprime pencil (\(\gcd(A_{d-e}, B_{d-e}) = 1\)).

**Lemma (Common-factor rank drop and first degreewise cancellation degree).** Let \([W_0] \in \Delta_d^{\mathrm{cf}}(e)\) with \(1 \le e \le d-1\), and let \(H_{\mathrm{CI}(d,d)}(n) = 2 N_{n-d} - N_{n-2d}\) be the Hilbert function of a proper \((d,d)\) complete intersection in \(\mathbf P^3\).
1. *(Exact syzygy and rank drop in all characteristics:)* Because \(A_{d-e}, B_{d-e}\) form a regular sequence in \(S\), the kernel of the multiplication map \(\mu_n(W_0): W_0 \otimes S_{n-d} \to S_n\) is a free \(S\)-module of rank \(1\) generated in degree \(2d - e\) by the cancelled Koszul syzygy \((B_{d-e}, -A_{d-e})\). Hence for every \(n \ge 0\),
   \[
     \dim(W_0)_n = 2 N_{n-d} - N_{n - 2d + e}, \qquad
     \Delta\operatorname{rank}_n(e) := H_{\mathrm{CI}(d,d)}(n) - \dim(W_0)_n = N_{n - 2d + e} - N_{n - 2d}. \tag{10}
   \]
2. *(Degreewise Grassmannian limit and saturation comparison:)* For any one-parameter family \(W_\tau \in U_d\) converging to \((W_0, J_0) \in \Gamma_d\), let \(L_n := \lim_{\tau\to 0} (W_\tau)_n \in \operatorname{Gr}(H_{\mathrm{CI}(d,d)}(n), S_n)\) be the degreewise limit subspace. Since \((W_0)_n \subset L_n \subset (J_0)_n\):
   - For all \(n < 2d - e\), \(\dim(W_0)_n = 2 N_{n-d} = \dim L_n\), so \(L_n = (W_0)_n\).
   - At \(n = 2d - e\), \(\dim L_{2d-e} - \dim(W_0)_{2d-e} = N_0 - N_{-e} = 1\), so \(L_{2d-e}\) contains a unique projective cancellation line \([G_{2d-e}] \in \mathbf P\bigl(S_{2d-e}/(W_0)_{2d-e}\bigr)\). If \(W_\tau = \langle D_e A_{d-e} + \tau^k \tilde F_d + O(\tau^{k+1}),\, D_e B_{d-e} + \tau^k \tilde G_d + O(\tau^{k+1})\rangle\) with \(B_{d-e}\tilde F_d - A_{d-e}\tilde G_d \notin (W_0)_{2d-e}\), then \(G_{2d-e} = B_{d-e}\tilde F_d - A_{d-e}\tilde G_d\) spans \(L_{2d-e}/(W_0)_{2d-e}\).
   - Because \(J_0 = L^{\mathrm{sat}}\) is the saturation of \(L = \bigoplus_{n\ge 0} L_n\), we have \(\dim\bigl((J_0)_n/(W_0)_n\bigr) \ge \dim\bigl(L_n/(W_0)_n\bigr) = N_{n-2d+e} - N_{n-2d}\) for all \(n \ge 0\), with equality for all \(n \gg 0\), and equality for all \(n \ge 0\) **if and only if the raw degreewise limit \(L\) is already saturated** (\(H^0_{\mathfrak m}(S/L) = 0\), i.e. \(J_0 = L\)). (Arithmetic Cohen–Macaulayness of the saturation \(J_0\) alone does not force \(J_0 = L\) or preclude additional saturation generators in degrees \(< 2d - e\).)
   - At a \(T\)-fixed boundary point \((W_0, J_0) \in (\Gamma_d^{\mathrm{supp}})^T\) in characteristic zero with \(D_e \in I_C\), both \(D_e\) and the cancellation representative \(G_{2d-e} \in L_{2d-e} \subset (J_0)_{2d-e} \subset I_C\) are \(T\)-eigenforms in \(I_C\). By the unpromoted eigenform theorem in [EQUIVARIANT_DEGREE_BOUNDS.md](https://github.com/markluxton1/STCI/blob/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9/research/supplements/EQUIVARIANT_DEGREE_BOUNDS.md), \(V(D_e, G_{2d-e})\) cannot be sole-supported on \(C\) if \(\gcd(D_e, G_{2d-e}) = 1\), while if \(\gcd(D_e, G_{2d-e}) \ne 1\) then \((W_0, G_{2d-e})\) still fails to saturate to an \(I_C\)-primary ideal; thus the single degree-\((2d-e)\) cancellation class never suffices by itself to generate a supported characteristic-zero limit \(J_0\).

Formula (10) explains why the saturated degreewise limit in the residual control (4) (where \(W_- = \langle q^3, b_4 q\rangle\) has \(\gcd(W_-) = q\) of degree \(e = 2\) and \(L\) is already saturated) acquires its extra minimal generator in degree \(2\cdot 6 - 2 = 10\) with character discrepancy proportional to \(N_{n-10} - N_{n-12}\) in (6).

### 7.2 Prime-ideal dichotomy on the supported graph boundary \(\Gamma_6^{\mathrm{supp}}\)

Suppose \((W_0, J_0) \in \Gamma_6^{\mathrm{supp}} \subset X_6 \times H_9\) lies over \(\Delta_6^{\mathrm{cf}}(e)\) (\(1 \le e \le 5\)), and write \(W_0 = D_e \cdot \langle A_{6-e}, B_{6-e}\rangle\) with \(\gcd(A_{6-e}, B_{6-e}) = 1\). Because \(D_e \cdot (A_{6-e}, B_{6-e}) = (W_0) \subset J_0 \subset I_C\) and \(I_C\) is a **prime ideal**, every such boundary pencil falls into one of two geometric types:

1. **Carrier-factor boundary (\(D_e \in V_e = H^0(\mathcal I_C(e))\), \(e \in \{2, 3, 4, 5\}\)):**
   Since \(V_1 = 0\), a common factor vanishing on \(C\) must have degree \(e \in \{2, 3, 4, 5\}\), with first degreewise cancellation degree \(12 - e \in \{10, 9, 8, 7\}\). The centered \(T\)-weight profiles of the carrier-factor spaces \(V_e\) (\(e = 2, 3, 4, 5\)) are:

   | Degree \(e\) | \(\dim V_e\) | Centered weight range | Centered weight profile of \(V_e\) | First cancellation degree \(12 - e\) |
   | :---: | :---: | :---: | :--- | :---: |
   | \(2\) | \(1\) | \(0 \dots 0\) | \([1]\) (spanned by \(q\)) | \(10\) |
   | \(3\) | \(7\) | \(-3 \dots 3\) | \([1, 1, 1, 1, 1, 1, 1]\) | \(9\) |
   | \(4\) | \(18\) | \(-5 \dots 5\) | \([1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1]\) | \(8\) |
   | \(5\) | \(35\) | \(-7 \dots 7\) | \([1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 1]\) | \(7\) |

   In particular, for \(e = 2\), \(D_2 = q\) has centered weight \(0\), so the carrier-factor stratum \(q \cdot \operatorname{Gr}(2, S_4)_{\mathrm{prop}} \subset \Delta_6^{\mathrm{cf}}(2)\) has dimension \(2(35 - 2) = 66\) and centered Plücker weights in \([-15, 15]\) (since \(S_4[\pm 8]\) are \(1\)-dimensional).

2. **Coprime-carrier-pencil boundary (\(D_e \notin I_C\) and \(\langle A_{6-e}, B_{6-e}\rangle \in U_{6-e} \subset \operatorname{Gr}(2, V_{6-e})\), \(e \in \{1, 2, 3\}\)):**
   If \(D_e \notin I_C\), primality of \(I_C\) forces both \(A_{6-e}\) and \(B_{6-e}\) into \(V_{6-e} = H^0(\mathcal I_C(6-e))\), so \(\langle A_{6-e}, B_{6-e}\rangle \in U_{6-e}\) is a proper complete-intersection pencil of degree \((6-e, 6-e)\) containing \(C\). Because \(V_1 = 0\) and \(\dim V_2 = 1\) (\(\operatorname{Gr}(2, V_2) = \emptyset\)), this type is **impossible for \(e \in \{4, 5\}\)**: it can occur only for \(e \in \{1, 2, 3\}\) (\(6 - e \in \{5, 4, 3\}\)). Furthermore, at any \(T\)-fixed point \((W_0, J_0)\) of this type in characteristic zero, \(\langle A_{6-e}, B_{6-e}\rangle \in U_{6-e}^T\) is a \(T\)-invariant proper complete intersection containing \(C\); by the unpromoted eigenform theorem in [EQUIVARIANT_DEGREE_BOUNDS.md](https://github.com/markluxton1/STCI/blob/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9/research/supplements/EQUIVARIANT_DEGREE_BOUNDS.md), \(V(A_{6-e}, B_{6-e})\) cannot be sole-supported on \(C\), so it has a non-empty residual curve \(R' \not\subset C\) of degree \((6-e)^2 - 4m'\), and the extra generators of \(J_0\) modulo \((W_0)\) must vanish on \(C\) while cutting out \(I_C\)-primary support by eliminating \(R'\).

### 7.3 Plücker weight range on the double-sextic sub-Grassmannian \(X_{6,2} = \operatorname{Gr}(2, V_{6,2})\)

By the quadric-restriction flag sequence in [ACTUAL_EQUATION_SPACES.md, Eq. (1)–(3)](https://github.com/markluxton1/STCI/blob/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9/research/supplements/ACTUAL_EQUATION_SPACES.md) and the \(T\)-weight decomposition in [toric_sextic_residuals_and_limits.md, §§6–7](https://github.com/markluxton1/STCI/blob/1fd85da10ae1ac66dcafdfeabb9ecedba6e4d2c9/research/synthesis/toric_sextic_residuals_and_limits.md), the double-sextic space \(V_{6,2} = H^0(\mathcal I_C^2(6))\) has dimension \(23\) and centered \(T\)-weight profile \((1, 1, 2, 2, 2, 2, 3, 2, 2, 2, 2, 1, 1)\) on \(w \in [-6, 6]\) (\(\dim V_{d,2}[w] = \max(0, \dim S_d[w] - 3)\) for all \(d \ge 5\)). On the \(42\)-dimensional double-sextic sub-Grassmannian \(X_{6,2} := \operatorname{Gr}(2, V_{6,2}) \subset X_6\), the exterior square \(\bigwedge^2 V_{6,2}\) has dimension \(\binom{23}{2} = 253\) and its centered Plücker weights fill the \(23\) integers **\(-11, \dots, 11\)** (since \(V_{6,2}[\pm 6]\) are \(1\)-dimensional), giving \(22\) open VGIT chambers and at most \(23 \cdot 24 / 2 = 276\) extremal-weight blocks.

## 8. Inductive factorization stratification of \(\mathbf P(V_d)\) and the Hilbert–Burch common-factor blowup resolution

To resolve the rational map \(\mathbf P(V_d) \times \mathbf P(V_d) \dashrightarrow X_d = \operatorname{Gr}(2, V_d) \dashrightarrow \operatorname{Hilb}^{P_{d,d}}(\mathbf P^3)\) across the common-factor boundary \(\Delta_d^{\mathrm{cf}} = X_d \setminus U_d\), we first stratify each projective equation space \(\mathbf P(V_d)\) (\(2 \le d \le 6\)) by how its elements factor in the UFD \(S = k[x_0, x_1, x_2, x_3]\), and then stratify \(X_d = \operatorname{Gr}(2, V_d)\) by common factors ordered by increasing dimension.

### 8.1 Inductive factorization stratification of \(\mathbf P(V_d)\) for \(2 \le d \le 6\)

Because \(I_C\) is a prime ideal and \(V_1 = H^0(\mathcal I_C(1)) = 0\), any factorization \(F = F_1 \cdots F_r\) of \(F \in V_d\) into irreducible homogeneous polynomials in \(S\) contains **at least one irreducible factor \(F_1 \in V_e^{\mathrm{irr}}\) for some \(2 \le e \le d\)**, while the remaining product \(B_{d-e} = F_2 \cdots F_r\) lies in \(S_{d-e}\) (and belongs to \(V_{d-e}\) if and only if at least two irreducible factors of \(F\) vanish on \(C\), in which case \(F \in H^0(\mathcal I_C^2(d)) = V_{d,2}\)). Since \(S\) is a UFD, multiplication of irreducible factors is generically finite-to-one onto its image, so the factorization stratification of \(\mathbf P(V_d)\) is built **inductively** from the lower-degree irreducible strata \(\mathbf P(V_e)^{\mathrm{irr}}\) (\(2 \le e < d\)) and the ambient factorization strata of \(\mathbf P(S_{d-e})\):

1. **\(d = 2\) (\(\mathbf P(V_2) = \{[q]\}\), \(\dim 0\)):**
   A single irreducible point \([q] = [x_0 x_3 - x_1 x_2]\).
2. **\(d = 3\) (\(\mathbf P(V_3) \cong \mathbf P^6\), \(\dim 6\)):**
   - Reducible stratum \([2_{\mathrm{irr}} \cdot 1]\): \(q \cdot \mathbf P(S_1) \cong \mathbf P^3\) (\(\dim 3\)).
   - Open irreducible stratum \([3_{\mathrm{irr}}]\): \(\mathbf P(V_3)^{\mathrm{irr}} = \mathbf P(V_3) \setminus (q \cdot \mathbf P(S_1))\) (\(\dim 6\)).
3. **\(d = 4\) (\(\mathbf P(V_4) \cong \mathbf P^{17}\), \(\dim 17\)):**
   - Double-carrier point \([2_{\mathrm{irr}}^2]\): \(\{[q^2]\} = \mathbf P(V_{4,2})\) (\(\dim 0\)).
   - Quadric-carrier reducible strata: \(q \cdot \operatorname{Sym}^2 \mathbf P(S_1)\) (\(\dim 6\), Type \([2_{\mathrm{irr}} \cdot 1^2]\), containing the \(\dim 3\) diagonal \(q \cdot \{L^2\}\)) inside \(q \cdot \mathbf P(S_2) \cong \mathbf P^9\) (\(\dim 9\), with open stratum \(q \cdot (\mathbf P(S_2)^{\mathrm{irr}} \setminus \{[q]\})\) of Type \([2_{\mathrm{irr}} \cdot 2_{\mathrm{amb,irr}}]\)).
   - Cubic-carrier reducible stratum \([3_{\mathrm{irr}} \cdot 1]\): \(\mathbf P(V_3)^{\mathrm{irr}} \times \mathbf P(S_1)\) (\(\dim 6 + 3 = 9\), whose closure meets \(q \cdot \mathbf P(S_2)\) along \(q \cdot \operatorname{Sym}^2 \mathbf P(S_1)\) of \(\dim 6\)).
   - Open irreducible stratum \([4_{\mathrm{irr}}]\): \(\mathbf P(V_4)^{\mathrm{irr}}\) (\(\dim 17\)).
4. **\(d = 5\) (\(\mathbf P(V_5) \cong \mathbf P^{34}\), \(\dim 34\)):**
   - Double-carrier reducible locus inside \(\mathbf P(V_{5,2}) \cong \mathbf P^6\) (\(\dim 6\)): \(q \cdot \mathbf P(V_3) \cong \mathbf P^6\), stratified by the \(d = 3\) decomposition into \(q^2 \cdot \mathbf P(S_1)\) (\(\dim 3\), Type \([2_{\mathrm{irr}}^2 \cdot 1]\)) and \(q \cdot \mathbf P(V_3)^{\mathrm{irr}}\) (\(\dim 6\), Type \([2_{\mathrm{irr}} \cdot 3_{\mathrm{irr}}]\)).
   - Single-carrier reducible strata:
     - \(q \cdot (\mathbf P(S_3) \setminus \mathbf P(V_3))\) (\(\dim 19\)), stratified by how the ambient cubic \(B_3 \in S_3 \setminus V_3\) factors into \([1^3]\) (\(\dim 9\)), \([2_{\mathrm{amb,irr}} \cdot 1]\) (\(\dim 12\)), and \([3_{\mathrm{amb,irr}}]\) (\(\dim 19\));
     - \(\mathbf P(V_3)^{\mathrm{irr}} \times (\mathbf P(S_2) \setminus \{[q]\})\) (\(\dim 6 + 9 = 15\)), decomposed into \(\mathbf P(V_3)^{\mathrm{irr}} \times \operatorname{Sym}^2 \mathbf P(S_1)\) (\(\dim 12\), Type \([3_{\mathrm{irr}} \cdot 1^2]\)) and \(\mathbf P(V_3)^{\mathrm{irr}} \times (\mathbf P(S_2)^{\mathrm{irr}} \setminus \{[q]\})\) (\(\dim 15\), Type \([3_{\mathrm{irr}} \cdot 2_{\mathrm{amb,irr}}]\));
     - \(\mathbf P(V_4)^{\mathrm{irr}} \times \mathbf P(S_1)\) (\(\dim 17 + 3 = 20\), Type \([4_{\mathrm{irr}} \cdot 1]\)).
   - Open irreducible stratum \([5_{\mathrm{irr}}]\): \(\mathbf P(V_5)^{\mathrm{irr}}\) (\(\dim 34\)).
5. **\(d = 6\) (\(\mathbf P(V_6) \cong \mathbf P^{58}\), \(\dim 58\)):**
   - **The \(2 \times 4\) locus \(q \cdot \mathbf P(S_4)\) (\(\dim 34\)):** Splits into the double-carrier subspace \(q \cdot \mathbf P(V_4) \cong \mathbf P^{17} \subset \mathbf P(V_{6,2})\) (inductively stratified by the \(d = 4\) strata above, starting with \(\{[q^3]\}\) of \(\dim 0\)) and \(q \cdot (\mathbf P(S_4) \setminus \mathbf P(V_4))\) (\(\dim 34\), stratified by ambient quartic factorizations \([1^4], [2 \cdot 1^2], [2^2], [3 \cdot 1], [4_{\mathrm{amb,irr}}]\)).
   - **The \(3 \times 3\) locus \(\mathbf P(V_3) \cdot \mathbf P(S_3)\) (\(\dim 25\)):** Because \(I_C\) is generated in degrees \(2\) and \(3\), the bilinear multiplication map \(V_3 \otimes S_3 \to V_6\) is **surjective** (\(\operatorname{rank} = 59 = \dim V_6\)), while the symmetric multiplication map \(\operatorname{Sym}^2 V_3 \to V_{6,2}\) (\(\binom{8}{2} = 28 \to 23\)) is **surjective onto \(V_{6,2}\)** (\(\operatorname{rank} = 23 = \dim V_{6,2}\), so \(V_{6,2} = (I_C^2)_6\) has a \(5\)-dimensional kernel of quadratic relations among the \(7\) cubics of \(V_3\)). As a projective locus inside \(\mathbf P(V_6)\), \(\mathbf P(V_3) \cdot \mathbf P(S_3)\) decomposes by how the two cubics factor:
     1. *Both cubics in \(V_3\)* (\(\operatorname{Sym}^2 \mathbf P(V_3) \subset \mathbf P(V_{6,2})\), \(\dim 12\), non-degenerate in \(\mathbf P(V_{6,2}) \cong \mathbf P^{22}\)): Stratified by \(q \cdot \mathbf P(S_1) \subset \mathbf P(V_3)\) into
        - \(q^2 \cdot \operatorname{Sym}^2 \mathbf P(S_1)\) (\(\dim 6\), both cubics reducible as \(q L_i\)),
        - \((q \cdot \mathbf P(S_1)) \times \mathbf P(V_3)^{\mathrm{irr}}\) (\(\dim 3 + 6 = 9\), one reducible \(q L_1\) and one irreducible \(A_3 \in V_3^{\mathrm{irr}}\)), and
        - \(\operatorname{Sym}^2 \mathbf P(V_3)^{\mathrm{irr}}\) (\(\dim 12\), two irreducible carrier cubics \(A_3 A'_3\), containing the \(\dim 6\) Veronese diagonal \(\{A_3^2\}\)).
     2. *One carrier cubic in \(V_3^{\mathrm{irr}}\) and one ambient cubic in \(S_3 \setminus V_3\)* (\(\dim 6 + 19 = 25\)): Stratified by how \(B_3 \in S_3 \setminus V_3\) factors into
        - \(\mathbf P(V_3)^{\mathrm{irr}} \times \operatorname{Sym}^3 \mathbf P(S_1)\) (\(\dim 6 + 9 = 15\), \(A_3 L_1 L_2 L_3\)),
        - \(\mathbf P(V_3)^{\mathrm{irr}} \times (\mathbf P(S_2)^{\mathrm{irr}} \setminus \{[q]\}) \times \mathbf P(S_1)\) (\(\dim 6 + 9 + 3 = 18\), \(A_3 Q_2^{\mathrm{irr}} L_1\)), and
        - \(\mathbf P(V_3)^{\mathrm{irr}} \times (\mathbf P(S_3)^{\mathrm{irr}} \setminus \mathbf P(V_3))\) (\(\dim 6 + 19 = 25\), \(A_3 B_3^{\mathrm{irr}}\)).
   - **The \(4 \times 2\) locus \(\mathbf P(V_4)^{\mathrm{irr}} \times \mathbf P(S_2)\) (\(\dim 17 + 9 = 26\)):** Decomposes into \(q \cdot \mathbf P(V_4)^{\mathrm{irr}} \subset \mathbf P(V_{6,2})\) (\(\dim 17\)), \(\mathbf P(V_4)^{\mathrm{irr}} \times \operatorname{Sym}^2 \mathbf P(S_1)\) (\(\dim 17 + 6 = 23\)), and \(\mathbf P(V_4)^{\mathrm{irr}} \times (\mathbf P(S_2)^{\mathrm{irr}} \setminus \{[q]\})\) (\(\dim 26\)).
   - **The \(5 \times 1\) locus \(\mathbf P(V_5)^{\mathrm{irr}} \times \mathbf P(S_1)\) (\(\dim 34 + 3 = 37\)).**
   - **Open irreducible stratum \([6_{\mathrm{irr}}]\):** \(\mathbf P(V_6)^{\mathrm{irr}}\) (\(\dim 58\)).

### 8.2 Common-factor strata in \(\mathbf P(V_6) \times \mathbf P(V_6)\) and dimension ordering in \(X_6 = \operatorname{Gr}(2, V_6)\)

On the ordered pair space \(\mathbf P(V_d) \times \mathbf P(V_d)\) (\(\dim = 2 \dim \mathbf P(V_d) = 116\) for \(d = 6\)), the locus where two surfaces fail to form a regular sequence is the union of the diagonal \(\Delta \cong \mathbf P(V_d)\) (\(e = d\)) and the common-factor loci \(\Sigma_e = \{([F], [G]) : \deg \gcd(F, G) = e\}\) (\(1 \le e \le d - 1\)).

- **Step 0 (Blowing up the diagonal \(\Delta \subset \mathbf P(V_d) \times \mathbf P(V_d)\)):**
  The blowup \(\operatorname{Bl}_\Delta(\mathbf P(V_d) \times \mathbf P(V_d))\) resolves the rational map \(\mathbf P(V_d) \times \mathbf P(V_d) \dashrightarrow X_d = \operatorname{Gr}(2, V_d)\) into the universal \(\mathbf P^1 \times \mathbf P^1\)-bundle over \(X_d\), replacing a diagonal point \(([F], [F])\) and normal direction \([\tilde G] \in \mathbf P(V_d / k \cdot F)\) by the \(2\)-plane \(W = \langle F, \tilde G \rangle \in X_d\).
- **Steps \(1 \dots 7\) (Common-factor strata \(\Delta_6^{\mathrm{cf}}(e) \subset X_6 = \operatorname{Gr}(2, V_6)\) ordered by increasing dimension):**
  By the prime-ideal dichotomy of §7.2, each stratum \(\Delta_6^{\mathrm{cf}}(e) = \{W_0 = D_e \cdot \langle A_{6-e}, B_{6-e} \rangle\}\) decomposes into Type I (carrier factor \(D_e \in V_e\), \(e \in \{2, 3, 4, 5\}\)) and Type II (ambient factor \(D_e \in S_e \setminus V_e\) with coprime carrier pencil \(\langle A_{6-e}, B_{6-e} \rangle \in U_{6-e} \subset \operatorname{Gr}(2, V_{6-e})\), \(e \in \{1, 2, 3\}\)). Ordered by **increasing dimension** inside \(X_6 = \operatorname{Gr}(2, V_6)\) (\(\dim 114\)), together with their restrictions to the \(\mathcal O(-6)\) primitive-triple Grassmannian \(\operatorname{Gr}(2, V_{\mathrm{triple},6})\) (\(\dim 50\), where \(\dim V_{\mathrm{triple},2} = \dim V_{\mathrm{triple},3} = 0\), \(\dim V_{\mathrm{triple},4} = 2\), \(\dim V_{\mathrm{triple},5} = 11\), \(\dim V_{\mathrm{triple},6} = 27\)):

  | Step | Stratum in \(X_6 = \operatorname{Gr}(2, V_6)\) | Open Parameterization | \(\dim\) in \(X_6\) | \(\dim\) in \(\operatorname{Gr}(2, V_{\mathrm{triple},6})\) |
  | :---: | :--- | :--- | :---: | :---: |
  | **0** | Diagonal \(\Delta \subset \mathbf P(V_6)^2\) | \(\mathbf P(V_6)\) | \(58\) (in \(\mathbf P^{58}\times\mathbf P^{58}\)) | \(26\) (in \(\mathbf P^{26}\times\mathbf P^{26}\)) |
  | **1** | \(\Delta_6^{\mathrm{cf,II}}(3)\) (\(e=3\), ambient \(D_3\)) | \(\mathbf P(S_3 \setminus V_3) \times U_3\) | \(19 + 10 = \mathbf{29}\) | \(\varnothing\) (\(\dim V_{\mathrm{triple},3} = 0\)) |
  | **2** | \(\Delta_6^{\mathrm{cf,I}}(4)\) (\(e=4\), carrier \(D_4 \in V_4\)) | \(\mathbf P(V_4) \times \operatorname{Gr}(2, S_2)_{\mathrm{prop}}\) | \(17 + 16 = \mathbf{33}\) | \(1 + 16 = \mathbf{17}\) |
  | **3** | \(\Delta_6^{\mathrm{cf,I}}(5)\) (\(e=5\), carrier \(D_5 \in V_5\)) | \(\mathbf P(V_5) \times \operatorname{Gr}(2, S_1)\) | \(34 + 4 = \mathbf{38}\) | \(10 + 4 = \mathbf{14}\) |
  | **4** | \(\Delta_6^{\mathrm{cf,II}}(2)\) (\(e=2\), ambient \(D_2\)) | \(\mathbf P(S_2 \setminus V_2) \times U_4\) | \(9 + 32 = \mathbf{41}\) | \(9 + 0 = \mathbf{9}\) (or \(0\) for \(D_2 = q\)) |
  | **5** | \(\Delta_6^{\mathrm{cf,I}}(3)\) (\(e=3\), carrier \(D_3 \in V_3\)) | \(\mathbf P(V_3) \times \operatorname{Gr}(2, S_3)_{\mathrm{prop}}\) | \(6 + 36 = \mathbf{42}\) | \(\varnothing\) (\(\dim V_{\mathrm{triple},3} = 0\)) |
  | **6** | \(\Delta_6^{\mathrm{cf,I}}(2)\) (\(e=2\), carrier \(D_2 = q\)) | \(\{[q]\} \times \operatorname{Gr}(2, S_4)_{\mathrm{prop}}\) | \(0 + 66 = \mathbf{66}\) | \(0\) (\(q \cdot \operatorname{Gr}(2, V_{\mathrm{triple},4})\)) |
  | **7** | \(\Delta_6^{\mathrm{cf,II}}(1)\) (\(e=1\), ambient \(D_1\)) | \(\mathbf P(S_1) \times U_5\) | \(3 + 66 = \mathbf{69}\) | \(3 + 18 = \mathbf{21}\) |

  *(Pairwise intersections of the closure strata \(\overline{\Delta_6^{\mathrm{cf}}(e)}\) occur along the lower-degree factorization strata of §8.1 where either \(D_e\) factors further or \(\langle A_{6-e}, B_{6-e} \rangle\) acquires a common factor; for example, inside \(\operatorname{Gr}(2, V_{\mathrm{triple},6})\), the closures of \(\Delta^{\mathrm{cf,I}}(4)\) (\(\dim 17\)) and \(\Delta^{\mathrm{cf,I}}(5)\) (\(\dim 14\)) intersect cleanly along the \(\dim 8\) reducible-quintic stratum \(\Delta^{\mathrm{cf}}(4, 1) = \mathbf P(V_{\mathrm{triple},4}) \times \mathbf P(S_1) \times \operatorname{Gr}(2, S_1) = \{(D_4 L_0 A_1, D_4 L_0 B_1)\}\), which is blown up before the proper transforms of \(\Delta^{\mathrm{cf,I}}(5)\) and \(\Delta^{\mathrm{cf,I}}(4)\)).*

### 8.3 The \(3 \times 2\) Hilbert–Burch blowup resolution and its exact secondary indeterminacy locus

We now show that blowing up a smooth common-factor stratum \(\Delta_d^{\mathrm{cf}}(e)^{\mathrm{reg}} \subset X_d\) explicitly resolves the rational map \(X_d \dashrightarrow \operatorname{Hilb}^{P_{d,d}}(\mathbf P^3)\) on an open dense subset of the exceptional divisor via a universal \(3 \times 2\) Hilbert–Burch matrix, and that its remaining secondary indeterminacy locus is governed precisely by the lower-degree factorization stratification of §8.1.

**Theorem (Hilbert–Burch resolution on the first common-factor blowup \(\operatorname{Bl}_{\Delta_d^{\mathrm{cf}}(e)} X_d\)).** Let \(W_0 = D_e \cdot \langle A_{d-e}, B_{d-e} \rangle \in \Delta_d^{\mathrm{cf}}(e) \subset X_d = \operatorname{Gr}(2, V_d)\) (\(1 \le e \le d - 1\)) with \(\gcd(A_{d-e}, B_{d-e}) = 1\). Let \([(\tilde F_d, \tilde G_d)] \in \mathbf P\bigl(N_{\Delta_d^{\mathrm{cf}}(e)/X_d, W_0}\bigr)\) be a projective normal vector on the exceptional divisor \(E_e \subset \operatorname{Bl}_{\Delta_d^{\mathrm{cf}}(e)} X_d\) (represented by \(\tilde F_d, \tilde G_d \in V_d\) modulo \(T_{W_0}\Delta_d^{\mathrm{cf}}(e)\)), and define the Koszul cancellation polynomial
\[
  G_{2d-e} := B_{d-e} \tilde F_d - A_{d-e} \tilde G_d \in (A_{d-e}, B_{d-e})_{2d-e}.
\]
1. *(Universal \(3 \times 2\) Hilbert–Burch degeneration and modular intersection identity:)* For any curve \(W_t = \langle D_e(t) A_{d-e}(t) - t^k \tilde F_d(t), \; D_e(t) B_{d-e}(t) - t^k \tilde G_d(t) \rangle \subset X_d\) (\(k \ge 1\)) lifting to \(\operatorname{Bl}_{\Delta_d^{\mathrm{cf}}(e)} X_d\) through the exceptional point \((W_0, [(\tilde F_d, \tilde G_d)])\) at \(t = 0\), consider the \(3 \times 2\) matrix family
   \[
     M_t = \begin{pmatrix} -\tilde G_d(t) & B_{d-e}(t) \\ \tilde F_d(t) & -A_{d-e}(t) \\ D_e(t) & -t^k \end{pmatrix} \;\xrightarrow{\;t \to 0\;}\; M_0 = \begin{pmatrix} -\tilde G_d & B_{d-e} \\ \tilde F_d & -A_{d-e} \\ D_e & 0 \end{pmatrix}. \tag{11}
   \]
   For every \(t \ne 0\), \(-t^k \in k^\times\) is a unit, so \(I_2(M_t) = (F_t, G_t)\). At \(t = 0\), the ideal of \(2 \times 2\) minors of \(M_0\) is
   \[
     I_2(M_0) = \bigl(D_e A_{d-e}, \;\; D_e B_{d-e}, \;\; G_{2d-e}\bigr).
   \]
   Whenever \(\gcd(D_e, G_{2d-e}) = 1\) and \(\gcd(A_{d-e}, B_{d-e}) = 1\), both \((D_e, G_{2d-e})\) and \((A_{d-e}, B_{d-e})\) are regular sequences of length \(2\) (so \(\operatorname{codim} I_2(M_0) = 2\)). By the Hilbert–Burch theorem, \(I_0 := I_2(M_0)\) is a **saturated ACM ideal** with graded free resolution
   \[
     0 \longrightarrow S(-2d) \oplus S(-(2d-e)) \xrightarrow{\;M_0\;} S(-d)^{\oplus 2} \oplus S(-(2d-e)) \longrightarrow I_0 \longrightarrow 0,
   \]
   Hilbert function \(H_{I_0}(n) = 2 N_{n-d} - N_{n-2d} = H_{\mathrm{CI}(d,d)}(n)\) for **all** \(n \ge 0\) (so the raw degreewise limit \(L\) in Lemma 7.1(2) is already saturated: \(J_0 = L = I_0\)), and scheme-theoretic decomposition
   \[
     I_0 = \bigl(D_e, \, G_{2d-e}\bigr) \cap \bigl(A_{d-e}, \, B_{d-e}\bigr), \qquad
     Z_0 = V(I_0) = \underbrace{V(D_e, \, G_{2d-e})}_{\text{degree } e(2d-e)} \;\cup\; \underbrace{V(A_{d-e}, \, B_{d-e})}_{\text{degree } (d-e)^2}, \tag{12}
   \]
   where \(e(2d - e) + (d - e)^2 = d^2\). In particular, the rational map \(\operatorname{Bl}_{\Delta_d^{\mathrm{cf}}(e)} X_d \dashrightarrow \operatorname{Hilb}^{P_{d,d}}(\mathbf P^3)\) extends to a **regular morphism** on the open locus \(E_e^{\mathrm{HB}} := \{\gcd(A_{d-e}, B_{d-e}) = \gcd(D_e, G_{2d-e}) = 1\} \subset E_e\), sending \((W_0, [(\tilde F_d, \tilde G_d)]) \mapsto [V(I_2(M_0))]\) independently of the contact order \(k \ge 1\).
2. *(Exclusion of sole-supported limits on \(E_e^{\mathrm{HB}}\) for \(e \in \{d-1, d-2\}\):)* At any point of \(E_e^{\mathrm{HB}}\), the flat limit \(Z_0 = V(D_e, G_{2d-e}) \cup V(A_{d-e}, B_{d-e})\) can be sole-supported on \(C\) (\(Z_{0,\mathrm{red}} = C\)) **only if** both complete-intersection components \(V(D_e, G_{2d-e})\) and \(V(A_{d-e}, B_{d-e})\) are supported purely on \(C\). For \(V(A_{d-e}, B_{d-e})\) (of degree \((d-e)^2 > 0\)) to be supported on \(C\), both \(A_{d-e}\) and \(B_{d-e}\) must belong to \(V_{d-e} = H^0(\mathcal I_C(d-e))\). Since \(V_1 = 0\) and \(\dim V_2 = 1 < 2\), no coprime pencil \(\langle A_{d-e}, B_{d-e} \rangle\) can lie in \(V_{d-e}\) when \(d - e \in \{1, 2\}\). Thus **no point of the open Hilbert–Burch locus \(E_e^{\mathrm{HB}}\) over \(\Delta_d^{\mathrm{cf}}(d-1)\) or \(\Delta_d^{\mathrm{cf}}(d-2)\) (for \(d = 6\), \(e = 5\) or \(e = 4\)) ever yields a sole-supported limit \(Z_0 \in H_{d^2/4}\)**.
3. *(Koszul injectivity and exact description of the secondary indeterminacy locus \(E_e \setminus E_e^{\mathrm{HB}}\):)* Suppose \(\gcd(A_{d-e}, B_{d-e}) = 1\) and \((D_e, A_{d-e}, B_{d-e})\) is a regular sequence of length \(3\) in \(S\) (equivalently, \(\dim V(D_e, A_{d-e}, B_{d-e}) = 0\), so no \(1\)-dimensional component of the curve \(V(A_{d-e}, B_{d-e})\) lies on the surface \(V(D_e)\)). Then \(D_e\) is a non-zerodivisor on \(S / (A_{d-e}, B_{d-e})\). If \(D_e \mid G_{2d-e}\), say \(B_{d-e} \tilde F_d - A_{d-e} \tilde G_d = D_e C_{2d-2e}\), then \(C_{2d-2e} \in (A_{d-e}, B_{d-e})_{2d-2e}\), so \(C_{2d-2e} = B_{d-e} \tilde A_{d-e} - A_{d-e} \tilde B_{d-e}\) for some \(\tilde A_{d-e}, \tilde B_{d-e} \in S_{d-e}\). By Koszul exactness for \((A_{d-e}, B_{d-e})\), there exists \(\tilde D_e \in S_e\) such that
   \[
     \tilde F_d = D_e \tilde A_{d-e} + \tilde D_e A_{d-e}, \qquad
     \tilde G_d = D_e \tilde B_{d-e} + \tilde D_e B_{d-e},
   \]
   which means \((\tilde F_d, \tilde G_d) \in T_{W_0} \Delta_{\mathrm{cf}}^{\mathrm{amb}}(e)\) represents the **zero vector** in the normal space \(N_{\Delta_d^{\mathrm{cf}}(e)/X_d, W_0}\)! Consequently, whenever \(D_e\) is **irreducible** and \(\dim V(D_e, A_{d-e}, B_{d-e}) = 0\), we have \(\gcd(D_e, G_{2d-e}) = 1\) across the **entire** exceptional fiber \(\mathbf P(N_{\Delta_d^{\mathrm{cf}}(e)/X_d, W_0})\) (so \(E_e^{\mathrm{HB}}\) contains the entire fiber over \(W_0\)). The secondary indeterminacy locus \(E_e \setminus E_e^{\mathrm{HB}}\) where further blowups are required therefore consists **exclusively** of three geometric loci:
   - **(a) Deeper residual-pencil common factors (\(\gcd(A_{d-e}, B_{d-e}) \ne 1\)):** the intersection with higher common-factor strata \(\Delta_d^{\mathrm{cf}}(e + e')\) (\(e' = \deg \gcd(A_{d-e}, B_{d-e}) \ge 1\));
   - **(b) Reducible common factors (\(D_e = D'_{e_1} D''_{e_2}\) from the lower-degree factorization stratification of §8.1):** points where a proper factor \(D'_{e_1}\) divides \(G_{2d-e}\) without \(D_e \mid G_{2d-e}\) (corresponding to normal directions coming from \(\Delta_d^{\mathrm{cf}}(e_1)\));
   - **(c) The base-curve incidence locus (\(\dim V(D_e, A_{d-e}, B_{d-e}) = 1\)):** points where an irreducible component of the residual curve \(V(A_{d-e}, B_{d-e})\) lies on the surface \(V(D_e)\) (making \(D_e\) a zero-divisor on \(S / (A_{d-e}, B_{d-e})\) and allowing \(D_e \mid G_{2d-e}\) along a proper linear subspace of normal directions).

**Proof of the modular intersection identity (12).** Because \((D_e, A_{d-e}, B_{d-e})\) is a regular sequence of length \(3\) whenever \(\gcd(A_{d-e}, B_{d-e}) = \gcd(D_e, G_{2d-e}) = 1\) (as \(G_{2d-e} \in (A_{d-e}, B_{d-e})\) forces \(V(D_e, A_{d-e}, B_{d-e}) \subset V(D_e, G_{2d-e})\) to have dimension \(0\)), \(D_e\) is a non-zerodivisor modulo \(\mathfrak b := (A_{d-e}, B_{d-e})\), so \((D_e) \cap \mathfrak b = D_e \cdot \mathfrak b = (D_e A_{d-e}, D_e B_{d-e})\). Since \(G_{2d-e} \in \mathfrak b\), the modular law for ideals yields
\[
  (D_e, G_{2d-e}) \cap \mathfrak b = \bigl((D_e) + (G_{2d-e})\bigr) \cap \mathfrak b = \bigl((D_e) \cap \mathfrak b\bigr) + (G_{2d-e}) = (D_e A_{d-e}, D_e B_{d-e}, G_{2d-e}) = I_2(M_0). \quad \blacksquare
\]
