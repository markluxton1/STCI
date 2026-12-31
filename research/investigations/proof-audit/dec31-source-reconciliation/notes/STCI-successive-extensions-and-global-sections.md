# When a new layer contributes global sections

29 December 2026 · Successive extensions, normal multiplication and section lifting

The distinction is between a section on a quotient, a section of the filtered module with that leading term, and a section that gives new information after ambient sections have been removed. They can have very different dimensions. The calculation below works with the entire filtration. No transverse coordinate or splitting of the thickening is needed.

## 1. Two spaces determine the last lifting step

Let \(C\) be a smooth integral projective curve in a smooth projective ambient space \(P\), with ideal \(I\). Work over an algebraically closed field of characteristic zero. Let \(F\) be a pure coherent module on a finite thickening of \(C\). Write
\[
 D_0=0,\qquad D_j=0:_F I^j,\qquad A_j=D_j/D_{j-1}.
\]
In the previous application \(F=\bar M\), the intermediate equation module after removing finite-length torsion. Twists \(t\) use the given ambient polarization. Each \(A_j\) is a vector bundle on \(C\). Indeed \(F/D_j\) embeds locally in a sum of copies of \(F\) by multiplying by generators of \(I^j\), so it is pure if nonzero. Also \(I A_j=0\).

For \(j\ge2\) record the contribution of the \(j\)-th layer by
\[
 \mathcal N_j(t)=H^0(D_j(t))/H^0(D_{j-1}(t))\subset H^0(A_j(t)).
\]
The elementary boundary test is \(\mathcal N_j(t)=\ker[H^0(A_j(t))\to H^1(D_{j-1}(t))]\). To see precisely what the **shorter intervals** already determine, put
\[
 U=\operatorname{im}\left[H^0((D_j/D_1)(t))\to H^0(A_j(t))\right],
 \qquad Q=\operatorname{im}\left[H^1(A_1(t))\to H^1(D_{j-1}(t))\right],
 \qquad V=Q^*.
\]
Thus \(U\) is the set of candidates that lift with the bottom layer omitted. The space \(Q\) is the part of bottom cohomology that cannot be removed by changing the partial lift. Serre duality on \(C\) realizes \(V\) as a subspace of \(H^0(A_1^\vee\otimes\omega_C(-t))\).

Both \(U,V\) only require the two proper intervals \(D_j/D_1\) and \(D_{j-1}\). The last datum is a pairing
\[
 \boxed{\quad c_j(t):U\otimes V\longrightarrow k,\qquad
 \mathcal N_j(t)=\ker\big[U\longrightarrow V^*\big].\quad}          \tag{1}
\]
For \(x\in U\), choose a partial lift to \(D_j/D_1\). Lift locally once more and take differences in \(A_1(t)\). A different partial lift changes the class by the boundary of a section of \((D_{j-1}/D_1)(t)\). Its image in \(Q\) is independent of all choices. Pair this image with \(V\). Exactness proves (1). For \(j=2\) this is just the original boundary. For \(j=1\) all sections of \(A_1(t)\) contribute.

This is also the final differential out of the top layer in the finite filtered cohomology spectral sequence. On a curve only \(H^0\) and \(H^1\) occur. Higher differentials can still cross arbitrarily many layers. The construction with two intervals supplies the calculation without indexing a spectral sequence. It applies recursively inside any shorter interval.

### What multiplication supplies

The normal symbols give injections
\[
 A_j\hookrightarrow N_{C/P}\otimes A_{j-1},\qquad
 A_j\hookrightarrow \operatorname{Sym}^{j-1}N_{C/P}\otimes A_1.
\]
For example, if every product by \(j-1\) normal factors is zero, the section is in \(D_{j-1}\). These are sheaf injections. Their fiber ranks can drop. For a global form \(f\in H^0(I^a(l))\), \(a<j\), multiplication sends \(D_j\) to \(D_{j-a}(l)\) and \(D_{j-1}\) to \(D_{j-a-1}(l)\). The boundary maps commute with this operation. Thus a realizable leading section gives realizable products at every lower level. Actual multiplication also retains relations with zero principal symbol.

There is a precise limitation. Multiplication by \(I\) factors through the map
\[
 I\otimes(D_j/D_1)\longrightarrow D_{j-1}.
\]
Changing the gluing from \(A_j\) directly into \(A_1\) can leave this whole map unchanged. This is stronger than just fixing graded normal symbols.

## 2. How much freedom is left after fixing normal multiplication?

Keep the two proper intervals identified, with their common overlap, and fix the displayed \(I\)-action. Suppose one completion exists. The remaining marked module gluings form a torsor under
\[
 \operatorname{Ext}^1_C(A_j,A_1)=H^1(C,A_j^\vee\otimes A_1).          \tag{2}
\]
This concerns completions as modules. A prescribed presentation, algebra structure, or homogeneous family may cut out a smaller space.

Here is a direct description. Compare two completions by taking their fiber product over the common \(D_j/D_1\), then quotienting by the diagonal \(D_{j-1}\). This is an extension of \(A_j\) by \(A_1\). Its \(I\)-action is the difference of the two fixed multiplication maps, hence zero. It is therefore an extension on \(C\), locally split. A splitting identifies the two completions locally respecting the markings. Automorphisms inducing the identity on both proper intervals are exactly \(1+i\psi p\), where \(p:D_j\to A_j\), \(i:A_1\hookrightarrow D_j\), and \(\psi:A_j\to A_1\). These add because \(pi=0\). Gluing by such automorphisms realizes every class in (2), preserving the full \(I\)-action. The annihilator filtration stays the same locally and hence globally.

For \(\alpha\) in (2) the resulting pairing satisfies
\[
 \boxed{\ c_{j,\alpha}(t)(x,y)=c_{j,0}(t)(x,y)+
   \langle\alpha,x\otimes y\rangle,\quad x\in U,\ y\in V.\ }       \tag{3}
\]
Indeed a change of transition adds the cocycle \(\psi x\) to the bottom differences in (1). The tensor product in (3) is the ordinary multiplication of sections into \(H^0(A_j\otimes A_1^\vee\otimes\omega_C)\). This identifies exactly the invisible gluing changes at a given twist as the annihilator of the product space, when comparing the actual pairings. The same \(\alpha\) acts at all twists.

### A uniform count and the first jump

Put \(u=\dim U,\ v=\dim V\). Every completion contributes at least \(\max(0,u-v)\) independent sections. In the full family (2), the general completion satisfies
\[
                 \dim\mathcal N_j(t)=\max(0,u-v).                \tag{4}
\]
For a fixed nonzero \(x\in U\), making it lift costs exactly \(v\) independent affine linear conditions. Indeed \(y\mapsto x\otimes y\) is injective on sections since the curve is integral. This also proves that a particular nonzero \(x\) can always be made to lift in the full family.

For (4), take \(r=\min(u,v)\) general points. Evaluation with suitable fiber covectors gives \(r\) independent functionals on \(U\), and independently on \(V\) at the same points. This follows inductively by choosing a point where a remaining section on each side is nonzero. Summing the corresponding rank-one evaluations of \(x\otimes y\) gives a variation of rank \(r\). Adding a general multiple to the fixed matrix preserves maximal rank. Only finitely many twists have both spaces nonzero, so one general choice works for every twist at once.

If \(u,v>0\), the first jump above (4) is an irreducible determinantal locus of codimension \(|u-v|+1\) in the full gluing space. Homogenize the affine matrix by introducing one variable for the fixed term. It is 1-generic since a nonzero pair of sections has nonzero tensor product. Apply the maximal-minor theorem for 1-generic matrices, restricting to the affine chart. The chart meets the locus since a prescribed vector on the smaller side can be made to lie in the kernel. No such generality assertion is assumed for the specific module \(\bar M\).

The spaces \(U(t)\) grow in dimension with \(t\) and \(V(t)\) decrease, by multiplying by an ambient linear form nonzero on the curve and by duality on the bottom layer. For nonzero \(A_j\), the first twist of a new section for general gluing is the least \(t\) with \(u(t)>v(t)\). For a fixed gluing use (1) and (3).

## 3. A fixed thickening of the rational quartic, all twists

On its smooth quadric \(Q=\mathbf P^1\times\mathbf P^1\), the rational quartic is a divisor of type \((1,3)\) after ordering the rulings. Let \(X_N=NC\) inside \(Q\) for \(N\ge3\). Write \(\mathfrak a=I_{C/X_N}\). Its successive powers have quotients \(\mathcal O_{\mathbf P^1}(-6i)\), since \(C^2=6\). Consider line bundles \(\mathcal L_\alpha\) on this **fixed** curve that are trivial on \(X_{N-1}\), with transition functions \(1+\alpha_{ij}\) in the last power. They are parametrized by
\[
 \alpha\in H^1(\mathcal O_{\mathbf P^1}(-6(N-1)))=
 R_d^*,\quad d=6N-8,\quad R_i=H^0(\mathbf P^1,\mathcal O(i)).
\]
Indeed global units on \(X_{N-1}\) are constants by negativity of the nilpotent layers. The square-zero Picard sequence applies.

For \(F=\mathcal L_\alpha\), \(D_j=\mathfrak a^{N-j}F\). Every proper interval is unchanged as \(\alpha\) varies, because the added term kills \(\mathfrak a F\) and disappears modulo \(\mathfrak a^{N-1}F\). All normal products from \(F/D_1\) into \(D_{N-1}\) are unchanged too. We ask which sections of the **top quotient** \(F/\mathfrak a F=\mathcal O_C\) lift at ambient twist \(t\). Write \(W_t\) for the restrictions of ambient degree-\(t\) forms to \(C\). It is \(R_{4t}\) for \(t=0\) or \(t\ge2\), and \(W_1=\langle s^4,s^3u,su^3,u^4\rangle\) in binary coordinates \(s,u\).

For every \(\alpha\) the exact answer is
\[
 \mathcal N_N(t)=
 \begin{cases}
  0 & t<0,\\
  \{x\in W_t:\alpha(xR_{d-4t})=0\} & 0\le t\le N-2,\\
  R_{4t} & t\ge N-1 .
 \end{cases}                                                     \tag{5}
\]
If a binary space has negative index it means zero.

**Proof.** Through twist \(N-2\), all sections on \(X_{N-1}\) lift to \(Q\) by the divisor sequence with kernel \(\mathcal O_Q(t-N+1,t-3(N-1))\). Both entries are negative, so \(H^1\) vanishes by Künneth. Such sections also lift to \(X_N\) before twisting by \(\mathcal L_\alpha\). Consequently there is no bottom ambiguity and the full bottom dual \(R_{d-4t}\) survives. Equation (3) gives the middle line.

For \(t\ge N-1\), the bottom into \(D_{N-1}=\mathfrak a\) is the inclusion \(\mathfrak a^{N-1}(t)\to\mathfrak a(t)\). On \(X_{N-1}\) this middle module is the restriction of \(\mathcal O_Q(t,t)(-C)\). By adjunction and Serre duality its \(H^1\) is dual to the sections of
\(\mathcal O_{X_{N-1}}(N-2-t,3N-2-t)\).
These sections lift to \(Q\), as the kernel of restriction is \(\mathcal O_Q(-1-t,1-t)\) with vanishing \(H^1\) for \(t\ge2\). The first entry \(N-2-t\) is negative. Thus \(H^1(\mathfrak a(t))=0\), and all top sections lift. This proves (5).

The first appearance is especially simple. For general \(\alpha\),
\[
 \boxed{\quad \min\{t:\mathcal N_N(t)\ne0\}=\lfloor 3N/4\rfloor.\quad} \tag{6}
\]
For \(2\le t\le N-2\) the dimension is
\(\max(0,(4t+1)-(6N-7-4t))=\max(0,8t+8-6N)\).
At twists zero and one the general kernel is zero. The end of (5) covers the first twist if it is outside the middle range. The zero gluing instead has its first top section at twist zero. Formula (5) treats special gluings by the catalecticant of a single binary functional in all twists.

For example take \(N=8\), \(t=5\). The top and bottom dual both have dimension 21. With trivial gluing all 21 top sections lift. With general gluing none lift. There are still 15 sections on the lower layers, giving **36 versus 15** sections of the entire module, respectively. At twist six a general gluing admits eight new top symbols. This illustrates a change of the module on the same multiple curve, not a variation of its embedded ideal.

## 4. What actually appears at the depth from the line calculation?

Retain the previous example \(x^p,\ y^{2k}-B_0xy^k-Ax^2\) on a line, \(p\ge3,\ k\ge4\), with relatively prime base forms \(A,B_0\) of degrees \(2k-2,k-1\). Write \(J\) for this ideal, \(I=(x,y)\), \(K=J:I\), \(B=J/JK\), \(M=J/(JK+I^q)\), \(q=(p+1)k\). Filter \(F=M/\mathrm{torsion}_{\rm points}\). Use twist \(s=p+2k-4\), weight \(k\) on \(x\) and one on \(y\). Set \(m=(p-1)(k-1)+1\). This section concerns only the weight \(q\) summand after finite projection to the line, which is where the pure-power functional is evaluated.

The preceding depth calculation showed that \(j=2k-2\) gives the full weight-\(q\) bundle and that the earlier layer has no sections at \(s\). One can count exactly how much passes through that step. The earlier bundle is
\[
 (D_{j-1})_q(s)=\mathcal O(-m+k-3)\oplus \mathcal O(-k-2).
\]
Indeed the earlier proof gave containment in the subbundle generated by \(v_1=xy^{pk}\) and the pure second multiplier \(w_0=x^{p-2}y^k-B_0x^{p-1}\). Conversely \(I^{2k-3}v_1\subset I^q\) and \(y^kw_0=0\) in the predecessor. All mixed products of that order on \(w_0\) exceed the predecessor's top weight. This proves equality.

The full presentation on the line is
\[
 0\to\mathcal O(-m-2)\xrightarrow{v_0}
 \mathcal O(k-4)\oplus\mathcal O(2k-5)\oplus\mathcal O(-3)\oplus\mathcal O(-k-2)
 \to F_q(s)\to0,
\]
where \(v_0=y^q\) in the equation module. The projection of \(v_0\) to the last two summands is everywhere nonzero. In the basis \(x^{p-1},x^{p-2}y^k\), multiplication by \(y^k\) followed by taking the \(x^{p-1}y^k\) coefficient gives \(c_{p-1}\), and the second coordinate is \(c_{p-2}\). Here \(\sum c_iw^i=(1-B_0w-Aw^2)^{-2}\). Consecutive coefficients have no common zero by the recurrence \(i c_i=(i+1)B_0c_{i-1}+(i+2)Ac_{i-2}\). Thus factoring out the first two summands leaves a line of degree \(m-k-3\). These three line degrees are nonnegative, so \(H^1(F_q(s))=0\). Degree subtraction now gives \((A_j)_q(s)=\mathcal O(2m+2k-7)\).

| At layer \(2k-2\), weight \(q\), twist \(s\) | Dimension |
|---|---:|
| Candidate sections on the new quotient | \(2m+2k-6\) |
| Lost to the boundary into the preceding bundle | \(m+3\) |
| Actual new sections of the filtered module | \(m+2k-9\) |
| Already supplied by \(B_q(s)\) | \(3k-7\) |
| Remaining independent tests | \(m-k-2\) |

For the earlier endpoint \(p=3,k=4\), the counts are \(16,10,6,5,1\), respectively. Thus the first distinguishing layer contributes exactly one test after ambient sections have been removed. This computation uses the actual extension, without a generality assumption on it.

## 5. Reading the scope of the result

The interval formula, its response to changes in gluing, and the count for unrestricted marked gluings apply uniformly. The role of the previous ribbon formula is now the length-two instance of a larger calculation. The example on the quartic varies line bundles on \(NC\subset Q\), and the line example uses an actual homogeneous equation module. Neither says that arbitrary gluings can be realized by changing two equations on the quartic. For a specified homogeneous construction one must retain the actual pairing (1), together with the image of ambient sections.

### References and checks

* [Drézet on canonical filtrations](https://webusers.imj-prg.fr/~jean-marc.drezet/papers/conf.pdf), and [Stacks, filtered complexes](https://stacks.math.columbia.edu/tag/012K), for the filtration context and convergence. The interval calculation works without a primitive assumption.
* [SGA 7 I, Exposé IX, §9.3](https://grothendiecksga.com/read/sga7/fr/9-9.html), on blended extensions. Fixing the entire normal action cuts the difference extension down to the reduced curve.
* [Stacks, duality on curves](https://stacks.math.columbia.edu/tag/0E31) and [Picard groups of thickenings](https://stacks.math.columbia.edu/tag/0C6Q).
* Eisenbud, *The Geometry of Syzygies*, Theorem 6.4, on maximal minors of 1-generic matrices. Only the first rank drop is asserted above.
* [Quartic coordinate calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/incoming_coordinate_sections.md) and the preceding note on depth of homogeneous multiplication for the setup of §4.

As arithmetic checks, the cutoff was compared with (5) for \(3\le N\le100\). For \(3\le N\le17\), all 135 middle-range matrices had maximal rank for the rational functional \(\alpha_i=1/(i+1)\), checked by nonzero maximal minors modulo \(1000003\). The proofs do not depend on these checks.
