# Part II — symplectic geometry, A3 resolution and directional nilpotence

[Conversation index](README.md) · [Part I](01-spectral-trace.md) · [Part III](03-filtration-and-forgetful.md)

Reconstructed chronological dialogue, 2026-11-30; the proof owners supply the corrected scope.

## Turn 6

**User:** Let's continue

**Assistant:** Naive torus degeneration really can lose projection-base flatness. Take invariant quartics \(f=x_1^4-x_0^3x_3,\ g=x_2^4-x_0x_3^3\). Their CI comprises four distinct translates. Now \(I=(f^2,g^2+x_0^4 f)\) is a nonreduced CI with the same radical. Under the minimum-weight degeneration the full initial ideal contains \(f^2,x_0^4f\) but cannot contain \(f\), by its ordinary degree four. Thus the initial algebra has a nonzero element killed by \(x_0^4\), so it is not flat over \(k[x_0,x_3]\). Raynaud–Gruson flattening allows base modifications but changes the point where the tangent-weight argument operates. Instead exploit the flat family before taking the limit.

Write \(u=x_0,v=x_3\). The finite flat family \(\Phi:\mathbf A^2\to \operatorname{Hilb}^{4m}(\mathbf A^2)\) carries the Nakajima symplectic form \(\omega=\operatorname{tr}(d\mathsf X\wedge d\mathsf Y)\), with primitive \(\theta=\operatorname{tr}(\mathsf X\,d\mathsf Y)\). These are gauge-invariant on commuting matrices. For one translate, eigenvalues satisfy
\[
 \xi^4=\alpha_i u^3v,\quad \eta^4=\beta_i uv^3,\quad \xi\eta=q_iuv,\quad
 \xi\,d\eta=(q_i/4)(v\,du+3u\,dv).
\]
Sum the contributions with multiplicities:
\[
 \Phi^*\theta=M_1(v\,du+3u\,dv),\qquad
 \Phi^*\omega=2M_1\,du\wedge dv.
\]
Simultaneous triangularization over a splitting field and trace make this valid for repeated schemes (the proof owner uses the universal residue identity). Trace-zero is exactly isotropy.

Both parameter axes map into the punctual Hilbert scheme \(P=\operatorname{Hilb}^{4m}_0(\mathbf A^2)\), since all translates pass through the two endpoints. At \(L=\Phi(0,0)\), define \(e_0=d\Phi(\partial_u)\), \(e_\infty=d\Phi(\partial_v)\). Then
\[
 \omega_L(e_0,e_\infty)=2M_1 .
\]
The obstruction is determined by two first-order tangent directions. The punctual fiber is isotropic on its smooth locus but singular at noncurvilinear points; one cannot infer isotropy for its whole singular tangent space. The example \(F=x_1^2-ux_2,\ G=x_2^2-vx_1\) has punctual axis families, yet \(\operatorname{tr}(\mathsf X\mathsf Y)=3uv,\ \Phi^*\omega=du\wedge dv\). It is a twisted cubic plus a line, not a quartic arrangement.

Quartet spectra impose \(p_{r,s}=\operatorname{tr}(\mathsf X^r\mathsf Y^s)=0\) unless \(r+3s\equiv0\bmod4\); the control violates this (e.g. \(p_{3,0}=3u^2v\)). Next ask whether these stronger spectral conditions force the two tangent directions of a homogeneous punctual CI to pair to zero.

## Turn 7

**User:** Let's start that exploration 

**Assistant:** The group \(\Gamma=\mu_4\subset\operatorname{SL}_2\) acts by \((x,y)\mapsto(\zeta x,\zeta^{-1}y)\). All generic reduced fibers are sums of orbits. The invariant ring is \(k[X,Y,Z]/(XY-Z^4)\), where \(X=x^4,Y=y^4,Z=xy\), the \(A_3\) Kleinian singularity. The quotient point for a translate is
\[
 (X_i,Y_i,Z_i)=(\alpha_i u^3v,\beta_iuv^3,q_iuv),\quad
 \alpha_i\beta_i=q_i^4.
\]
Kuznetsov, [Quiver varieties and Hilbert schemes](https://arxiv.org/abs/math/0111092), relates equivariant Hilbert schemes and Hilbert schemes of the minimal resolution by affine Dynkin quiver stability. Here the diagram is \(\widetilde A_3\). Cycle symmetry does not imply ideal symmetry.

Only the subgroup \(\sigma:(u,x,y,v)\mapsto(u,-x,-y,v)\) is necessary for the earlier sufficient argument. Ordinary homogeneity gives \(\Phi(-u,-v)=\sigma\Phi(u,v)\); sign invariance makes \(\Phi\) even, so \(d\Phi_{0}=0\) and \(M_1=0\). First-order evenness suffices. (This recovers the existing sign-invariant ACM theorem.)

At the central binary CI \(L=(f,g)\) with \(B=k[x,y]/(f,g)\), write
\[
 F=f+uf_0+vf_\infty+\cdots,\qquad
 G=g+ug_0+vg_\infty+\cdots .
\]
The vectors \(e_0=(f_0,g_0),e_\infty=(f_\infty,g_\infty)\) lie in the scalar-weight-one tangent space \(W=B_{a-1}\oplus B_{b-1}\). The symplectic form of weight two pairs this space perfectly with itself. For \(a\le b\), \(\dim W=2a\). The first-order forbidden power sums only remove the two translation directions \(p_{1,0},p_{0,1}\), leaving a symplectic space of dimension \(2a-2\). Higher moments are nonlinear. See Bejleri–Stapleton, [The tangent space of the punctual Hilbert scheme](https://arxiv.org/abs/1604.04915).

The central residue formulation is
\[
 2M_1=\operatorname{Res}_{f,g}(f_0g_\infty-f_\infty g_0).
\]
The numerator has degree \(a+b-2\), exactly the socle degree. Since this graded piece is one-dimensional and residue nonzero there, \(M_1=0\) iff the displayed determinant is zero in \(B\). This recovers earlier determinant and Plücker work; it is already established in the repository.

Let \(\mathcal W_m\) be the inverse image under Hilbert–Chow of the image of the symmetric power of the quotient \(S=\mathbf A^2/\mu_4\) under the orbit-cycle map. Over a single free orbit repeated \(m\) times, the whole Hilbert–Chow fiber is \(\operatorname{Hilb}^m_0(\mathbf A^2)^4\), of dimension \(4(m-1)\); its equivariant part is diagonal after transport, dimension \(m-1\). The extra \(3(m-1)\) degrees of freedom are forgotten by Chow. Study the scalar-weight-one tangent cone rather than the Zariski tangent space: which two-dimensional directions extend to the prescribed quartet family, and are they isotropic?

## Turn 8

**User:** Let's see

**Assistant:** Resolve the spectral collision. For the fixed curve \(C_0\),
\[
 x^4=u^3v,\qquad y^4=uv^3,\qquad xy=uv.
\]
On the \(A_3\) quotient, \((u,v)\mapsto(u^3v,uv^3,uv)\) and \([X:Z^2]=[u:v]\). The Ito–Nakamura orbit Hilbert scheme is the minimal resolution. Blowing up the base origin resolves this map; the exceptional divisor parametrizes the middle exceptional curve. The direction survives though all spectral points collide. The proof owner gives explicit charts.

Fix \([r:s]\) with \(rs\ne0\), put \((u,v)=(\tau r,\tau s)\). The reduced orbit is cut out by \(P=xy-\tau^2rs\), \(H=sx^2-ry^2\), with flat central limit \(J_{r,s}=(xy,sx^2-ry^2)\). These length-four schemes vary, but an actual CI has a single central algebra \(B=k[x,y]/L\).

Assume sole support \(m[C_0]\). Let \(\ell\) be the least positive exponent with \(N^\ell=0\) in the generic transverse nilradical. Products of \(\ell\) of \(P,H\) vanish generically; finite flatness extends this across the ray. The full family contains the reduced orbit family. Therefore
\[
 J_{r,s}^{\ell}\subseteq L\subseteq J_{r,s}\quad(rs\ne0).
\]
Summing the left inclusions, the powers \((sx^2-ry^2)^\ell\) span even-exponent degree-\(2\ell\) monomials, and \(xy(sx^2-ry^2)^{\ell-1}\) spans the odd ones (characteristic zero). Intersecting the right inclusions gives
\[
 (x,y)^{2\ell}\subseteq L\subseteq(xy,x^3,y^3).
\]
For a homogeneous binary CI of type \((a,b)\), its socle degree \(a+b-2<2\ell\); hence \(\ell\ge\lceil(a+b-1)/2\rceil\).

| CI type | \(m\) | minimum \(\ell\) |
|---|---:|---:|
| (4,4) | 4 | 4 |
| (4,5) | 5 | 4 |
| (4,6) | 6 | 5 |
| (6,6) | 9 | 6 |
| (6,8) | 12 | 7 |
| (8,8) | 16 | 8 |

E.g. a hypothetical (6,6) must have transverse length nine and Loewy length at least six. The first moment detects semisimple spectral information, Loewy length nilpotent structure, symplectic pairing endpoint compatibility, and socle degree global CI generation. The exceptional curve constrains nilpotents even though Chow forgets them. Morales–Simis, *Symbolic powers of monomial curves in P^3 lying on a quadric surface* (1992), may already imply stronger bounds; this was not checked against the full paper. Next ask if simultaneous directional relations imply isotropy.

## Turn 9

**User:** Let's see

**Assistant:** Only the minimum-Loewy borderline adds first-order constraints. Put \(d=a+b-2\). Along a direction the nilpotence equations reduce modulo \(\tau^2\) to \((xy,sx^2-ry^2)^\ell=0\). Their degree-\(2\ell\) generators take first-order values in \(B_{2\ell-1}\). If \(2\ell-1<d\) the preceding bound excludes the case; if equal, they constrain the socle; if greater, they are automatically satisfied. Interesting only for \(2\ell=a+b-1\), requiring odd \(a+b\). No extra first-order conditions for (6,6).

In the borderline case the two tangent vectors give residue-normalized functionals \(\lambda,\mu:k[x,y]_{2\ell}\to k\). The directional constraints are
\[
 (r\lambda+s\mu)((xy)^j(sx^2-ry^2)^{\ell-j})=0\quad (0\le j\le\ell).
\]
They reduce to
\[
 \lambda=c[x^{\ell+1}y^{\ell-1}],\qquad
 \mu=c[x^{\ell-1}y^{\ell+1}].
\]
By descending induction, \(j=\ell\) kills middle values, \(j=\ell-1\) gives the common scalar, and subsequent identities determine two more values at each end. Perfect graded CI duality \(B_i\otimes B_{d-i}\to B_d\) reconstructs endpoint tangent vectors, so \(c=0\) implies \(e_0=e_\infty=0\) and \(M_1=0\). Both functionals annihilate \(L^2\); if \(a\le b\) then
\[
 \operatorname{coeff}_{x^{\ell+1}y^{\ell-1}}(f^2H)=\operatorname{coeff}_{x^{\ell-1}y^{\ell+1}}(f^2H)=0
 \quad (\deg H=b-a-1).
\]
These restrict the smaller central binary form, but \(c=0\) is not established.

Control \(B=k[x,y]/(x^6,y^6)\), \(F=x^6-uy^5,G=y^6-vx^5\) has pairing \(\operatorname{Res}_{x^6,y^6}(x^5y^5)=1\), yet satisfies the first-order directional constraints for \(\ell=6\) and the first-order translation trace conditions. It is not a translated-quartic realization; it demonstrates insufficiency of the linearized conditions.

Shift from the Loewy length to the whole generic flag \(E\supset N\supset N^2\supset\cdots\supset0\) and \(\operatorname{gr}_N E=\bigoplus N^j/N^{j+1}\). Ask how the graded layers extend across the exceptional curve, retaining multiplication and nilpotent data. Do not continue higher Loewy calculations alone.

## Turn 10

**User:** Ok. Let's update our repo to include all the work through this point and the suggested next step

**Assistant:** Opened [draft PR #184](https://github.com/markluxton1/STCI/pull/184), branch research/chow-spectral-directional-filtration, with five commits across four files. Its mathematical account consolidates the norm and spectral operators, symplectic interpretation and residue, \(A_3\) McKay geometry, Hilbert-function and flatness counterexamples, directional compatibility and Loewy bound, and borderline calculation. Linked the already reviewed results rather than duplicating them. The queue and framework record the next step: study the canonical saturated flag \(\mathcal F^j=E_{\rm bl}\cap N_K^j\) on the blown-up base, its multiplication and exceptional-curve specialization. Branch diff and files verified, independent six-perspective mathematical review and structural checks outstanding; PR left unmerged and the new results provisional.
