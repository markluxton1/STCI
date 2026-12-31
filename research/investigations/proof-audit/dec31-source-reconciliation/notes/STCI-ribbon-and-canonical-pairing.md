# The two terms are line bundles on one ribbon

29 December 2026 · Intrinsic interpretation of the missing-coordinate pairing

Let \(C=\mathbf P^1\), \(H=\mathcal O_{\mathbf P^1}(4)\), and embed \(C\) in \(P=\mathbf P^3\) by
\[
 V=\langle s^4,s^3t,st^3,t^4\rangle\subset H^0(H),\qquad h=s^2t^2.
\]
Write \(L=\omega_C\otimes H^{-1}=\mathcal O(-6)\). Lower-case \(s,t\) are binary coordinates. All ribbons below have their reduction and square-zero ideal identified with \(C,L\). Fixing these identifications matters when counting parameters.

**Geometric statement.** The normal multiplication \(b_m\) describes a ribbon \(R_m\) together with a map \(f_m:R_m\to P\) extending the given embedding of \(C\). The gluing class \(\lambda_m\) describes a line bundle \(E_m\) on that ribbon trivial on \(C\). The whole functional on binary quartics is the class
\[
 \boxed{\quad \ell\longmapsto P_\mu(\ell m)
 \ \longleftrightarrow\
 [\,E_m\otimes f_m^*\mathcal O_P(1)\otimes\omega_{R_m}^{-1}\,]
 \quad}
\]
in \(\ker(\operatorname{Pic} R_m\to\operatorname{Pic} C)=H^1(L)=H^0(H)^*\). Use the convention that local frames \(e_i\) give the cocycle \(e_j/e_i-1\). Changing conventions reverses the corresponding signs together. In particular cancellation for every quartic section means that the line bundle \(E_m\otimes f_m^*\mathcal O_P(1)\) is canonical. A vanishing value at one section tests just one coordinate of this class.

## 1. The input is a single extension

For the previous multiplication calculation, write \(I=I_C\), \(n=a+b-4\), \(J=I_X\), \(K=J:I\), \(B=J/JK\), \(U=(I^q+JK)/JK\), \(M=B/U\). The only inputs needed here are the sequence of ambient modules
\[
 0\to U\to B\to M\to0,
\]
a map \(\mu:U\to T=\omega_C(-n)\), and \(m\in H^0((0:_M I)(n-1))\). Twists in parentheses refer to the ambient hyperplane. Push the sequence twisted by \(n-1\) out by \(\mu(n-1)\), then pull it back along \(m:\mathcal O_C\to M(n-1)\). This gives
\[
 0\to L\to E_m\to\mathcal O_C\to0. \tag{1}
\]
The two outside terms are killed by \(I\), so \(I^2 E_m=0\). We have arrived at the first infinitesimal neighborhood regardless of the original multiplicity.

Choose local lifts \(e_i\) of \(1\) in (1). There are two immediate measurements
\[
 \lambda_m=[e_j-e_i]\in H^1(L),\qquad
 b_m(x)=xe_i,\quad b_m:N^\vee=I/I^2\to L .
\]
The second is independent of the lift because \(IL=0\). These are precisely the boundary of \(m\) pushed out by \(\mu\) and the multiplication \(\mu(x\widetilde m)\) from the earlier calculation. The twisted extension (1) tensored with \(\mathcal O_P(1)\) has boundary on \(\ell\in H^0(H)\) equal to \(P_\mu(\ell m)\) after trace, by functoriality.

No property of a pure power was used. The same interpretation works for every such extension. When the original deformation supplies only a difference map into \(\mathcal O_X\) that does not land in \(T\), that more general map has not been identified with (1).

## 2. Construct the curve and the line bundle

Put \(\mathcal A=\mathcal O_P/I^2\). For any \(b:N^\vee\to L\) form the algebra
\[
 \mathcal O_{R_b}=(\mathcal A\oplus L)/\{(x,-b(x)):x\in N^\vee\}.
\]
The product before quotient is \((a,u)(a',u')=(aa',\bar a u'+\bar a' u)\), where bars denote restriction to \(C\). Thus \(R_b\) is a square-zero double of \(C\) with ideal \(L\), and \(\mathcal A\to\mathcal O_{R_b}\) gives its map \(f_b\) to the ambient space. Since \(C\) is smooth, it is locally the ordinary split double. The map is a closed immersion exactly when \(b\) is surjective. Even if \(b\) vanishes somewhere the abstract ribbon is defined everywhere. Its arithmetic genus is \(1-\chi(\mathcal O_C)-\chi(L)=5\).

With \(b=b_m\), the action of the new algebra on \(E_m\) is
\[
 (a,u)e=ae+u\bar e .
\]
The defining relation acts by zero. Each \(e_i\) freely generates \(E_m\) over this algebra since multiplication by it induces the identity on the kernel and quotient of the two extensions. Consequently \(E_m\) is a line bundle with transition functions \(1+(e_j-e_i)\). In particular its class is \(\lambda_m\).

Conversely such a mapped ribbon and a line bundle with specified trivialization on \(C\) recover (1). This also gives an elementary explanation of the natural splitting
\[
 \operatorname{Ext}^1_P(\mathcal O_C,L)
 \simeq H^1(L)\oplus\operatorname{Hom}_C(N^\vee,L).
\]
The choice \(\mathcal O_{R_b}\) itself realizes \((0,b)\). The two components of an arbitrary extension add under Baer sum. In the original problem only the extensions coming from the given module and sections are sampled.

## 3. Why the canonical bundle enters

For a ribbon with ideal \(L\), the dualizing bundle restricts to \(\omega_C L^{-1}=H\). Indeed the annihilator of \(L\) in \(\omega_R\) is both \(L\otimes\omega_R|_C\) and \(\omega_C\) by finite duality. Thus
\[
 0\to\omega_C\to\omega_R\to H\to0.
\]
All five quartics lift uniquely to \(\omega_R\), since the first term has no sections and \(h^0(\omega_R)=5\). The fixed restriction \(H\) makes the set of its line-bundle lifts a torsor under \(H^1(L)\). Take \(\omega_R\) as origin. For any other lift \(\mathcal F\), the boundary of a section \(\ell\) is given by multiplying the transition cocycle of \(\mathcal F\omega_R^{-1}\) by \(\ell\). Its trace is the Serre pairing with that class.

Apply this first to \(H_b=f_b^*\mathcal O_P(1)\). It is obtained from the first neighborhood by pushing out along \(b\). Its section boundary is \(b_*\gamma(\ell)\), with \(\gamma\) the first-neighborhood boundary. Thus
\[
 [H_b\omega_R^{-1}] (\ell)=\langle\gamma(\ell),b\rangle .
\]
All ambient linear forms lift to \(H_b\), so this class belongs to \(V^\perp\). Apply the same argument to \(E_m\otimes H_b\). Addition of Picard classes gives
\[
 P_\mu(\ell m)=\lambda_m(\ell)+\langle\gamma(\ell),b_m\rangle .
\]
This is a product of line bundles written additively in the square-zero Picard group. Neither summand is intrinsically privileged. The coordinate \(h\) is a chosen representative of the quotient \(H^0(H)/V\).

## 4. What the four normal parameters remember

The tangent sequence tensored by \(L\), together with the restricted Euler sequence, gives
\[
 0\to V^\perp\longrightarrow H^0(N\otimes L)
 \longrightarrow H^1(T_C\otimes L)\to0. \tag{2}
\]
Indeed \(T_C L=H^{-1}\) has no sections, and the Euler sequence
\(0\to L\to V^*\otimes\omega_C\to T_P|_C\otimes L\to0\)
identifies the middle tangent bundle's sections with \(V^\perp\) and its first cohomology with zero, by duality. The quotient in (2) is the class of the abstract ribbon, the pushout of the conormal sequence up to sign.

There is a geometric splitting. For each abstract ribbon use the unique lifts of the four ambient sections to its canonical bundle. They generate it since they do on the reduction, and so give a map to \(P\). This is the unique map over the fixed embedding with canonical hyperplane bundle, up to the marked identifications. Indeed an identification of that bundle with the canonical one can be normalized on the reduction, and the lifts are then unique. On a split ribbon a change of map is a derivation in \(H^0(T_P|_C\otimes L)\), and its change of hyperplane bundle is the Euler connecting map, up to sign. Equivalently the linear map \(b\mapsto[H_b\omega_R^{-1}]\) is injective on the kernel of (2) by the uniqueness just proved. Thus the four parameters separate as
\[
 H^0(N\otimes L)\simeq
 \underbrace{H^0(\omega_C H)^*}_{\text{abstract double curve, dimension 3}}
 \ \oplus\
 \underbrace{(H^0(H)/V)^*}_{\text{hyperplane class relative to canonical, dimension 1}} .
\]
These are dimensions with the reduction and its nilpotent line marked, before any quotient by automorphisms.

The same argument works for a rational curve with a basepoint-free embedding by a subsystem \(V\subset H^0(\mathcal O(d))\), taking \(L=\omega_C H^{-1}\). The ribbon has genus \(d+1\). The dimensions become \(d-1\) and \(\operatorname{codim} V\). The abstract ribbon and its chosen map are distinct even when some maps cease to be embeddings.

## 5. One ribbon with a moving projection

In the kernel basis of [R-0170](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/early_fifth_coordinate_loss.md#which-ribbons-retain-the-coordinate), write \(b=(U,V')\) and let \(A(s,t)^t=(U,-V')^t\). The graph calculation says that \(h\) lifts exactly when \(\operatorname{tr} A=0\). This linear calculation applies without a rank assumption on \(A\), since it asks whether \(b\) extends across the middle bundle \(\mathcal O(-6)^3\).

The scalar matrices give the split ribbon. To check this in the same coordinates, the two conormal rows in the four ambient coordinates are
\[
 (2t^3,-3st^2,s^3,0),\qquad (0,t^3,-3s^2t,2s^3).
\]
They are the combinations \((2t,s,0),(0,t,2s)\) of the three shifted syzygies of the rational normal quartic, with the missing column deleted. On \(s\ne0\) and \(t\ne0\), respectively, take Euler lifts
\[
 (0,0,s^{-2},ts^{-3}),\qquad (-st^{-3},-t^{-2},0,0).
\]
Their difference is the quartic parametrization times \(s^{-3}t^{-3}\). They give a single tangent section whose two normal values are \((s,-t)\), hence the identity matrix. This spans the kernel of (2). In these frames the abstract class is therefore encoded by the traceless part of \(A\), while the hyperplane discrepancy is proportional to its trace.

Now fix
\[
 A_c=\begin{pmatrix}1+c&0\\0&-1+c\end{pmatrix}.
\]
The abstract marked ribbon stays fixed. At \(c=0\) its hyperplane bundle is canonical. Adding \(c\,\mathrm{Id}\) changes that bundle by a class on the missing-coordinate line. At \(c=\pm1\) the map ceases to be an embedding at one point, while the ribbon itself has not changed. For each \(c\) the compensating bundle is simply \(\omega_R\otimes H_{b_c}^{-1}\). This example concerns the full space of first-neighborhood extensions. It makes no assertion about which members are produced by a fixed higher multiplication module.

## Sources and scope

* [Bayer and Eisenbud, Ribbons and their canonical embeddings](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf), §§1–2, 4 and Theorem 5.1, give the classical classification, gluing of line bundles, and canonical lifting theorem for rational ribbons.
* [Picard groups of thickenings](https://stacks.math.columbia.edu/tag/0C6Q) and [duality on curves](https://stacks.math.columbia.edu/tag/0E31) provide the square-zero Picard sequence and trace pairing.
* The [graph-normal computation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension) identifies the specified section boundary. The present calculation identifies the module extension underlying the two terms with a line bundle on its associated mapped ribbon. No priority claim is intended.
