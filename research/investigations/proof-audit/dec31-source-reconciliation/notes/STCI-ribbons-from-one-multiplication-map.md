# How the ribbons from one multiplication map fit together

29 December 2026 · A family of genus-five ribbons on the rational quartic

**The picture.** All the ribbons sit inside one square-zero thickening. The relations between the sections give a second, often smaller thickening to which they map. On that second curve there is a single line bundle recording the simultaneous pairing, provided the point-supported contribution has been separated. In a pencil the purely abstract gluing data can even recover a normal direction.

## 1. Fix the extension before choosing a section

Let \(C=\mathbf P^1\) be embedded in \(P=\mathbf P^3\) by
\(V=\langle s^4,s^3t,st^3,t^4\rangle\subset H^0(H)\), where \(H=\mathcal O_C(4)\). Use binary degrees on \(C\). Set
\[
 L=\omega_C H^{-1}=\mathcal O_C(-6),\qquad
 N=N_{C/P}=\mathcal O_C(7)^2,\qquad I=I_C .
\]
Take the sequence \(0\to U\to B\to M\to0\) with a fixed \(\mu:U\to\omega_C H^{-n}\) as in the preceding pairing calculation. There \(n=a+b-4,\ J=I_X,\ K=J:I,\ B=J/JK,\ U=(I^q+JK)/JK\). We only need the module sequence and a map landing on \(C\). Write
\[
 D=(0:_M I)\otimes\mathcal O_P(n-1),\quad W=H^0(D),\quad
 G=\operatorname{im}(W\otimes\mathcal O_C\to D).
\]
In particular \(H^0(G)=W\). Push out the twisted sequence along \(\mu(n-1)\), then pull back to \(G\). The result is one extension of ambient modules
\[
 \xi:\qquad 0\to L\to E\to G\to0.                                      \tag{1}
\]
Every individual extension is the pullback of (1) by \(m:\mathcal O_C\to G\). This is the part visible to sections. Nothing here assumes that \(G=D\).

The two measurements of (1) are
\[
 \beta:G\to N\otimes L,\qquad \beta(g)(x)=x\widetilde g,\qquad
 \Pi:H^0(GH)\longrightarrow k .
\]
Here \(x\) is a normal equation modulo \(I^2\), and \(\Pi\) is the section boundary of (1) twisted by the ambient hyperplane, followed by the trace on \(H^1(\omega_C)\). It is the restriction of the earlier functional \(P_\mu\). For an individual section let \(b_m=\beta(m)\), and write \(\lambda_m\in H^1(L)=H^0(H)^*\) for the untwisted boundary on \(m\). In the earlier notation
\[
 \eta_m(\ell)=\lambda_m(\ell)+\langle\gamma(\ell),b_m\rangle
              =\Pi(m\ell),                                           \tag{2}
\]
where \(\gamma\) is the first-neighborhood boundary for the hyperplane bundle. This follows by taking local lifts of both factors and expanding their difference on overlaps.

### An exact answer to which lists can occur together

A linear list \(m\mapsto(b_m,\lambda_m)\) comes from a single extension (1) precisely when

* the evaluation \(W\otimes\mathcal O_C\to N\otimes L\) defined by the list factors through \(G\),
* the functional \(m\otimes\ell\mapsto\eta_m(\ell)\) kills the kernel of
\[
 W\otimes H^0(H)\longrightarrow H^0(GH).
\]

The extension class is then unique. This statement is about compatibility at the level of (1). Realization by a prescribed larger module or an actual homogeneous pair is a further question.

**Proof.** There is a natural isomorphism
\[
 \operatorname{Ext}^1_P(G,L)
 \xrightarrow{\ (\beta,\Pi)\ }
 \operatorname{Hom}_C(G,N\otimes L)\ \oplus\ H^0(GH)^*.                \tag{3}
\]
The low-degree change-of-rings sequence for the closed immersion has outer terms
\(\operatorname{Ext}^1_C(G,L)\) and \(\operatorname{Hom}_C(N^\vee\otimes G,L)\), with next term \(\operatorname{Ext}^2_C(G,L)=0\) since \(C\) is a smooth curve. Indeed the first Tor with \(\mathcal O_C\) is \(N^\vee\otimes G\), and the map out of ambient extensions records multiplication by \(I\) on lifts. Equivalently its kernel consists of extensions killed by \(I\). On that kernel the twisted boundary \(\Pi\) is exactly the Serre duality isomorphism \(\operatorname{Ext}^1_C(G,L)\simeq H^0(GH)^*\). This proves (3), including for torsion in \(G\).

The multiplication on sections above is onto. The torsion-free quotient is a sum of line bundles of nonnegative degrees, where this is multiplication of binary forms. Sections lift past finite torsion, and a linear system without base points generates on a finite subscheme. Thus the two tests recover \(\beta,\Pi\), and (3) and (2) recover the whole list. Equivalently the reason for using the corrected functional in the second test is that it measures products on \(C\). The untwisted boundary alone need not respect their relations.

## 2. Two curves associated with the whole family

Use the classical notion of a **rope**, a thickening of \(C\) whose nilpotent ideal is a vector bundle with square zero. Given a map \(N^\vee\to F\), push out \(\mathcal O_P/I^2\) along this map on its ideal. This gives the rope with ideal \(F\) and a map to \(P\). The ambient map is an embedding exactly when the conormal map is onto. A map \(F\to F'\) compatible with the conormal maps induces a morphism in the reverse direction on the corresponding ropes. Line bundles trivial on \(C\) are classified by \(H^1(F)\).

### The rope containing all ribbons

Assume \(W\ne0\). Take \(F_W=L\otimes W^*\) and the conormal map given by all \(b_m\) together. Call the resulting rope \(S\). For every nonzero \(m\), evaluation \(F_W\twoheadrightarrow L\) gives a closed immersion \(R_m\hookrightarrow S\). Two independent sections give ribbons that meet scheme-theoretically in exactly \(C\) **inside \(S\)**. Their images in \(P\) can coincide. More generally the union of ribbons indexed by a subspace \(W'\subset W\) has ideal of the reduction \(L\otimes (W')^*\), since linear functionals vanishing on the chosen sections vanish on their span.

This is a flat family over \(\mathbf P(W)\). In the convention of lines the universal quotient has target \(L\boxtimes\mathcal O_{\mathbf P(W)}(1)\). Each fiber has arithmetic genus five. A nonzero scalar multiple gives the same subribbon, with a rescaling of the identified nilpotent line. In particular, the abstract family need not degenerate when an ambient map loses rank.

Both \(\lambda\) and \(\eta\) are classes in \(H^1(F_W)=\operatorname{Hom}(W,H^1(L))\). Their line bundles on \(S\) restrict respectively to the individual gluing lines \(E_m\) and to
\[
 \mathcal A_m=E_m\otimes f_m^*\mathcal O_P(1)\otimes\omega_{R_m}^{-1}.
\]
This uses the individual canonical comparison, or equivalently the unique lifting of all quartics to the canonical bundle of a genus-five rational ribbon. It does not require \(S\) itself to be Gorenstein.

### The rope that retains the relations

First take \(G\) locally free and set \(F_G=L\otimes G^\vee\). Transpose \(\beta\) to \(N^\vee\to F_G\) and call the rope \(R\). Evaluation dualizes to \(F_G\hookrightarrow F_W\), giving
\[
 R_m\ \hookrightarrow\ S\ \longrightarrow\ R\ \longrightarrow P .
\]
The composite \(g_m:R_m\to R\) acts on ideals by evaluation at the section \(m\) of \(G\). A section vanishing at a point therefore has a different geometric effect from a nowhere-vanishing one.

By Serre duality \(\Pi\) is a single class in \(H^1(F_G)\). Write \(\mathcal A\) for its line bundle. Formula (2) now says exactly
\[
 \boxed{\mathcal A_m\simeq g_m^*\mathcal A,\qquad
 E_m\simeq g_m^*\mathcal A\otimes\omega_{R_m}\otimes f_m^*\mathcal O_P(-1).}
\]
This explains which line bundle the sections have in common and which part changes with each ribbon. The map \(H^1(F_G)\to H^1(F_W)\) is injective by surjectivity of multiplication. Thus the labeled collection of all restrictions determines \(\mathcal A\).

**If \(G\) has point torsion \(\tau\)**, use \(G/\tau\) to construct the second rope when its rank is positive. The map \(\beta\) always factors through this quotient. The class \(\Pi\) descends exactly when \(\Pi|_{H^0(\tau H)}=0\). Otherwise the extra contribution is a functional on a finite sheaf, possibly on jets at a point. There is no preferred splitting of this contribution from the rest. A pure torsion section has \(b_m=0\) but may retain a nonzero gluing class. The first rope and (3) cover this situation without any splitting.

## 3. The pencil that explains the difference

Suppose \(G=\mathcal O_C(1)\) in binary degrees and \(\beta\ne0\). Then \(W=\langle s,t\rangle\), and since \(N\otimes L=\mathcal O_C(1)^2\),
\[
 b_m=m\,u
\]
for a fixed nonzero vector \(u\). All members point in the same normal direction wherever they are immersed. The second rope \(R\) is itself an embedded ribbon with ideal \(\mathcal O_C(-7)\), hence genus six. A nonzero linear form \(m\) has a single zero \(p_m\). The map on nilpotent ideals
\[
 \mathcal O_C(-7)\xrightarrow{\ m\ }\mathcal O_C(-6)
\]
gives the classical blowup \(R_m=\operatorname{Bl}_{p_m}R\). Locally, for a parameter \(z\) at \(p_m\) and a nilpotent generator \(y\) of \(R\), the new generator is \(y/z\). Thus the entire pencil is one double curve with a moving blowup point. The ambient image is the same genus-six ribbon for every member. The map at the chosen point loses the infinitesimal direction in the tangent map. This distinction between source and image is why the genus count is consistent.

The corrected lines come from the same line bundle on that genus-six curve. In coordinates \(\Pi\) is a functional on binary quintics. Its two rows of values on quartics are
\[
 \eta_s=(c_0,c_1,c_2,c_3,c_4),\qquad
 \eta_t=(c_1,c_2,c_3,c_4,c_5),
\]
with \(c_i=\Pi(s^{5-i}t^i)\). These are overlapping rows of one catalecticant. In particular four entries in each pair of neighboring rows must agree in the indicated order.

### Recover the direction from the failure of overlap

Write \(\epsilon_h\) for extraction of the coefficient of \(h=s^2t^2\) on binary quartics and set
\[
 \langle\gamma(-),b_s\rangle=a\,\epsilon_h,\qquad
 \langle\gamma(-),b_t\rangle=b\,\epsilon_h .
\]
These equations hold because the four ambient sections lift. For every binary cubic \(f\),
\[
 \lambda_s(tf)-\lambda_t(sf)=-a\,\epsilon_h(tf)+b\,\epsilon_h(sf).
\]
Consequently the four mismatches for \(f=s^3,s^2t,st^2,t^3\) are exactly
\[
                           (0,-a,b,0).
\]
The map \(u\mapsto(a,b)\) is invertible. One explanation is that the graph boundary \(\gamma(h)\in H^1(\mathcal O_C(-3))^2\) has rank two. Equivalently in the conormal frames of the earlier calculation the functional is a nonzero scalar times the trace of the matrix sending \((s,t)\) to \((U,-V')\) for a normal pair \((U,V')\). For \(s u,t u\) the two traces are \(u_1,-u_2\).

**Hence the two gluing classes alone recover the fixed normal vector with the markings fixed.** Add back the two calculated middle terms and the six remaining values recover \(\Pi\). In particular when \(u\ne0\) the bundles \(E_m\) themselves cannot all be pullbacks of a single line bundle trivial on \(C\) on the genus-six ribbon. The corrected bundles always are. This is a direct geometric use of the omitted coordinate.

### What survives in the full family

The same computation holds for every \(e\in H^0(G\otimes\mathcal O_C(-1))\) by replacing \(s,t\) as section labels by \(se,te\). It recovers \(\beta(-1)(e)\) from their two gluing classes. Define
\[
 G_+=\operatorname{im}\!\left[
 H^0(G\otimes\mathcal O_C(-1))\otimes\mathcal O_C(1)\to G\right].
\]
Thus all labeled gluing classes recover \(\beta|_{G_+}\). The quotient \(G/G_+\) is a trivial bundle. This follows by splitting the torsion-free quotient on \(\mathbf P^1\) and using that finite torsion is generated in every twist. Canonically the gluing data leave exactly the freedom
\[
 \operatorname{Hom}_C(G/G_+,N\otimes L)
\]
in the normal map **among extensions (1)**. Indeed, for an added map through the trivial quotient its graph term factors through \(H^0((G/G_+)H)\), so one can add that functional to \(\Pi\) and leave every \(\lambda_m\) unchanged. Conversely the two-row calculation forces any ambiguity to vanish on \(G_+\). If \(G=G_+\), all the gluing classes determine the whole extension. A fixed ambient construction may of course restrict the allowed changes further.

## 4. What is forgotten when we keep only the ribbon?

Keep the identification of the reduction with \(C\) and of its ideal with \(L\). With \(V\) as above, the abstract ribbon class of \(m\) is the image of \(b_m\) under
\[
 H^0(N\otimes L)\longrightarrow H^1(T_C\otimes L).
\]
The source has dimension four, the target three, and the kernel is the one-dimensional space of changes of the map of a split ribbon. This follows from the tangent and Euler sequences. In the frames of the preceding note the kernel is the scalar matrices.

| Data retained | When two sections \(m,m'\) agree, with \(d=m-m'\) |
|---|---|
| Abstract marked ribbon | The matrix of \(b_d\) is scalar |
| Marked ribbon with ambient map | \(b_d=0\) |
| Marked ribbon, ambient map and gluing line | \(b_d=0\) and \(\Pi(d\ell)=0\) for every quartic \(\ell\) |

Each fiber is therefore a translate of a kernel. Forgetting the identification of the nilpotent line additionally allows simultaneous rescaling, with zero data treated separately. These comparisons keep the parameter line fixed. Allowing reparametrizations of \(C\) is a further quotient.

## 5. What is specific to one divided tensor?

All assertions above use only the existence of a single ambient extension (1). In the pure-power situation there may be more geometry. For instance, retain the previous notation in which \(\nu_v(JK)\) is the first normal degree of an initial form of \(JK\) nonvanishing at the displacement \(v\). If \(\nu_v(JK)>q+1\), then every \(b_m\) is parallel to \(v\). Indeed for local normal coordinates \(x,y\) and a representative \(g\) of \(m\), write \(xg=f_x,\ yg=f_y\bmod JK\) with \(f_x,f_y\in I^q\). Evaluate the degree-\((q+1)\) symbol of \(xf_y-yf_x\in JK\) on \(v\).

In that situation, whenever the common normal map is nonzero, its image sheaf \(Q=\operatorname{im}\beta\) is a globally generated line in \(\mathcal O_C(1)^2\) of degree at most one. The normal geometry alone then factors through a single ribbon with nilpotent line \(LQ^\vee\). The maps on ideals are given by the sections of \(Q\) coming from \(W\); their zero divisors give the blowup centers. The corrected line bundles descend to this particular ribbon precisely if \(\Pi\) factors through \(H^0(GH)\to H^0(QH)\), by the same multiplication argument. The extra hypothesis is needed for this direction argument. A common source by itself does not force a common direction.

The pencil in §3 is a model of the general theory. No occurrence of that model for a particular complete intersection is presumed. Even full reconstruction of (1) need not recover the higher multiplication layers from which it was extracted.

## Existing theory used

* [Gallego, González and Purnaprajna, Theorem 3.2](https://arxiv.org/pdf/math/0502467#page=8) gives the correspondence between mapped ropes and conormal maps, with the embedding and abstract-class criteria.
* [Bayer and Eisenbud, Theorem 1.9, Corollary 1.10 and Theorem 5.1](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf) describe ribbon blowups and canonical sections.
* The [Picard sequence](https://stacks.math.columbia.edu/tag/0C6Q) and [duality for proper curves](https://stacks.math.columbia.edu/tag/0E31) give the line-bundle and functional interpretations.
* [The quartic graph-normal calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension) gives the rank-two class used in §3. [R-0170](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/early_fifth_coordinate_loss.md#which-ribbons-retain-the-coordinate) gives the corresponding explicit matrix test.

The compatibility and recovery calculations here apply those results to the labeled family. No claim of literature priority is intended.
