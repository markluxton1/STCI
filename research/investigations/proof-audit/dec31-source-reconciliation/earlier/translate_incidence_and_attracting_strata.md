# Translate incidence, cycle constancy and \(T_C\)-attracting strata of surface pairs

**Status:** provisional research note, not independently reviewed, not promoted. Nothing here changes the open status of characteristic-zero STCI for \(C_0\). Propositions 1–4 and 6 are short proofs from standard facts. Proposition 5 is a new conditional argument that depends on the *provisional* weight-homogeneous bound in EQUIVARIANT_DEGREE_BOUNDS (`../supplements/EQUIVARIANT_DEGREE_BOUNDS.md`). Statements marked **(U)** are unproved.

**Retrieval report.** The task cites a Chow-polytope rigidity theorem
\(P_Z=mP_C\iff Z=\sum n_i[C_{\beta_i}]\). I searched this tree (INDEX, MAP, STATE, FRONTIER, AUTHORITY, `results/`, `synthesis/`, `supplements/`) and found no statement, proof or audit of it. The word "polytope" does not occur in `research/`. I could not read the main checkout from the sandbox. This is an **authority gap**. Below, that rigidity statement is called hypothesis **(R)**. Only its trivial direction is used (translates have Chow polytope \(mP_C\), because a diagonal element rescales Chow-form coefficients by a character and does not change which monomials occur). Nothing proved here depends on the converse.

## A. Setup

**Torus, weights, base.** Let \(T\) be the diagonal torus of \(\mathrm{PGL}_4\) and \(T_C=\{\mathrm{diag}(1,t,t^3,t^4)\}\). Give \(x_i\) weights \(w=(0,1,3,4)\). A monomial \(x^\alpha\) of degree \(a\) has weight \(w(\alpha)=\alpha_1+3\alpha_2+4\alpha_3\in[0,4a]\). The character lattice of \(B=T/T_C\) is
\[
M=\{m\in\mathbf Z^4:\textstyle\sum m_i=0,\ m_1+3m_2+4m_3=0\}\cong\mathbf Z^2 ,
\]
with basis \(u=x_0^2x_2/x_1^3\) and \(v=x_0^3x_3/x_1^4\). Use \(U=u,\ V=v\) as coordinates on \(B\). Then \(C_\beta\leftrightarrow(U,V)=(\beta_2/\beta_1^3,\ \beta_3/\beta_1^4)\), and \(C\leftrightarrow(1,1)\).

**Splitting of the dense torus.** On \(x_0=1\) put \(z=x_1\). Then \((x_1,x_2,x_3)=(z,\,Uz^3,\,Vz^4)\) and \(T_C\) acts by \(z\mapsto tz\). The fibres of \(q\) are the \(z\)-lines.

**Surface pairs.** Let \(F=\sum_\lambda F_\lambda\) be the \(T_C\)-weight decomposition, \(F_\lambda=\sum_{w(\alpha)=\lambda}c_\alpha x^\alpha\). Define the *weight slices*
\[
\varphi^F_\lambda(U,V):=F_\lambda(1,1,U,V)=\sum_{w(\alpha)=\lambda}c_\alpha U^{\alpha_2}V^{\alpha_3}.
\]
Then \(f(U,V,z)=F(1,z,Uz^3,Vz^4)=\sum_\lambda\varphi^F_\lambda(U,V)\,z^\lambda\).

**Parameter spaces.**
- \(S=\mathbf PH^0(\mathcal O(a))\times\mathbf PH^0(\mathcal O(b))\).
- \(S^C_{a,b}=\mathbf PH^0(I_C(a))\times\mathbf PH^0(I_C(b))\).
- \(S^\circ\subset S\) is the proper locus (\(\gcd(F,G)=1\)).
- \(\Phi:S^\circ\to\mathrm{Chow}_{1,ab}(\mathbf P^3)\), \((F,G)\mapsto[V(F,G)]\).

**Incidences.**
\[
\begin{array}{ccc}
\mathscr I_{a,b}=\{f(\beta,z)=g(\beta,z)=0\}&\longrightarrow& S^C_{a,b}\times B\\
\cup&&\cup\\
\mathscr V_{a,b}=\{R_a(F,\beta)=R_b(G,\beta)=0\}&\longrightarrow&S^C_{a,b}\times B
\end{array}
\]
with projections \(\pi_1:\mathscr V\to S^C\) and \(\pi_2:\mathscr V\to B\). I also use the homogeneous version
\[
\mathscr V'=\{(F,G,\beta)\in S\times B:\ C_\beta\subset V(F)\cap V(G)\},
\]
so that \(\mathscr V=\mathscr V'\times_S S^C\). \(\mathscr V\) records pairs containing both \(C\) and \(C_\beta\).

**Translate scheme of a pair.**
\[
\Sigma(F,G):=\{\beta\in B: C_\beta\subset V(F,G)\}
\]
with the scheme structure of the fibre of \(\pi_1\).

## B. Established results and how they apply

| Source | Hypotheses and content | Use here |
| --- | --- | --- |
| Białynicki-Birula, *Ann. of Math.* 98 (1973) 480–497 | Smooth projective variety with \(\mathbf G_m\)-action: the attracting sets of the fixed components form a decomposition into affine-space bundles. | **Applies exactly** to \(S^C_{a,b}\), a product of projective spaces (§C.2). It does **not** apply to the Hilbert scheme of \(C\) or to the closure of \(\mathscr V\), which are singular. There it gives only locally closed attracting sets, with no cell structure (as the repository's attracting-strata note (`torus_attracting_strata_and_generator_incidence.md`) already says). |
| Eisenbud, *Commutative Algebra*, Ch. 15 (weight-order Gröbner degeneration) | The flat \(\mathbf G_m\)-limit of \(V(J)\) is \(V(\mathrm{in}_w J)\), with the same Hilbert function. | Identifies full limits with initial ideals (Prop. 4, 5). |
| Fulton, *Intersection Theory*, Ch. 10 | In a flat family over a curve the cycle of the special fibre is the specialization of the cycle of the general fibre. | Prop. 4 and 5 use it. |
| Kapranov–Sturmfels–Zelevinsky, *Math. Ann.* 290 (1991) 643–655; GKZ, *Discriminants…*, Ch. 6 | Chow quotients of projective toric varieties by subtori; Chow polytopes; fibre and secondary polytopes. Verified at title/abstract level only. | Applies to compactification A (§C.4): the quotient of \(\mathbf P^3\) by the generic \(T_C\)-orbit closures is toric. It gives limit cycles of translates as \(\beta\to\partial B\). It says nothing about arbitrary surface pairs. |
| Barile–Morales–Thoma, *Proc. AMS* 130 (2002) 1893–1903 (in the repository ledger) | Binomial STCI constructions in positive characteristic. | Reinterpreted via Prop. 6. |
| Hellus–Hübl, arXiv 1312.7661 (in the repository ledger) | Extreme weight components of a supported pair. | Extended and corrected in Prop. 5 (repository §"Extreme components"). |
| Peskine–Szpiro (liaison), Eisenbud–Schreyer (Chow complexes) | Residual and determinantal constructions. | Analogies only. The Euclid step of Prop. 5 resembles a basic double link but is proved independently. |

No source found in a bounded search settles characteristic-zero STCI for \(C_0\) (the repository ledger cites Eisenbud–Harris Example 3.13 as an open problem). This is a documented search result, not a non-existence claim.

**Project results used** (scope as recorded in the repository):
- Weight-homogeneous bound (EQUIVARIANT_DEGREE_BOUNDS (`../supplements/EQUIVARIANT_DEGREE_BOUNDS.md`), *independently reviewed provisional*): if \(V(F,G)_{\rm red}=C_0\) and one of \(F,G\) is weight-homogeneous, then characteristic zero is impossible; in characteristic \(p\), \(p\mid ab\) and \(\max(a,b)\ge p\).
- Extreme-component theorem (same file, *independently reviewed provisional*): for sole support with \(p\nmid ab\) or \(p=0\), both extreme eigenform pairs have a nonunit gcd \(h_\pm\in I_{C_0}\).
- Positive-characteristic constructions (`../supplements/POSITIVE_CHARACTERISTIC_CONSTRUCTIONS.md`): explicit pairs, including \((x_1^4-x_0^3x_3,\ x_2^4-x_0x_3^3)\) in characteristic 2.

## C. Geometric interpretation

**C.1 Translates, full incidence and Chow cycles.**
- For proper \((F,G)\), \([V(F,G)]=\sum_{\beta\in\Sigma}n_\beta[C_\beta]+Z_{\rm hor}+Z_\partial\).
- \(Z_{\rm hor}\) consists of components of \(V(F,G)\cap T_X\) whose image in \(B\) is a curve.
- \(Z_\partial\) is supported in the coordinate planes. A translate meets \(\partial\mathbf P^3\) only in \(e_0,e_3\), so \(Z_\partial\) never contains a translate.
- Vertical components are exactly the \(C_\beta\), \(\beta\in\Sigma\). \(\Sigma\) is the fibre-dimension-jump locus of \(\mathscr I_{a,b}\), as in the task statement.
- The scheme \(\Sigma\) bounds \(n_\beta\) from below only conjecturally **(U)**: if \(\Sigma\) is curvilinear of length \(\ell\) at \(\beta\), the family \(C\times\mathrm{Spec}\,A\to V(F,G)\) suggests \(n_\beta\ge\ell\). Equality holds for eigenform pairs (Prop. 6).

**C.2 \(T_C\) acts on everything compatibly.**
- \(T_C\) acts trivially on \(B\), since \(T\) is commutative and \(t\cdot C_\beta=C_\beta\).
- Hence \(T_C\) preserves \(\mathscr V\) and \(\mathscr V'\), and acts on \(S^C\).
- \(I_C(a)=\bigoplus_\lambda I_C(a)_\lambda\), with \(I_C(a)_\lambda\) the kernel of the sum of coefficients over monomials of weight \(\lambda\).
- The fixed components of \(S^C\) are \(\mathbf P(I_C(a)_\lambda)\times\mathbf P(I_C(b)_\mu)\). The attracting set (\(t\to0\), lowest weight dominates) of such a component is the affine bundle of pairs with minimum weights \(\lambda,\mu\), of rank \(\dim I_C(a)_{>\lambda}+\dim I_C(b)_{>\mu}\). This is the Białynicki-Birula decomposition. It is standard and carries no information about \(\mathscr V\) or \(\Phi\) by itself.

**C.3 What a stratum sees.**
- *Containment:* \(\Sigma(F,G)\subset\Sigma(F_\lambda,G_\mu)\) for every pair of components (Prop. 1).
- *Cycle:* \(\Phi\) is \(T_C\)-equivariant and the \(T_C\)-fixed cycles include every translate-sum, so \(\Phi\) is constant on orbits of pairs whose cycle is a translate-sum (Prop. 4).
- *Common factor* (\(f=Hf',g=Hg'\)): the Chow graph retains, through the first correction, the pair \([V(f',g')]+[V(H,\delta)]\) (Prop. 5).

**C.4 The compactifications.**
- *A (toric/Chow quotient).* \(\bar B\) records limits of translates as \(\beta\to\partial B\): \(T\)-stable cycles supported on coordinate lines and \(T_C\)-orbit closures in coordinate planes. A pair whose cycle lies in the boundary of the closure of translate-sums is not a translate-sum; excluding it needs (R), which is not in the repository. A, as constructed here, gives no constraint on \(F,G\) beyond bookkeeping of boundary cycles. The task's warnings about exceptional fibres remain unverified and I did not reuse any such claim.
- *B (graph closure \(\widetilde S\)).* It provides the cycles \([V(f',g')]+[V(H,\delta)]\) of Prop. 5 as points of the fibre over \((f,g)\); it does not by itself give uniqueness of strict transforms, flatness of \(\mathscr V\), or invariance of ideals. The proved cycle splitting uses only a flat degeneration and no new compactification.

## D. Rigorous statements

**Proposition 1 (weight-slice lemma). [(ii) geometric reduction with a short calculation]** For a surface \(F\) and \(\beta=(U,V)\in B\): \(C_\beta\subset V(F)\iff\varphi^F_\lambda(\beta)=0\) for all \(\lambda\iff\beta\in V(F_\lambda)\) for all \(\lambda\). In particular \(R_a(F,\beta)=\sum_\lambda\varphi^F_\lambda(\beta)\,s^{4a-\lambda}t^\lambda\), and
\[
\Sigma(F,G)=\bigcap_{\lambda,\mu}\{\varphi^F_\lambda=\varphi^G_\mu=0\}\subset\Sigma(f_-,g_-)\cap\Sigma(f_+,g_+),
\]
where \(f_\pm,g_\pm\) are the extreme-weight components (i.e. both opposite limit pairs contain every translate).

*Proof.* Restrict to \(C_\beta\) parametrized by \((s^4,\beta_1s^3t,\beta_2st^3,\beta_3t^4)\): \(x^\alpha\mapsto\beta^\alpha s^{4a-w(\alpha)}t^{w(\alpha)}\), so the coefficient of \(s^{4a-\lambda}t^\lambda\) is \(\sum_{w(\alpha)=\lambda}c_\alpha\beta^\alpha\). Substituting \(\beta_2=U\beta_1^3,\ \beta_3=V\beta_1^4\) gives \(\beta^\alpha=\beta_1^{w(\alpha)}U^{\alpha_2}V^{\alpha_3}\), so the coefficient is \(\beta_1^\lambda\varphi^F_\lambda(U,V)\) with \(\beta_1\ne0\). Likewise \(F_\lambda(1,\beta_1,\beta_2,\beta_3)=\beta_1^\lambda\varphi^F_\lambda\), and \(F_\lambda\) is \(T_C\)-semi-invariant, which gives the last equivalence. \(\square\)

**Proposition 2 (shape of the incidence). [(ii)]**
1. For \(a\ge2\), \(H^0(\mathcal O_{\mathbf P^3}(a))\to H^0(\mathcal O_{C_\beta}(a))\) is surjective, since \(C_0\) is 3-regular. So \(\mathscr V'\to B\) is a product of two projective bundles of constant rank \(N_a-4a-2\) and \(N_b-4b-2\), \(N_a=\binom{a+3}3\). Hence \(\mathscr V'\) is smooth, irreducible, of dimension \(N_a+N_b-4a-4b-2\). It is homogeneous: \(\mathscr V'=T\times_{T_C}(\mathbf PI_C(a)\times\mathbf PI_C(b))\).
2. \(\mathscr V\supset S^C\times\{1\}\), a trivial component carrying no information. Away from \(\beta=1\), the fibre of \(\pi_2\) over \(\beta\) is \(\mathbf P(I_C\cap I_{C_\beta})(a)\times\mathbf P(I_C\cap I_{C_\beta})(b)\), of codimension \(r_a(\beta)+r_b(\beta)\) in \(S^C\), where \(r_a(\beta)\) is the rank of \(I_C(a)\to H^0(\mathcal O_{C_\beta}(a))\).
3. \(r_a(\beta)\le 4a-5\) for \(\beta\ne1\), and \(r_a(1)=0\).

*Proof of 3.* For \(F\in I_C(a)\), write locally at \(e_0\): \(F=(x_2-x_1^3)A+(x_3-x_1^4)B'\) in the chart \(x_0=1\). On \(C_\beta\), \((x_1,x_2,x_3)=(u,Uu^3,Vu^4)\) with \(u=\beta_1t/s\). So \(F|_{C_\beta}=(U-1)u^3A+(V-1)u^4B'\) vanishes to order \(\ge3\) at \(e_0\) (order \(\ge4\) if \(U=1\)). The same holds at \(e_3\) after reversing coordinates, with the characters \(V^2U^{-3}\) and \(V^3U^{-4}\) in place of \(U\) and \(V\) (order \(\ge4\) if \(V^2=U^3\)). So \(R_a(F,\beta)\in H^0(\mathcal O_{\mathbf P^1}(4a))\) lies in a subspace of codimension \(\ge6\), giving \(r_a\le4a+1-6\). \(\square\)

*Computed (M2; `research/computations/translate_incidence_checks_2026_11_05.m2`):* for \(a=3,\dots,7\) and \(\beta=(2,3,5)\), \((1,2,1)\), \(r_a=4a-5\); for \(\beta=(1,1,2)\) (\(U=1,V=2\)), \(r_a=4a-6\); for \(a=2\), \(r_2=1\) (since \(I_C(2)=\langle q\rangle\)). The jump curve \(U=1\) (and by symmetry \(V^2=U^3\)) is where \(C_\beta\) is osculating to order 4 at an end. **(U)**: that these are the only jumps, and \(r_a=4a-5\) off them for all \(a\ge3\). Geometrically, for \(U=V\) the translate lies on the quadric \(Q\ni C\), both are \((1,3)\) curves, and \(C\cdot C_\beta=6=3+3\) at \(e_0,e_3\), matching the order-3 contact.

**Proposition 3 (quasi-finiteness over the proper locus). [(i) intrinsic]** If \((F,G)\in S^\circ\) then \(\Sigma(F,G)\) is finite and
\[
\#\Sigma(F,G)\le\sum_{\beta\in\Sigma}n_\beta\le m:=ab/4 ,
\]
with \(\sum n_\beta=m\) iff \([V(F,G)]\) is a translate-sum. The stabilizer of \(C\) in \(T\) is exactly \(T_C\), so distinct \(\beta\) give distinct curves.

*Proof.* Each \(C_\beta\subset V(F,G)\) is an irreducible component of the 1-dimensional \(V(F,G)\), of degree 4. Bézout gives \(ab=\deg Z\ge4\sum n_\beta\). Stabilizer: \(T\) acts freely on \(T_X\) and the \(T\)-orbit of a point of \(C\cap T_X\) meets \(C\) in the \(T_C\)-orbit. \(\square\)

So \(\pi_1\) is quasi-finite over \(S^\circ\) with fibre length bounded by the Bézout number. Fibre-dimension jumps occur only over non-proper pairs.

**Proposition 4 (cycle constancy along \(T_C\)-orbits and proper limits). [(i)/(ii)]** Let \((F,G)\in S^\circ\) have \([V(F,G)]=Z=\sum n_i[C_{\beta_i}]\), and let \((f,g)=\lim_{t\to0}t\cdot(F,G)\) be the lowest-weight limit. Then:
1. \([V(t\cdot F,t\cdot G)]=Z\) for all \(t\).
2. The flat limit of \(V(F,G)\) is \(V(J_0)\), \(J_0=\mathrm{in}_w(F,G)\), and \(J_0\subset I_Y\), \(Y=\bigcup C_{\beta_i}\); its 1-cycle is \(Z\).
3. If \((f,g)\) is proper, then \(J_0=(f,g)\), \([V(f,g)]=Z\), and \(\Sigma(f,g)\supset\Sigma(F,G)\).

*Proof.* (1) \(t\) preserves each \(C_\beta\), and cycles transform equivariantly. (2) The cycle of a flat limit is the limit of cycles (Fulton, Ch. 10); \(Z\) is constant. \(I_Y\) is \(T_C\)-graded and contains \(J\), hence all initial forms. (3) A proper limit is a complete intersection with the right Hilbert polynomial, so \((f,g)\subset J_0\) are equal. \(\square\)

*Consequence.* If the lowest-weight limit is proper then eigenform pairs suffice at the level of cycles: \(Z\) is realized by an eigenform pair. For \(Z=m[C]\) in characteristic zero this is excluded by the weight-homogeneous bound. The extreme-component theorem is strictly stronger, since it also excludes the improper case up to \(h_\pm\in I_{C_0}\).

**Proposition 5 (first residual splitting of the limit cycle; conditional). [(ii) reduction with a necessary calculation]** Let \((F,G)\in S^\circ\) of degrees \((a,b)\), \((f,g)\) its lowest-weight limit pair, \(H=\gcd(f,g)\) of degree \(d\), \(f=Hf'\), \(g=Hg'\). Assume (after the generator change below) \(d<\min(a,b)\).

*Generator choice.* If \(d=a\) then \(f\mid g\); replace \(G\) by \(G-(g/f)F\) (same ideal, same cycle, strictly larger minimal weight, still nonzero by properness). The weights are bounded by \(4b\), so this terminates with \(d<\min(a,b)\), when \(f\nmid g\) and \(g\nmid f\) (by the symmetric step).

Put \(\Delta:=g'F-f'G=g'F_>-f'G_>\ne0\) (otherwise \(F=f'K,G=g'K\) with \(\deg K=d\ge1\)). Let \(\delta=\mathrm{in}_w(\Delta)\), an eigenform of degree \(a+b-d\), with \(\delta\in(f',g')\) because \((f',g')\) is a weight-graded ideal containing \(\Delta\). Let \(Z_0=\lim_{t\to0}t\cdot[V(F,G)]\) be the limit cycle (which is the 1-cycle of \(S/\mathrm{in}_w J\)).

**Hypotheses (ii), (iii):** \(V(H)\cap V(f',g')\) is finite; \(\gcd(H,\delta)=1\). Then
\[
Z_0=[V(f',g')]+[V(H,\delta)],\qquad \deg=(a-d)(b-d)+d(a+b-d)=ab .
\]
Both pairs are eigenform pairs and proper.

*Proof.* \(J_1:=(Hf',Hg',\delta)\subset\mathrm{in}_wJ=:J_0\). The support of \(S/J_1\) is \(V(f',g')\cup(V(H)\cap V(\delta))\), using \(V(f',g')\subset V(\delta)\). At a generic point of a component of \(V(f',g')\) not in \(V(H)\), \(J_1=(f',g')\). At a generic point of a component of \(V(H,\delta)\) not in \(V(f',g')\), \(J_1=(H,\delta)\). By (ii), no component lies in both. So \([S/J_1]_1=[V(f',g')]+[V(H,\delta)]\), of degree \(ab\) by (iii). The surjection \(S/J_1\to S/J_0\) has kernel with Hilbert polynomial of degree 0 (the leading coefficients agree), so it has dimension \(\le0\) and the 1-cycles agree. \(\square\)

**Corollary 5a (arithmetic, any characteristic).** If \(Z_0=Z\) is a translate-sum and (ii), (iii) hold, then \(V(f',g')\) and \(V(H,\delta)\) have translate-only cycles, so \(4\mid(a-d)(b-d)\) and \(4\mid d(a+b-d)\).

**Corollary 5b (characteristic zero).** Suppose \(V(F,G)_{\rm red}=C_0\). Then (ii) or (iii) fails.

*Proof.* If both held, \(V(f',g')\) is a nonempty proper eigenform pair (positive degrees \(a-d,b-d\)) with \(V(f',g')\subset C_0\), hence \(=C_0\), contradicting the weight-homogeneous bound. \(\square\)

*Dependency.* Cor. 5b uses the provisional weight-homogeneous theorem. Prop. 5 itself does not.

*Sharpness of the dichotomy.* The same argument for translate-supported (rather than sole-supported) pairs gives no contradiction: the \(\mu_4\)-pair of Prop. 6 is a proper eigenform pair in characteristic 0.

**Proposition 6 (eigen-binomial pairs: \(\Sigma\) is a finite group scheme; characteristic distinction). [(i)]** Let \(F=x^\alpha-x^{\alpha'}\), \(G=x^\gamma-x^{\gamma'}\) be weight-homogeneous binomials of degrees \(a,b\). Put \(e=\alpha-\alpha'\), \(e'=\gamma-\gamma'\in M\), with coordinates \((e_2,e_3),(e'_2,e'_3)\) in the basis \((u,v)\) (so \(\chi_F=u^{e_2}v^{e_3}\)). Then
\[
\Sigma(F,G)=K:=\ker\bigl((\chi_F,\chi_G):B\to\mathbf G_m^2\bigr),\qquad |K|=|\det|=|e_2e'_3-e_3e'_2| .
\]
Moreover \(K\cong\prod\mu_{d_i}\) (Smith form), so \(K\) is étale iff \(\operatorname{char}\nmid|\det|\), and infinitesimal iff \(|\det|\) is a power of \(p=\operatorname{char}\). If \(V(F,G)\) has no boundary component, then \(ab=4|\det|\) and the cycle is \(\sum_{\kappa\in K}[C_\kappa]\) with multiplicity equal to the local length of \(K\).

*Proof.* \(V(F,G)\cap T_X=q^{-1}(V(\chi_F-1,\chi_G-1))\), and \(\{\chi_F=\chi_G=1\}\) is the kernel of a homomorphism of tori. Near a generic point of \(C_\kappa\) the intersection is the pullback of \(K\) from \(B\), so multiplicity equals length. Bézout gives \(ab=4|\det|+\deg Z_\partial\). \(\square\)

*Checks (certificate script).* The determinants for the repository's constructions are:

| pair (degrees) | char | \(\lvert\det\rvert\) |
| --- | --- | --- |
| \((x_1^4-x_0^3x_3,\,x_2^4-x_0x_3^3)\), (4,4) | 2 | 4 |
| \((x_1^3-x_0^2x_2,\,x_0x_3^3-x_2^4)\), (3,4) | 3 | 3 |
| \((x_0x_3^3-x_2^4,\,x_0^ax_2^bx_3^c-x_1^p)\), \(3b+4c=p\), \((4,p)\) | \(p\ge7\) | \(p\) |
| \((x_1^4-x_0^3x_3,\,x_2^N-x_0^bx_1^ax_3^{2a+3b})\), \(N=3a+4b\), \((4,N)\) | \(N=p^e\) | \(N\) |

In each case \(\lvert\det\rvert=ab/4\) and \(K\cong\mu_{ab/4}\), cyclic. In characteristic 0 the \((4,4)\) pair is **not** an STCI: it cuts out four distinct reduced translates \(C_\zeta=\mathrm{diag}(1,1,\zeta,1)\cdot C\), \(\zeta^4=1\). Over \(\mathbf Q\) the primary decomposition has degrees \(4,4,8\), all radical, total 16 (M2 certificate). In characteristic 2, \(\mu_4\) collapses to a point and gives \(4[C]\).

## E. Critical evaluation

**Real constraints.**
1. *Prop. 1 + 3:* every translate in \(V(F,G)\) lies in the translate loci of *all* weight components, in particular both opposite limits; their number is at most \(m\).
2. *Prop. 4/5:* a proper limit reduces to eigenforms; an improper limit with a clean first step splits the limit cycle into two eigenform-pair cycles, each of which must be translate-only. In characteristic 0 and sole support, the first step cannot be clean (Cor. 5b). This is a mechanism beyond the extreme-component theorem: it constrains the *residual* pairs \((f',g')\), \((H,\delta)\), not just \(H\).
3. *Prop. 6:* the characteristic-\(p\) constructions are **exactly** the eigen-binomial pairs whose translate scheme \(K=\Sigma(f,g)\) is an infinitesimal group scheme. They sit at proper \(T_C\)-fixed points of \(S^C\) (not in shared-factor strata). The same equations in characteristic 0 have étale \(K\) and give \(m\) distinct translates. This explains why the characteristic-\(p\) pairs do not lift as sole-support pairs, but, as the task warns, **it is not a proof that no characteristic-zero pair exists**: a general pair has no group-scheme structure.

**Repackaging.**
- The Białynicki-Birula decomposition of \(S^C\) is standard and does not constrain the STCI locus.
- \(\pi_2\) is linear algebra over \(B\) (Prop. 2); the trivial component \(S^C\times\{1\}\) hides the content of \(\mathscr V\). Information is in \(\beta\neq1\) strata and in the tangent structure at \(\beta=1\), neither developed here.
- Both compactifications A and B are not needed for Props. 1–6.
- Hypothesis (R) is not available in the repository; with it, "translate-sum" is equivalent to a polytope condition on \(\Phi(F,G)\), which still does not produce a realizing pair.

**Opposite limits.** They constrain different weight components, \((F_-,G_-)\) vs \((F_+,G_+)\), so they give independent conditions (the two-weight bound of the repository uses both). No implication between them is proved. The involution \(x_i\leftrightarrow x_{3-i}\) exchanges them.

## F. Next mathematical step

**Prove or refute the unconditional first-step splitting, then run it on \((a,b)=(6,6)\), \(d=2\), \(H=q\).**

*Why this one.* Cor. 5b says: in characteristic 0, sole support forces (ii) or (iii) to fail. These are the only ways the Euclid-type recursion can escape the weight-homogeneous exclusion, so understanding them either closes a large part of the search or exposes a new structure. It uses only the existing machinery (weight limits, \(q\), the Segre parametrization of \(Q\), and the cycle-constancy of Prop. 4).

*Concrete steps.*
1. State the splitting with overlap: \(Z_0=[V(f',g')]+[V(H,\delta)]-E\), with \(E\) supported on curves of \(V(H)\cap V(f',g')\) and on common factors of \(H,\delta\).
2. For \((6,6)\), the only irreducible eigenform of degree 2 in \(I_{C_0}\) is \(q\). So \(d=2\) forces \(H=q\), \((a-d)(b-d)=16\), \(d(a+b-d)=20\), and both are multiples of 4, consistent with Cor. 5a. On \(Q\cong\mathbf P^1\times\mathbf P^1\), \(F|_Q=F_>|_Q\) and \(G|_Q=G_>|_Q\) (since \(F=qf'+F_>\)). The condition \(q\mid\delta\) becomes a condition on the pair of \((5,3)\)-forms \(F_>|_Q/s_C\), \(G_>|_Q/s_C\), where \(s_C\) is the \((1,3)\)-equation of \(C\).
3. Decide whether \(q\mid\delta\) or \(V(f',g')\cap Q\supset\) a curve is compatible with \(V(F,G)_{\rm red}=C_0\).

*Success:* either (a) a proof that both failure modes also contradict sole support in characteristic 0 for \(d=2\) (an exclusion of that sector), or (b) an explicit weight-limit model with \(q\mid\delta\) or an overlap curve, which then identifies the correct next stratum of the attracting geometry. *Failure:* both modes are unobstructed on \(Q\) and the overlap term \(E\) cannot be bounded without the full Gröbner tree; then the Euclid mechanism does not constrain sole support beyond \(h_\pm\in I_{C_0}\), and one should conclude it is a repackaging.

## Files

Created: this note and [`translate_incidence_checks_2026_11_05.m2`](../nov17/translate_incidence_checks_2026_11_05.m2). Modified: navigation pointers in INDEX and FRONTIER only.
