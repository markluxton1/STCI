# Opposite intrinsic limits with a common non-ACM curve

A proper homogeneous complete intersection with an entire translated-quartic cycle can have two distinct full intrinsic limits with the same non-ACM pure curve. The two limits distribute their zero-dimensional corrections differently between the endpoints. A selected component gives a nonstandard-parity Rao-head class in both pure hulls. The intrinsic action fixes the entire Chow cycle, and this family has \(M_1=0\).

## The actual curves and their two limits

Work over an algebraically closed field of characteristic zero. In \(S=k[z,x,y,w]\), with intrinsic weights \((0,1,3,4)\), write
\[
F=x^4-z^3w,\qquad G=y^4-zw^3,\qquad
C_\zeta=[s^4:s^3t:\zeta st^3:t^4],\quad \zeta^4=1.
\]
The forms meet transversely at the generic points of the four quartics, which exhaust the degree of the reduced CI \((F,G)\). Their homogeneous Chow marks are \([1:\zeta:1]\) and their spectral marks are \([\zeta:1]\). Write \(p_0=[1:0:0:0]\) and \(p_\infty=[0:0:0:1]\).

Select a nonempty proper union \(D\) of \(r\) components. Put
\[
Q_D=\prod_{C_\zeta\subset D}(xy-\zeta zw),\qquad
n\ge r+4,\qquad L=4n-4-2r,\qquad f=F^n,\qquad N=2n.
\]
Set \(a_-=z^{L-1}x,\ a_+=w^{L-1}y,\ H_\pm=a_\pm Q_D\). The source
\[
J_D=(f+(H_-+H_+)G,\ G^2)
\]
is a proper \((4n,8)\) CI. Reducing modulo \(G\) gives \(f\), so repeated Cartier intersection gives cycle \(N\sum_{\zeta^4=1}[C_\zeta]\). The marks sum to zero. The weights of \(H_-G,f,H_+G\) are respectively \(13+4r,4n,16n-5-4r\), in strictly increasing order.

At the lower and upper weight limits use respectively \(h=H_-\) and \(h=H_+\). After dividing out common powers, the family in either direction takes the form
\[
J(\tau)=(G^2,\tau^e f+H(\tau)G),\qquad
e>0,\qquad H(\tau)\equiv h\bmod \tau^{e+1}.
\]
The last congruence follows because the term of weight \(4n\) is strictly between the two extremes. The full initial ideal is the specialization of \(J(\tau):\tau^\infty\) at \(\tau=0\). It is
\[
I_h=(G^2,fG,hG)+f((G,f):h). \tag{1}
\]
To prove this, \(fG\) belongs to the saturated family by multiplying the second equation by \(G\). Put \(A=S/(G)\). Given \(b\) in the saturation, write \(\tau^k b=B(\tau)(\tau^e f+H(\tau)G)\bmod G^2\) with \(k\ge e\). Reduction modulo \(G\) gives \(b=fa+Gd\), since \(\tau\) is regular modulo \((f)\) in \(A[\tau]\). Cancellation of \(f\) modulo \(G\) gives \(B=\tau^{k-e}a+GC\). Comparing the expressions modulo \(G^2\) then gives \(\tau^e d-H(\tau)a\in(f)\) in \(A[\tau]\). Its coefficients of \(\tau^0\) and \(\tau^e\) give \(a(0)\in(G,f):h\) and \(d(0)\in(G,f,h)\). Conversely, if \(a\in(G,f):h\), the polynomial \(fa+\tau^{-e}a(H(\tau)-h)G\) specializes to \(fa\). Its product with \(\tau^e\) equals \(a(\tau^e f+H(\tau)G)-ahG\), which belongs to the saturation since \(ah\in(G,f)\). The other generators in (1) come from \(G^2,fG\) and the specialization of \(\tau^e f+H(\tau)G\).

## The common curve and the corrections at the endpoints

The form \(Q_D\) vanishes to first order on each selected component of \(G=0\) and is a generic unit on each other component. Each \(a_\pm\) is a unit at all four generic points. Thus the ideal on a selected branch, in the generic normal parameters \(F,G\), is \((G^2,FG,F^{N-1})\). Off \(D\) it is \((G,F^N)\). Contracting these generic primary ideals gives the common pure curve \(Y_D\).

The exact sequences are graded over \(S\). To see the residual curve in the full limit, let \(K=(f):_A h=(f):_A Q_D\), where the second equality uses regularity of \(a_\pm\) on \(A/(f)\). Then \(I_h+(G)\) reduces to \(fK\) in \(A\). The module \(A/K\) embeds in the pure ring \(A/(f)\) by multiplication by \(h\), and
\[
0\longrightarrow (A/K)(-4n)\xrightarrow{\cdot f}A/fK
\longrightarrow A/(f)\longrightarrow0
\]
shows that \(A/fK\) is pure as well. Its generic orders are \(N-1\) on \(D\) and \(N\) elsewhere, so it is the ring \(E_{V_D}=S/I_{V_D}\) of the residual to \(D\) in \(W=(G,F^N)\).

In (1), a term from \(f((G,f):h)\) divisible by \(G\) is already in \((fG)\), since \(f\) is regular modulo \(G\). This gives \(I_h:G=(G,f,h)\), hence
\[
0\longrightarrow S/(G,f,h)(-4)\xrightarrow{\cdot G}S/I_h
\longrightarrow E_{V_D}\longrightarrow0. \tag{2}
\]
The left module has reduced generic support \(D\). Its generically zero submodule \(I_D/(G,f,h)(-4)\) identifies with \(I_{Y_D}/I_h\), since the right module is pure. This describes the graded correction, whose sheafification is supported at the endpoints. On removing it, (2) gives
\[
0\longrightarrow E_D(-4)\xrightarrow{\cdot G}E_{Y_D}
\longrightarrow E_{V_D}\longrightarrow0. \tag{3}
\]

To measure the redistribution, put \(T_Q=I_D/(G,f,Q_D)\). Multiplication by \(Q_D\) identifies the kernel of \(I_D/(G,f,a_\pm Q_D)\twoheadrightarrow T_Q\) with \((A/(K,a_\pm))(-2r)\). Both modules have sheaf support at the endpoints. The curve \(A/K\) has generic multiplicities \(n-1\) on \(D\) and \(n\) elsewhere, summing to \(4n-r\). Along each branch \(a_-,a_+\) have orders \(1,4L-1\) at \(p_0\) and the reverse at \(p_\infty\). Cartier intersection on \(A/K\) adds those orders times \(4n-r\) to the respective baseline lengths of \(T_Q\). Thus the full \(H_+\) limit adds \((4L-2)(4n-r)\) to the \(p_0\) length of the full \(H_-\) limit and subtracts the same amount at \(p_\infty\).

At \(p_\infty\), the chart \(w=1\) of \(G=0\) has \(z=y^4\), with \(Q_D=y^rP_D\) and \(P_D=\prod_{C_\zeta\subset D}(x-\zeta y^3)\). Here \(I_D/(G)=(P_D)\), so the local quotient for \(T_Q\) is \(k[[x,y]]/(F^n/P_D,y^r)\), of length \(r(4n-r)\). For the total, \(A/K\) is the residual ring to \(D\) in \(W_n=(G,F^n)\). Writing \(P_X(d)\) for Hilbert polynomials and \(V_n\) for that residual curve, multiplication by \(Q_D\) gives
\[
P_{T_Q}(d)=P_{W_n}(d)-P_{V_n}(d-2r)-P_D(d)
           =16nr-8r^2-2\chi(\mathcal O_D).
\]
Indeed liaison gives \(P_{W_n}-P_{V_n}=P_{\omega_D(-4n)}\), and \(V_n\) has degree \(16n-4r\). At each endpoint the \(r\) branches lie on a smooth surface, \(F=0\) at \(p_0\) and \(G=0\) at \(p_\infty\), with pairwise intersection length three. Their total normalization discrepancy is \(6\binom r2\), so \(\chi(\mathcal O_D)=r(4-3r)\). The baseline lengths at \(p_0,p_\infty\) are thus \(r(12n-r-8),r(4n-r)\), respectively.

The pure sequence (3) holds for the prescribed generic ideals for any \(N\ge2\). Use \((G^2,FG,Q_DG)+F((G,F^{N-1}):Q_D)\) in place of (1). The quotient modulo \(G\) is pure by the same argument with \(F((F^{N-1}):_A Q_D)\). The colon by \(G\) is \((G,F,Q_D)\) with pure hull \(D\). This gives (3) for the abstract hull, including odd \(N\). The actual two-sided degenerations above use \(N=2n\).

## Linked Rao modules and fixed-Chow variation

Define \(\mathcal R(X)=H^1_*(\mathcal I_X)=H^1_{\mathfrak m}(E_X)\) with \(E_X=S/I_X\). Hartshorne–Schenzel duality for the \((4,4N)\) link gives \(\mathcal R(V_D)=\mathcal R(D)^\vee(-4N)\), where \((M^\vee)_d=(M_{-d})^*\) and \(M(t)_d=M_{d+t}\). In (3) the only possible connecting map out of \(\mathcal R(V_D)\) lands in \(H^2_{\mathfrak m}(E_D)(-4)\), which vanishes in all sufficiently high degrees. For large \(N\) the Rao modules also have separated degree supports with a gap, so the graded extension splits:
\[
\mathcal R(Y_D)\simeq\mathcal R(D)(-4)\oplus\mathcal R(D)^\vee(-4N).
\]
The liaison input is described in Migliore–Nagel, [*Liaison and Related Topics*](https://arxiv.org/abs/math/0205161).

For the singleton \(D=C_\zeta\), \(\mathcal R(D)=k(-1)\), the missing degree-one section being \(s^2t^2\). The connecting map vanishes by \(H^1(C_\zeta,\mathcal O_{C_\zeta}(4N-5))=0\) and the two degrees have a gap for every \(N\ge2\). Thus the two summands are in degrees \(5\) and \(4N-1\). The section \(G s^2t^2\) representing the first class has even intrinsic sign in odd degree five and survives in the Rao head. This verifies the [nonstandard parity class](chow_section_parity_defect.md) in both pure limits of the actual two-sided source.

For example, \(D=C_1,n=5\) gives the type \((20,8)\), cycle \(10\sum[C_\zeta]\) and Rao degrees \(5,39\). In the order \((p_0,p_\infty)\), the correction lengths are \((70,1064)\) at the lower weight limit and \((1096,38)\) at the upper weight limit. Taking \(D=\varnothing\) with \(n=5\) gives the same type and cycle but the ACM hull \((G,F^{10})\) in both directions. Interpolating the degree-sixteen coefficient of \(G\) in the first equation preserves the actual type and entire Chow cycle, since reduction modulo \(G\) remains \(F^5\). The one-sided type \((8,8)\) control \((F^2+zx(xy-zw)G,G^2)\) fits (1) in the upper weight direction with \(h=zx(xy-zw)\). Its hull has Rao degrees \(5,15\), while the lower weight direction gives \((F^2,G^2)\). Compare the other [full-limit examples](quartic_hilbert_chow_limits.md) and [sign-breaking sources](sign_source_controls.md).

## Independent selections and finite source jets

The weight calculation depends on the two extreme terms separately.
Choose \(D_-\) and \(D_+\) independently, allowing the empty block, and
take \(n\) large enough to bracket \(4n\) in both directions. Formula (1)
gives \(Y_{D_-}\) and \(Y_{D_+}\) at the two ends, with
\(Y_{\varnothing}=V(G,F^N)\). The actual degree and cycle are independent
of the two selections.

The same construction gives a finite-jet comparison as the degree grows.
For a fixed jet order \(j\), take \(k>j\) and replace the monomial factors
by \(z^{L-k}x^k\) and \(w^{L-k}y^k\), using \(L=4n-4-2r\) for each
selected block. For sufficiently large \(n\), \(L-k>j\) and the extreme
weights \(k+4r+12\) and \(16n-4-k-4r\) still bracket \(4n\).
Each monomial factor is a unit at the generic points of the four branches.
At either endpoint it vanishes to order greater than \(j\) in ambient
coordinates, and along \(V(z,w)\) it belongs to \((z,w)^{j+1}\).
Compare the empty and singleton choices at the same such \(n\). Both
actual sources agree with \((F^n,G^2)\) modulo the corresponding ideal
powers, and have the same type and Chow cycle. Their opposite pure hulls
are ACM for the empty choice and non-ACM for the singleton. Fixed-order
jets at these three loci therefore fail to determine the intrinsic pure
hull uniformly in degree, even for entire translated support.

## What the link determines

Equation (3) places the low-degree defect on \(D\) and its shifted dual on \(V_D\). The cycle relation \([Y_D]=[D]+[V_D]=[W]\) gives \(M_1(D)+M_1(V_D)=0\), since \(W\) is an invariant complete intersection covered by the [ACM parity theorem](chow_acm_parity_vanishing.md). The directly linked moments oppose each other here because their sum is the containing cycle's moment.

For any actual CI \(W\) with entire translated cycle linking \(D,V\), the linkage sequence has first term \(\mathcal Hom_W(\mathcal O_D,\mathcal O_W)\). Over the generic field of the projection, the Frobenius pairing identifies that term with the dual of the generic algebra of \(D\). The coordinate operators become transposes, preserving \(\operatorname{Tr}(dX\wedge dY)\). In a basis adapted to the linkage sequence the matrices are block triangular, so the [basis-independent trace](residue_cycle_and_scheme.md) adds over the embedded submodule and quotient. All smooth single translates have Rao module \(k(-1)\) with the same intrinsic missing-section weight, while the spectral mark and moment vary. A vanishing argument for an arbitrary actual source still needs a constraint on its marked multiplication, its full degeneration, or its realization incidence. See the [strategic comparison](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment).
