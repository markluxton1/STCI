# Weighted multiplication when the last residual quartic is absorbed

29 December 2026 · Research note · Characteristic zero

**Conclusion.** For an actual incoming family the right weight is the order lost by multiplication in the *total* complete intersection. This gives R-0221's tensor identity for every exponent. There is also a formula using only the multiplication of the moving predecessor and the first displacement. It works when the predecessor acquires a second socle generator. Even the whole residual graph and both special schemes can fail to specify the answer locally.

## 1. Scope and prior results

Use the [December 28 roadmap](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/unrestricted-roadmap.md) and the hypotheses of [R-0217](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/moving_predecessor_and_attachment.md). Over \(V=k[[\pi]]\) take a fiberwise proper pair \(W=(F_a,G_b)\) through the fixed smooth rational quartic \(C\), with \(5\le a\le b\), \(ab=4m\). The generic primary part \(Y_\eta\) has length \(n=m-1\) transversely. The remaining smooth rational quartic has smooth closure \(D\) specializing to \(C\). The special pair has sole support \(C\). Write \(Y=W:D\), so \(Y_0=W_0:C\). All powers below are sheaf powers. Set
\[
 I=I_{C_V},\quad J=I_Y,\quad L=J/I_W\simeq\omega_{D/V}(4-a-b),
 \quad T=L_0,\quad D_H=4(a+b)-14.
\]
Here \(D_H\) is a number. Let \(A_0,H_0\) be the flat limits on \(D\) of the reduced-curve and full-primary attachments, respectively. Write \(h\) for the order of the first displacement, \(v\in H^0(C,N)\) for its coefficient, \(Z=Z(v)\) for its common zero divisor. As in [R-0221](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/limiting_attachment_and_top_multiplication.md), put
\[
 r=\max\{i:I^i\mathcal O_{W_0}\ne0\},\qquad
 q=\min\{i:I^i\mathcal O_{Y_\eta}=0\}.
\]
Thus \(r\le q\le n\). In [R-0223](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/canonical_degree_and_attachment.md) the letter \(r\) for primary length corresponds here to \(n\).

* Relative linkage gives the restriction \(\delta:L\to\mathcal O_D\). In graph coordinates its local equation is the residual normal Jacobian, up to a unit. Write \(\delta=\pi^e\delta'\), \(\delta_0=\delta'|_C\). Then \(H_0=\operatorname{div}\delta_0\), \(\deg H_0=D_H\), and \(A_0\le H_0\le qA_0,\ A_0\le Z,\ \deg Z\le7\). R-0221 computes the tensor from the endpoint for \(q=r\).
* At the generic point of the special curve, the transverse algebra is a finite free local complete intersection over a complete DVR with a generically simple augmented point. Its congruence ideal is the evaluation of the annihilator of the augmentation kernel. The Wiles–Lenstra equality identifies its order with the cotangent length, here the order of the Jacobian determinant. See [Iyengar–Khare–Manning, Thm. 9.5, codimension zero](https://arxiv.org/pdf/2206.08212) and [Tate's different formula](https://stacks.math.columbia.edu/tag/0BWB). The equality of orders alone forgets the horizontal divisor.
* For a one-dimensional Cohen–Macaulay local ring admitting a canonical ideal, the canonical degree is classical [Ghezzi–Goto–Hong–Vasconcelos, Thm. 2.2](https://arxiv.org/pdf/1701.05592). R-0223 gives \(B(Y_\eta)=nA_\eta-H_\eta\) in this geometry. Its specialization formula for \(B(Y_0)\) requires generic Gorensteinness of \(Y_0\).
* [Granger's punctual deformation theorem](https://doi.org/10.24033/msmf.293) lowers order at fixed colength in the complex plane. It does not prescribe this linked point, descend a deformation to \(k(C)\), or supply homogeneous lifts. Compare [R-0225](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/normal_order_and_first_trace.md) and [R-0226](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/rescaling_and_descent_of_normal_forms.md) on traces and descent.

The gap here is the leading coefficient after ordinary special multiplication and the special canonical determinant have vanished. The arguments below are deductions for the specified family. No priority claim is intended.

## 2. The divided multiplication formula

For every \(j\ge q\) define
\[
 d_j=\max\{d:I^j\mathcal O_W\subseteq\pi^d\mathcal O_W\}.
\]
This uses just the marked algebra with its base parameter. Then
\[
 \boxed{d_j=jh-e,\qquad
 \mu_j:\operatorname{Sym}^jN^\vee\longrightarrow T,\qquad
 \delta_0\mu_j=v^{\otimes j}.}                                      \tag{1}
\]
Here \(\mu_j\) is multiplication divided by \(\pi^{d_j}\) before reduction. If \({\rm im}(\mu_j)=T(-S_j)\), then
\[
 H_0+S_j=jZ,\qquad S_j=(jA_0-H_0)+j(Z-A_0).
 \tag{2}
\]
In particular \(d_q>0\) precisely when \(q>r\). For \(q=r\) this is R-0221. Higher powers add no independent divisor since \(S_{j+1}=S_j+Z\).

**Proof.** Flatness of \(Y\) extends \(I^q\subset J\) from the generic fiber. The kernel \(L\) of \(\mathcal O_W\to\mathcal O_Y\) is \(\pi\)-saturated. Hence the order in the definition can equally be measured in \(L\). On \(D\) the image of \(I^j\) is exactly \((I\mathcal O_D)^j\), with vertical order \(jh\). Restriction multiplies the image in \(L\) by \(\delta\). This proves \(d_j=jh-e\) at the generic point and everywhere by divisibility along the Cartier fiber of the smooth surface \(D\). The next power has order \(d_j+h\). Thus division and reduction kill \(I^{j+1}\) and \(\pi I^j\), giving the indicated map. Reducing evaluation after division by \(\pi^{jh}\) proves (1). Common zeros give (2). Finally the undivided \(q\)-th power survives exactly for \(q=r\). \(\square\)

More generally a section \(f\in J\) of order \(i\) in \(L\) satisfies
\[
 [\pi^{-e-i}f|_D]_0=\delta_0[\pi^{-i}(f\bmod I_W)]_0.
\]
This is the relevant weighting even with cancellations between terms. The order of evaluation on the ambient ring is a semivaluation with kernel \(I_D\). It need not descend to the special algebra. Arbitrary lifts of a special class can even have their evaluations killed by subtracting a scalar series divisible by \(\pi\). The restriction to \(J\) and its integral position in \(\mathcal O_W\) matter.

**Recovery.** Given \(v\) and \(\mu_q\), (2) gives \(H_0\), and (1) gives \(\delta_0\) in compatible frames. Given just \(\mu_j\), its generic pure power determines the direction line. If \(j>D_H\) then \(Z=\lceil S_j/j\rceil\) coefficientwise, so \(H_0\) and the projective displacement follow. For smaller \(j\) use \(jZ\ge S_j\) and the degree of that saturated line. The divided maps depend on the family. For fixed \(q\), the marked \(W\) modulo \(\pi^{d_q+1}\) suffices to extract \(\mu_q\). A change of uniformizer rescales leading tensors compatibly and leaves all divisors unchanged.

## 3. The requested transverse example

For \(F=x^2-\pi y,\ G=y^2-\pi xy\), elimination after inverting \(\pi\) gives
\[
 y=x^2/\pi,\qquad \pi^2G=x^3(x-\pi^2).
\]
The primary closure is \(J=(x^2-\pi y,xy,y^2)\), free quotient with basis \(1,x,y\). The residual graph is \((\pi^2,\pi^3)\). The total algebra is free on \(1,x,y,xy\) by the relations and generic length. Its special ideal is \((x^2,y^2)\). The special predecessor is \((x,y)^2\) with socle spanned by \(x,y\).

In the total algebra \(s=xy\) generates \(L\), since \(xs=\pi^2s,\ ys=\pi^3s\) and killing it gives \(Y\). Thus
\[
 s|_D=\pi^5,\qquad
 \det\begin{pmatrix}2x&-\pi\\-\pi y&2y-\pi x\end{pmatrix}_{D}=\pi^5.
\]
We have \(q=3,r=2,h=2,e=5,d_3=1\). Of \(x^3,x^2y,xy^2,y^3\) only \(x^3=\pi s\) survives division by \(\pi\) and reduction. In the original coordinates the weights \(2,3\) correctly give \(2+3=5\) for \(xy\). The ordinary quadratic multiplication is mixed and \(2h=4\) misses the answer. Over a transverse field this computes a vertical order. There is no horizontal point of attachment to count until a parameter along the curve is supplied.

## 4. The whole graph can miss the attachment

Here is a uniform local control. Work over \(R=k[[z,\pi]]\), choose \(u,w\ge2\), \(\alpha,\beta\in\pi R\) nonzero, \(X=\alpha\beta\), and put
\[
 t=y+\beta x^{u-1},\qquad F=x^u-\alpha t,\qquad
 G=t^{w-1}(t-\beta x^{u-1}).
\]
The residual graph is **always** \((X,0)\). To see the same ambiguity with both coordinates moving, replace \(y\) throughout by \(y-\pi x\). The common graph then becomes \((X,\pi X)\) without changing the special fiber. For \(u=w=2,\ \alpha=\beta=\pi\) the change from \(y\) to \(t\) gives exactly the previous example. In the coordinates with graph \((X,0)\) every nonzero evaluation of a constant-coefficient series over \(k((z))\) has order a multiple of \(h\). In particular such series cannot detect order five when \(h=2\).

Put \(n=uw-1\). Eliminating \(t\) over the fraction field gives \(G=x^n(x-X)/\alpha^w\). The transverse algebra is free over \(R\) on the rectangle \(x^i t^j,\ i<u,\ j<w\). Indeed \(x^n(x-X)=0\) holds integrally by multiplying \(G\) by \(\alpha^w\) and using \(F\). Also \(G\) is monic in \(t\), so the polynomial quotient is finite over \(R\). Its closed fiber has the stated basis. Nakayama gives generators and the generic length \(uw\) gives independence. The top monomial \(s=x^{u-1}t^{w-1}\) satisfies \(xs=Xs,\ ts=\beta X^{u-1}s\). Its quotient is free, so \(J=(F,G,s)\) is the primary closure by generic identification. We get
\[
 q=n,\quad r=u+w-2,\quad
 \delta=s|_D=X^{u-1}(\beta X^{u-1})^{w-1}
 =\alpha^{n-w+1}\beta^n,\qquad d_q=(w-1)\operatorname{ord}_\pi\alpha .
\]
The Jacobian gives the same expression by differentiating the eliminated polynomial and multiplying by \(\alpha\). In fact \(x^n=\alpha^{w-1}s\).

* Take \((\alpha,\beta)=(\pi z,\pi)\) or \((\pi,\pi z)\). The graph, endpoint, predecessor at zero, \(q,r,h,e\), and all ambient evaluations agree. Yet \(H_0\) has multiplicity \(n-w+1\) or \(n\) at \(z=0\). The reduced attachment has multiplicity one in both. Even with a fixed total on an affine chart one can interchange two distinct linear factors between \(\alpha/\pi\) and \(\beta/\pi\), exchanging the two multiplicities.
* Take \((\pi,\pi^2)\) or \((\pi^2,\pi)\). Even \(e\) changes with the graph fixed.
* Replacing the two occurrences of \(\pi\) in the first comparison by \(\pi^M\) makes the pairs agree through arbitrarily many prescribed initial jets. This last observation includes ramified reparametrization. It gives no lower bound on the complexity of a primitive arc.

Thus the endpoint algebra with a filtration obtained just from the graph cannot determine the missing coefficient. These examples are local. They do not assert the existence of either family in the quartic problem.

## 5. An intrinsic calculation on the moving predecessor

This calculation avoids choosing a weighted basis or knowing the moving pair. Complete at a point with parameter \(z\) along \(C\), and set \(R=k[[z,\pi]],\ P=\mathcal O_W^\wedge,\ U=\mathcal O_Y^\wedge\). The graph projection and flatness make \(P,U\) free of ranks \(n+1,n\) over \(R\). For a variable functional \(\lambda\in U^*\), form the polynomial
\[
 \Delta_U(\lambda)=\det(\lambda(u_i u_j))_{1\le i,j\le n}
\]
in a basis of \(U\). Let \(c\) be its common \(\pi\)-order and let \(E\) record the common zero orders of the coefficients of \((\pi^{-c}\Delta_U)_0\) along \(C\). Changes of basis preserve these orders. Then
\[
 \boxed{c=nh-e=d_n,\qquad
 E=nZ-H_0=\lim B(Y_\eta)+n(Z-A_0)=S_n.}                         \tag{3}
\]
In particular the divisor on the left is independent of the choice of local projection in this setting. Knowing the moving multiplication of \(Y\) to order \(c\) and \(Z\) suffices. For \(n>D_H\), \(E\) alone recovers \(Z,H_0\) by the ceiling formula.

**Proof by one determinant.** Let \(\epsilon,\rho:P\to R\) evaluate on the fixed and moving curves. Choose a perfect Frobenius functional \(\ell:P\to R\), possible for a finite flat complete intersection. Let \(s\) represent \(\rho\), so \(\ell(sa)=\rho(a)\). It generates \(L=\operatorname{Ann}(\ker\rho)\) and \(\ell(s)=1\). Write \(\delta=\rho(s)\) in this frame. The dual \(U^*\) identifies with \(\ker\rho\) by \(f\mapsto\lambda_f=\ell(f\,\cdot)\), since this is the orthogonal complement of \(Rs\).

In the basis of lifts of the \(u_i\) followed by \(s\), let \(B\) be the Gram matrix for \(\ell\). Compute the coefficient of \(t\) in the determinant of the pairing \(\ell((f+t)ab)\). Its last row and column at \(t=0\) vanish, so that coefficient is \(\ell(s^2)\Delta_U(\lambda_f)=\delta\Delta_U(\lambda_f)\). On the other hand the determinant equals \(\det B\) times the norm of \(f+t\). Over the fraction field the residual summand gives \(t\), and the length-\(n\) primary summand gives \((\epsilon(f)+t)^n\). Hence integrally
\[
 \delta\Delta_U(\lambda_f)=(\det B)\epsilon(f)^n.                 \tag{4}
\]
The coefficients of the linear form \(\epsilon|_{\ker\rho}\) generate exactly the graph intersection ideal, since the graph equations generate \(\ker\rho\) in \(P\). Their common vertical order is \(h\) and after division their common special divisor is \(Z\). Taking vertical and then horizontal orders gives (3), using R-0223 on the generic fiber. In fact after identifying \((U_0)^*\) with the normal ideal in \(P_0\) by the pairing, the leading linear form on \(f\) is minus the first displacement applied to its linear normal part. This follows by subtracting \(f|_D=0\) from \(f|_C\). Thus (4) also explains the same pure power in (1) for \(j=n\), up to frame. \(\square\)

**What survives of R-0223.** If \(Y_0\) is generically Gorenstein, \(c=0\) and \(E=B(Y_0)\). For \(q>r\) one has \(c=d_q+(n-q)h>0\). Indeed the endpoint has embedding dimension two generically, since a curvilinear endpoint forces \(r=n\). Duality identifies the generic socle of the predecessor with the dual of the maximal ideal modulo its square in the endpoint, so it has rank two. The unnormalized special determinant vanishes identically. The divided determinant depends on the deformation and does **not** define a canonical degree of \(Y_0\). In R-0217 only the torsion part of \(M[\pi]\) measures \(Z-A_0\) here. The whole module has positive rank. In the example \(1,x,y\) gives \(\Delta_U=-\pi\lambda(y)^3\).

Formula (3) extends the calculation across the rank jump. It recovers the same divisor as (1), with no extra independent inequality.

## 6. What actual homogeneous equations add

**Recovery at every finite order.** Write a subscript \([k]\) for reduction modulo \(\pi^{k+1}\). In the fixed embedding, for every \(k\ge0\) and every ambient degree \(l\le a+b-4\),
\[
 H^0(I_{Y_{[k]}}(l))=H^0(I_{W_{[k]}}(l)).                      \tag{5}
\]
Indeed the relative link sequence remains exact by flatness, and \(L_{[k]}(l)\) has a filtration by copies of \(T(l)\), of degree \(14-4(a+b)+4l<0\). Both sides are spaces over the truncated base. The Koszul resolution, using vanishing of intermediate cohomology of line bundles on projective three-space, identifies the right side with the degree-\(l\) part of the ideal generated by the two truncated forms.

Consequently the embedded predecessor through order \(d_q\) recovers the **entire** \(W_{[d_q]}\) from its degree-\(a,b\) kernels, and hence \(\mu_q\), even if \(c>d_q\). With \(v\) given this recovers \(H_0\). With no \(v\) supplied, order \(\max(d_q,h)\) suffices since the same kernels recover the linked graph by relative linkage, or by the trace of multiplication on \(P\), which is \(n\epsilon+\rho\). These are sufficient orders. The weights themselves can be found successively along a supplied family.

This is a finite-order consequence of the negative twist used in R-0217 and the [fixed predecessor theorem](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/penultimate_coordinate_sections.md). In particular a global pair cannot move as an embedded ideal at an order at which its embedded predecessor is still constant. The local control in §4 with \(\alpha=\pi^M,\ \beta=\pi,\ M\ge2\) does precisely that. Modulo \(\pi^M\), \(F=x^u\), \(s=x^{u-1}y^{w-1}\) modulo \(F\), and
\[
 G\equiv y^w+(w-1)\pi x^{u-1}y^{w-1}\pmod{(x^u,\pi^M)}.
\]
So \(J\) is constant to that precision, while \(W\) changes at first order. This rules out that behavior with a globally stationary predecessor in fixed coordinates. Constancy at one point, or after unrelated local changes of coordinates, is insufficient.

**A bound and a source test.** Let \(l_*\) be the first order at which the embedded global \(Y\) moves. It exists by (5) and the nonconstant graph. Then
\[
 h\ge l_*,\qquad
 qh-e=d_q\ \ge\ l_*\left\lfloor\frac{q-1}{r}\right\rfloor .     \tag{6}
\]
In fact \(W\) is constant modulo \(\pi^{l_*}\), hence so is its residual trace. For \(K=I\mathcal O_W\), \(K^{r+1}\subset\pi^{l_*}\mathcal O_W\). Since \(K\) is the kernel of restriction to the flat fixed curve, this inclusion improves to \(K^{r+1}\subset\pi^{l_*}K\). Iterating gives (6). This refines the order bookkeeping for a specified motion. It does not bound the degrees independently of the arc.

There is a direct homogeneous check of the leading tensor. Take homogeneous generators of the quartic ideal (the quadric and the cubics suffice), and let \(P\) range over all products of \(q\) of them. For each \(P\) of degree \(l\), solve simultaneously with the **same** \(F,G\), writing \(d=d_q\),
\[
 P= A_P F+B_P G+\pi^d R_P\pmod{\pi^{d+1}},
 \qquad \deg A_P=l-a,\quad \deg B_P=l-b,\quad \deg R_P=l .
\]
Negative degree spaces are zero. The solutions through order \(d-1\) exist by the Koszul argument, since \(P\) is zero on that truncation. Flatness makes the class of \(R_P|_{W_0}\) unique. It must lie in \(T(l)\) and equal the value of \(\mu_q\) on the product of the conormal symbols. These products generate the source as a sheaf. In particular when \(d=1\), writing \(P=A_0'F_0+B_0'G_0\), the required classes are
\[
 -[A_0'F_1+B_0'G_1]\ \in H^0(\mathcal O_{W_0}(l)).
\]
Thus all candidate values must lie in the image of one linear map on \(H^0(I_C(a))\oplus H^0(I_C(b))\). Higher steps give affine conditions after fixing the previous coefficients. For a prescribed predecessor, the equations must also vanish on its chosen lift, as in the [marked incidence and Artin-step calculation, §§4.2–4.3](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/marked_deformation_and_absorption.md). This is an explicit way to reject proposed jets. Passing the test is insufficient to integrate them. Compare also [weighted initials and actual sources](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/normal_boundary_weighted_initials.md).

**Scope of the gain.** The divisor inequalities alone already allow a formal tensor \(v^{\otimes q}/\delta_0\). Defining that quotient would prove no realizability statement. What one can check instead is its occurrence in multiplication calculated from a single bounded-degree pair or from the divided predecessor determinant. The latter checks the divisor at power \(n\). The finite-order restriction (5) is stronger than local freedom, but follows from existing linkage. I obtain no strict inequality for every candidate endpoint. The unrestricted comparison remains [R-0209](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/least_surface_socle_bound.md), \(s\ge14-4a-16m/a\) for a pure length-\(m\) structure with **least** equation degree \(a\), equality precisely for a homogeneous complete intersection. No incoming family is known to be forced by such equality. Even exclusion of every collision studied here would require a separate argument connecting arbitrary endpoints to this boundary.
