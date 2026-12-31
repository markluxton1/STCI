# Can the first surviving normal power come from two homogeneous equations?

29 December 2026 · Characteristic zero · Continuation of the weighted limiting attachment calculation

**Answer at one deformation order.** There is an exact extension test. After imposing local solvability, the remaining obstruction is dual to the failure of sections to lift from an intermediate thickening in one specified degree, modulo its point torsion. In a family of complete intersections on a line, this obstruction rejects a general pure power even though the tensor and its first trace are attainable together locally everywhere. The abstract test applies to the rational quartic. The example establishes strictness on a different support.

## 1. The question and the existing inputs

Use the [December 28 roadmap](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/unrestricted-roadmap.md), [R-0217](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/moving_predecessor_and_attachment.md) and [R-0221](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/limiting_attachment_and_top_multiplication.md). Let \(C\) be the smooth rational quartic, \(I=I_C\), and suppose
\[
 X=V(F_a,G_b),\qquad J=I_X,\qquad K=J:I=I_{Y_0},\qquad
 s=a+b-4,\qquad T=K/J=\omega_C(-s).
\]
Here \(X\) is a hypothetical proper pair with sole support \(C\), \(a,b\ge5\), \(ab=4m\). In this note \(J\) denotes the **pair** ideal. The special predecessor has ideal \(K\). Put \(r=\max\{i:I^i\mathcal O_X\ne0\}\) and take \(r<q\le m-1\), so \(I^q\subset J\).

In an incoming family, \(q\) is the nilpotence exponent of the generic predecessor, \(h\) the first order of the residual displacement \(v\), and \(e\) the vertical order of the normal determinant. The previous calculation gives \(d=qh-e>0\) and requires
\[
 \mu:I^q\to I^q/I^{q+1}=\operatorname{Sym}^q N^\vee
   \xrightarrow{v^{\otimes q}/\delta_0} T\hookrightarrow\mathcal O_X .
\]
Here \(\delta_0\in H^0(T^{-1})\) cuts the limiting full attachment and the division must be regular. This specifies the coefficient of order \(d\) of multiplication, after all earlier coefficients vanish. One must distinguish the first nonzero order for this power from the first order at which the pair moves.

The [marked deformation calculation, §§4.2–4.3](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/marked_deformation_and_absorption.md) gives the homogeneous lifting obstruction for a prescribed embedded motion. [The once-linked section calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/incoming_coordinate_sections.md) identifies the unique exceptional twist \(s-1\) of the quartic predecessor. For the global step below, [Stacks Project, Lemma 53.4.1(5)](https://stacks.math.columbia.edu/tag/0E31) gives functorial duality for coherent sheaves on a proper scheme of dimension at most one. On the complete intersection \(X\), \(\omega_X=\mathcal O_X(s)\). These results give the machinery. The question here prescribes just one multiplication coefficient, allowing all available homogeneous corrections.

## 2. The exact test at any order

Fix lower coefficient jets of two equations through \(C\) modulo \(\pi^d\), reducing to \(F,G\), on which \(I^q\) vanishes. Choose any reference lift through \(C\) modulo \(\pi^{d+1}\), for instance with zero new coefficients. Regularity on the special fiber gives flatness of the lifted intersection. Division by \(\pi^d\) on the image of \(I^q\), then identification of the last layer with \(\mathcal O_X\), defines a map \(u:I^q\to\mathcal O_X\). It need not land in \(T\). Put \(\theta=\mu-u\). For a stationary lower jet choose \(u=0\).

Use the three sheaves on \(X\)
\[
 B=J/JK,\qquad U=(I^q+JK)/JK\ \subset B,\qquad M=B/U .
\]
The following conditions are necessary and sufficient for a pair of homogeneous corrections through \(C\) realizing the specified coefficient.

1. \(\theta\) kills \(I^q\cap JK\), so it induces \(\bar\theta:U\to\mathcal O_X\).
2. The functional obtained by \(H^1(\bar\theta(s))\) followed by the trace \(H^1(\omega_X)\to k\) kills
\[
 \mathcal R=\ker[H^1(U(s))\longrightarrow H^1(B(s))].
 \tag{1}
\]

**Proof.** Subtract \(\pi^d(P,Q)\) from the reference equations. Locally write \(f\in I^q\) as \(AF+BG\) on the special ambient space, where in this sentence \(B\) is a coefficient. The change in the divided value is \(AP+BQ\bmod J\). Indeed the lower jet admits a representation modulo \(\pi^d\), whose reduction gives these multipliers up to a Koszul relation. The kernel of \(\mathcal O_X\to\mathcal O_C\) annihilates \(K/J\), and its double annihilator equals itself by linkage. Consequently
\[
 B\simeq\mathcal O_{Y_0}(-a)\oplus\mathcal O_{Y_0}(-b),\qquad
 \operatorname{Hom}_X(B,\mathcal O_X)
 =H^0((I/J)(a))\oplus H^0((I/J)(b)).
\]
The latter space consists precisely of restrictions of actual corrections, since \(H^1(J(l))=0\) for every \(l\) by Koszul. Thus the question is whether \(\bar\theta\) extends to \(B\). Functorial duality identifies restriction of Hom with the dual of the map in (1), proving both directions. A different reference changes the functional by one already extending to \(B\). \(\square\)

This test is for the coefficient itself. Requiring a prescribed predecessor lift, specified traces, or fixed residual equations may restrict the correction space further. Existence at one order does not imply an arc.

## 3. What the global obstruction measures

Set \(I_Z=JK+I^q\). This intermediate scheme lies between \(X\) and the scheme defined by \(JK\). It may have embedded points. Then
\[
 \boxed{\mathcal R\simeq H^1(\mathbf P^3,I_Z(s)).}                 \tag{2}
\]
The right hand side is the degree-\(s\) deficiency space of \(Z\). In particular, one should compute sections of this specific scheme rather than use only the predecessor's missing coordinate.

Indeed \(\mathcal R=H^0(M(s))/\operatorname{im}H^0(B(s))\). Here \(M=J/I_Z\) is the kernel of \(\mathcal O_Z\to\mathcal O_X\). Every section of \(\mathcal O_X(s)\) is ambient, so any section on \(Z\) can be reduced to one in \(M(s)\) by subtracting an ambient section. The ambient sections remaining in \(M(s)\) come from \(H^0(J(s))\). Their image is exactly the image from \(B(s)\), since the two needed twists on \(Y_0\) are \(b-4,a-4\), both different from \(s-1\), and sections there lift from \(X\). This proves (2). Equivalently \(H^1(JK(s))=0\) by the Koszul presentation with multipliers in \(K\).

For a general smooth support the same proof works when the restrictions of degree \(a,b\) ambient forms to the support are onto, by the once-link boundary formula. This includes the line below.

**Separate the point conditions.** Put \(\tau\subset M\) equal to the maximal finite-length subsheaf. On \(X\), local extension across \(U\subset B\) is equivalent to extension across the inverse image \(U'\) of \(\tau\). Indeed \(M/\tau\) is maximal Cohen–Macaulay wherever nonzero and has zero local \(\mathcal Ext^1(-,\mathcal O_X)\) by one-dimensional Gorenstein duality. Extension to \(U'\), if possible, is unique since \(\mathcal O_X\) is pure. Equivalently one tests the functional on the boundary of \(H^0(\tau(s))\) first, using duality for \(U\subset U'\). After that the remaining test is on
\[
 \mathcal R/\partial H^0(\tau(s))
  \simeq H^0((M/\tau)(s))/\operatorname{im} H^0(B(s)).
\]
This space parametrizes tests. A positive dimension alone excludes no prescribed tensor.

For the pure-power target one can make the pairing quite small. With a stationary lower jet, factor \(\mu\) through \(U\) when condition 1 holds. Its value on a boundary class is simply the image in \(H^1(T(s))=H^1(\omega_C)=k\), up to a fixed nonzero scalar. The trace on \(X\) restricts to the trace on \(C\) by duality for the quotient \(\mathcal O_X\to\mathcal O_C\). In particular the permitted scalar coefficients for a **fixed** direction form a linear subspace before enforcing the divisor condition. With prescribed moving lower jets the equations become affine.

## 4. A directional exclusion before computing sections

Let \(l\) be the first order of motion of the embedded pair, so \(J\mathcal O_W\subset\pi^l\mathcal O_W\) and the pair is constant modulo \(\pi^l\). Here \(J,K\) are extended as constant ambient ideals. Since the family contains the fixed curve, in fact \(J\mathcal O_W\subset\pi^l I\mathcal O_W\) by saturation. Put \(b_*=\lfloor d/l\rfloor\ge1\). Then
\[
 J^{b_*}K\mathcal O_W \subseteq
 \pi^{b_*l} I^{b_*}K\mathcal O_W
 \subseteq\pi^{b_*l}J\mathcal O_W
 \subseteq \pi^{(b_*+1)l}\mathcal O_W .
\]
The middle inclusion uses \(IK\subset J\). It follows that the generic direction \([v]\) annihilates the entire degree-\(q\) initial space of \(J^{b_*}K\), including cancellations. In symbols,
\[
 \boxed{\ q < \nu_v(J^{b_*}K)\ \le\
 b_*\nu_v(J)+\nu_v(K).\ }                                      \tag{3}
\]
Here \(\nu_v(L)\) is the least normal degree of an initial form of an element of \(L\) nonzero at \(v\), over \(k(C)\). If a lower-degree form survives, multiply it up to \(q\) by a linear normal coordinate nonzero on \(v\), contradicting the required nonzero evaluation. Multiplying minimizing forms gives the upper bound. For instance \(K\supset I^r\) by the socle property. When \(b_*=1\), every initial equation of \(J\) through degree \(\lfloor q/2\rfloor\) must vanish at \(v\), since \(J^2\subset JK\).

This gives a direction-dependent lower bound on the order at which the power can appear. It is local and conditional on the proposed motion. For a nonstationary lower jet it is the full product in (3), not automatically \(JK\), that annihilates the target. In §2 it is the **difference** from the reference that kills \(I^q\cap JK\).

## 5. A strict global failure on a line, in unbounded degrees

This control addresses whether (1) can impose a genuine condition after local extension. It also separates the tensor test from the trace. No rational-quartic example of an endpoint is assumed here.

Take \(L=(x=y=0)\subset\mathbf P^3_{x,y,z,t}\). For \(p\ge3,\ k\ge4\) take relatively prime binary forms \(A,B\) in \(z,t\) of degrees \(2k-2,k-1\), respectively. Use
\[
 F=x^p,\qquad G=y^{2k}-Bxy^k-Ax^2.
\]
This is a proper complete intersection supported on \(L\), with free transverse basis \(x^i y^j,\ i<p,\ j<2k\) on affine charts, by monicity. Give \(x,y\) weights \(k,1\), with base coefficients of weight zero. The socle generator \(S=x^{p-1}y^{2k-1}\) has weight \((p+1)k-1\). Write
\[
 \sum H_i u^i=(1-Bu-Au^2)^{-1},\quad
 \sum D_i u^i=(1-Bu-Au^2)^{-2},
\]
with negative subscripts zero. Set \(q=(p+1)k\). Then \(I_L^q=0\) in the endpoint and \(y^{q-1}=H_{p-1}S\ne0\) generically. The latter follows by reducing \(y^{(i+2)k-1}\) recursively and retaining the coefficient of \(x^iy^{2k-1}\). Nonvanishing follows from nonconstancy of \(A/B^2\). Thus \(r=q-1\), and \(q\le2kp-1\).

Let \(M_0=(p-1)(k-1)+1\). For a linear form \(L_1(z,t)\), take \(v=(0,L_1)\), \(\delta_0=L_1^{p+2k-2}\). Since \(T=\mathcal O_L(2-p-2k)\), the required map sends
\[
 y^q\longmapsto L_1^{M_0}S,\qquad x^i y^{q-i}\longmapsto0 \quad(i>0).
\]
This has the correct bundle degrees and attachment divisor. These are proposed data for a first jet, without a claim that \(q\) occurs on an integrated generic predecessor.

### What two homogeneous corrections can reach

Write the perturbed pair as \(F-\epsilon P,G-\epsilon Q\), \(\epsilon^2=0\). The exact identity
\[
 y^q=\Big(\sum_{i=0}^{p-1} H_i x^i y^{(p-1-i)k}\Big)G
       +(H_p y^k+A H_{p-1}x)F
\]
follows by the recurrence for \(H_i\). To contribute to \(S\), the correction \(P\) must have weight \(pk-1\) and \(Q\) weight \(2k-1\). No monomial of ordinary degree at most \(p\) has weight \(pk-1\) for \(k>2\). The only available terms of \(Q\) are
\[
 Q=P_1 y^{2k-1}+P_k x y^{k-1},\quad
 P_1\in k[z,t]_1,\quad P_k\in k[z,t]_k .
\]
Reducing the identity gives exactly the following space of attainable coefficients of \(S\)
\[
 \boxed{\ D_{p-1}k[z,t]_1+D_{p-2}k[z,t]_k\ \subseteq k[z,t]_{M_0}. \ } \tag{4}
\]
Indeed the two coefficients are the convolutions of the \(H_i\). These terms alone give the indicated pure direction, since with \(\epsilon\) of weight one, every mixed product has weight strictly above \(q\) and its divided value exceeds the top weight. Other weight terms cannot change the displayed coefficient.

The image has dimension at most \(k+3\), strictly less than \(M_0+1\) for all the displayed parameters. Pure powers span the latter space in characteristic zero. Thus a general \(L_1^{M_0}\) is excluded. In particular the dimension of the quotient of (1) by point contributions is at least \((p-1)(k-1)-k-1\), since every scalar form in this target is locally attainable as shown below. The trace alone can always be reached by \(P_1=L_1/p\), \(P_k=0\).

### Local solvability even with the trace prescribed

In local frames allow also \(P=R x^{p-2}y^{2k-1}\). The coefficient and first trace of \(y\) become
\[
 D_{p-1}P_1+D_{p-2}P_k+H_{p+1}R,\qquad
 pP_1+(2A+B^2)R.                                                \tag{5}
\]
The first follows by reducing the \(F\) multiplier. For the trace, compute the monic characteristic polynomial of \(y\) as the resultant in \(x\). With the \(R\) term the first equation factors as \(x^{p-2}(x^2-\epsilon R y^{2k-1})\). Multiplying the second equation at these roots gives
\(y^{2kp}-\epsilon[pP_1+(2A+B^2)R]y^{2kp-1}\).
The trace of \(x\) and of every normal product of weight greater than one vanishes to first order by grading.

The matrix in (5) has rank two everywhere. Where \(D_{p-2}\ne0\) use the first two columns. At its zeros \(A\ne0\), since \(D_i=(i+1)B^i\) when \(A=0\). Consecutive \(D_i\) have no common zero there by
\(iD_i=(i+1)BD_{i-1}+(i+2)AD_{i-2}\).
At \(D_{p-2}=0\) one has
\[
 2D_{p-1}=(p+1)H_{p-1},\quad
 pH_{p+1}-(2A+B^2)D_{p-1}=-A H_{p-1}\ne0 .
\]
Indeed \(2D_i-BD_{i-1}=(i+2)H_i\) and \(H_i=D_i-BD_{i-1}-AD_{i-2}\) give these identities by substitution. Hence the desired coefficient and trace have regular simultaneous solutions near every point. The graph \(x=0,\ y=\epsilon L_1\) is contained in these pairs. The trace prescribed here agrees with one moving point and fixed remaining cycle through this order.

### One endpoint, two answers

For \(p=3,\ B=z^{k-1},\ A=\tfrac32 t^{2k-2}\), formula (4) reads
\[
 (3t^{2k-2}+3z^{2k-2})\,k[z,t]_1
    +2z^{k-1}k[z,t]_k .
\]
For \(L_1=t\), the choices \(P_1=t/3,\ P_k=-Bt/2\) realize both \(t^{2k-1}\) and the prescribed trace. For \(L_1=t+z\), the monomial \(z^2t^{2k-3}\) in \((t+z)^{2k-1}\) cannot occur in this image, even with trace unconstrained. Both proposals are locally attainable everywhere with their first traces. Thus the second failure is genuinely global. By (1)–(2) it pairs nontrivially with a section class beyond the point torsion. The positive example asserts existence through first order only.

## 6. Assessment for the quartic

The exact test is a dual reformulation of the simultaneous homogeneous linear system. The useful deductions are the particular scheme \(Z\) that carries the obstruction, the directional cutoff (3), and the demonstration that local admissibility plus the first trace can miss a global obstruction on an actual complete intersection. I do not claim literature priority.

For the quartic, \(N=\mathcal O_{\mathbf P^1}(7)^2\). For a direction of degree \(\rho\) after saturation, the available scalar coefficient of the pure tensor has degree \(q(7-\rho)-4(a+b)+14\). The divisor formula already forces its zeros. The substantive unresolved step is to evaluate (1) on that coefficient, allowing the shifts from lower jets. There is no proof here that this evaluation must be nonzero on every quartic endpoint. The [R-0223 determinant](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/canonical_degree_and_attachment.md) measures the divisor and supplies no substitute for the section test. Conversely the section test alone cannot give an incoming family. Even a uniform rejection of all incoming families would still require a bridge to arbitrary STCI endpoints.
