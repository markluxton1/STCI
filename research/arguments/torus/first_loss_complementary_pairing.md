# Complementary equation spaces at the first coordinate loss

Use the [rank-jump setup](../normal-geometry/first_loss_rank_jump.md#setting-and-exact-tests).
In particular \(B=k[z,w]\), \(A=k[z,x,y,w]/(F_a,G_b)\), \(\sigma=a+b-4\),
\(e=\sigma+2\). All twists are ambient. Let \(Y_-\subset Y_+\subseteq X\)
be consecutive pure thickenings at the first failure of \(h=s^2t^2\)
to lift. Assume \(\mathcal E=\ker(\mathcal O_{Y_+}\to\mathcal O_{Y_-})\)
is killed by \(\mathcal I_C\), as for the saturated nilpotent-power
filtration by generic comparison and purity. Write \(I_\pm\) for their
ideals in \(X\), \(K_\pm=\operatorname{Ann}_A I_\pm\) for the homogeneous
annihilator ideals (using their saturated graded representatives), and
\(\mathcal K_\pm\) for the associated sheaves. Their equations vanish on
the complementary residual curves \(X:Y_\pm\).

## Residue class and divisibility

The disjoint projection is finite, and the actual CI algebra is graded
free over \(B\). The ordered relative residue \(\lambda:A\to B\) has
degree \(-e\), perfect product pairing, and
\(\lambda(Jg)=\operatorname{Tr}(g)\), \(J=F_xG_y-F_yG_x\).
These are the finite CI duality and Jacobian trace (Scheja--Storch,
[explicit relative duality, Theorem 3.4](https://sites.math.duke.edu/~kgw/papers/stacksproject.pdf),
[Stacks 49.15](https://stacks.math.columbia.edu/tag/0DWM);
see [existing graded conventions](self_linkage_spectral_pairing.md)).
For the singleton, perfection defines the unique \(R\in A_{e-1}\) by
\[
 \lambda(Rg)=m\,[h]\,(g|_C)=\operatorname{Tr}((y/x)g)/(4w),
 \qquad 4wxR=yJ .
\]
Indeed the section ring of \(C\) is free on \(1,x,h,y\); the four
longitudinal conjugates give the coefficient formula since
\((y/x)h=w\). Thus the generic rational expression is polynomial.
Every class of the nilradical and all its multiples pair to zero
with \(R\), so \(R\) is in its annihilator.

For a pure intermediate \(Y\), let \(K_Y=\operatorname{Ann}_A I_{Y/X}\).
The section hull \(S_Y=\Gamma_*\mathcal O_Y\) is graded free over \(B\).
As \(A/I_{Y/X}\) embeds in it with finite-length cokernel, dualizing
over the regular two-dimensional \(B\) ignores that cokernel
(\(\operatorname{Hom},\operatorname{Ext}^1\) vanish).
Perfection identifies \(K_Y\) with the shifted \(B\)-dual of \(S_Y\):
degree \(e-j\) corresponds to functionals of degree \(-j\).
A degree \(-1\) functional on a graded free module lies in \((z,w)\)
times its dual exactly when it kills the degree-one piece, by a
homogeneous basis. Thus
\[
 R\in z(K_Y)_\sigma+w(K_Y)_\sigma
 \iff h\text{ does not lift to }Y .
\]
This detects the first loss by the **prescribed** Jacobian-derived
combination, not by arbitrary residue values. Write \(R=zU+wV\)
at \(Y_+\), with \(U,V\in(K_+)_\sigma\).
Using \(x^2=zh,y^2=wh,xy=zw\) on \(C\) and comparing coefficients gives
\[
 \begin{array}{c|ccc}
 \lambda(\text{row}\cdot\text{column})&x^2&xy&y^2\\\hline
 U&m&0&0\\
 V&0&0&m
 \end{array}
\]
and the existing [annihilator determinant pairing](higher_nilpotent_marked_pairing.md)
with \(T=wx^2-zy^2\), \(RT=0\), gives residue \(2m\) on
\(Ux^2+Vy^2\).

## The leading section and its five quartic multiples

Dualizing the short exact sequence of the adjacent pure curves on the
Gorenstein \(X\) identifies
\[
 (\mathcal K_+/\mathcal K_-)(\sigma)
 =\mathcal Hom_C(\mathcal E,\omega_C).
\]
Here \(\mathcal E\) is torsion-free on smooth \(C\), hence locally free;
the sheaf Ext term vanishes by CM duality. The leading sections
\(\alpha,\beta\) of \(U,V\) satisfy \(z\alpha+w\beta=0\), since
\(R\in K_-\). The basepoint-free pencil gives
\(\alpha=w\eta,\beta=-z\eta\), with
\(\eta\in H^0(C,\mathcal E^\vee\otimes\omega_C(-1))\).

For any lift \(u\) of \(h\) on \(Y_-\), let \(\xi=\partial u\).
Under finite duality put \(p=\lambda(U\,\cdot),r=\lambda(V\,\cdot)\),
maps on the pushed-forward section sheaf to \(\mathcal O_{\mathbf P^1}(-2)\),
and \(\phi=zp+wr\). On local lifts \(u_z,u_w\) of \(u\), \(\phi\)
has value \(m\) since it factors through \(C\). Hence
\[
 \eta(u_z-u_w)=\frac{m}{zw}-\frac{r(u_z)}{z}-\frac{p(u_w)}w
\]
on the base overlap under finite duality; the last terms extend on the
respective charts. With \([1/(zw)]\) as the residue unit this gives
\(\langle\eta,\xi\rangle=m\) (common Čech sign). In particular both
leading sections are independent; for \(\mathcal E=\mathcal O_{\mathbf P^1}(-n)\),
\(\eta\) has binary degree \(n-6\), so \(n\ge6\), and its zero divisor
is the common divisor of the two leading sections (the pencil is
basepoint free).
The original quadratic product identity on \(Y_-\), with
\(A_0=x^2-zu,B_0=y^2-wu,C_0=u^2-zw\), is
\(zw(C_0+2q)+u(wA_0+zB_0)+A_0B_0-q^2=0\).
The boundary on these four vanishing sections is
\((-z\xi,-w\xi,2h\xi,0)\); products of nilpotent sections lift canonically
because \(\mathcal I_C\mathcal E=0\). The resulting relation cancels
identically, so ordinary product linearization gives no extra condition.
Ordinary trace kills nilpotents; on a translated cycle the trace of
\((xy/zw)^2\) is \(4\sum_i n_iq_i^2\).

Let \(L_j\) be the image of ambient degree-\(j\) forms vanishing on
\(X:Y_+\) in \(H^0((\mathcal K_+/\mathcal K_-)(j))\).
Duality of the adjacent extension makes \(L_{\sigma-1}\) annihilate
the boundary of \(u\). Therefore
\[
 \boxed{\eta\notin L_{\sigma-1},\qquad
 H^0(C,\mathcal O_C(1))\eta\subset L_\sigma.}
\]
For the second inclusion let \(\mathcal L=\operatorname{Ann}_{\mathcal O_X}
\mathcal I_{C/X}=\omega_C(-\sigma)\). Modulo \(\mathcal L\),
\(R\) vanishes and the sections \(U/w=-V/z\) glue to
\(\theta\in H^0((\mathcal K_+/\mathcal L)(\sigma-1))\).
The quotient is a module on \(Y_-\) since \(I_-\mathcal I_{C/X}\subset I_+\).
Thus \(\theta\) can multiply by every section on \(Y_-\) lifting
an ambient linear form or \(h\). Every product lifts to
\(H^0(\mathcal K_+(\sigma))\): the possible obstruction lies in the
kernel of \(H^1(\omega_C)\to H^1(\omega_{Y_+})\), which is zero by
duality and restriction onto the constants. By the Koszul sequence all
sections on \(X\) in that twist are ambient. Taking the leading sections
gives the asserted five-dimensional space of quartic multiples, including
\(h\eta\). This is a condition on actual complementary equation spaces.

## Several translates: separate the period from length

Suppose instead the entire CI cycle is \(\sum n_i[C_i]\) with
\(C_i=[s^4:s^3t:u_i st^3:v_i t^4]\), \(u_iv_i\ne0\),
distinct, \(q_i=u_i/v_i,c_i=u_i^2/v_i,h_i=s^2t^2\).
Let \(D=X_{\rm red}\), \(m=\sum n_i\), \(M_1=\sum n_iq_i\).
The same identity \(4wxR_1=yJ\) is polynomial: its functional
is \(\sum n_iq_i[h_i]\). The unweighted functional
\(\sum n_i[h_i]\) defines \(R_0\); both annihilate the ideal of \(D\).
Using \(x^2=zh_i,y^2=c_iwh_i,xy=q_i zw\) componentwise gives
\[
 4x^2R_0=zJ,\qquad zwR_1=xyR_0.
\]
No common fifth section is needed to define these classes.
In a linear section on \(D\), the constant coefficients of \(z,x,h_i\)
agree at \(z=1\) by comparing jets in \(x\) (the other coordinates
start in orders three and four). At \(w=1\) the coefficients of
\(w,y\) and the coefficients of \(h_i\) divided by \(c_i\) agree,
by the same comparison in \(y/w\). Regular germs have local ambient
lifts. If the \(c_i\) differ, all fifth coefficients vanish, so both
classes are divisible already on \(D\). If \(c_i=c\) is common,
\(h=x^2/z=y^2/(cw)\) glues on the reduced support. Then for a pure
intermediate containing \(D\), divisibility of \(R_1\) corresponds
exactly to \(M_1=0\) or failure of \(h\) to lift; divisibility of
\(R_0\) corresponds to failure alone. With a layer killed by
\(\mathcal I_D\), the weighted table has last column \(y^2/c\) and scalar \(M_1\) in
place of \(m\); the preceding pairing uses
\(\mathcal Hom_D(\mathcal E,\omega_D)\) instead of a vector bundle.

At the common-section jump write \(R_0=zS_w-wS_z\) through the
complementary ideal. The coefficient formulas give \(xR_0\in zA\)
and \(yR_0\in wA\) by perfection. Freeness over \(B\) and reduction
modulo each base variable give \(S_x=xS_z/z,S_y=yS_w/w\) in \(A\);
they annihilate \(I_+\) by regular cancellation. Thus in the actual algebra
\[
 zS_x=xS_z,\quad wS_y=yS_w,\quad
 zS_w-wS_z=R_0,\quad xS_y-yS_x=R_1.
\]
The last identity follows after multiplying by \(zw\) and cancelling;
conversely the cross relations and last identity give the first
difference by regular cancellation of \(xy\).
All four leading sections are proportional to the coordinates times
one section pairing to \(m\) (up to a common sign); regularity of the
coordinates on the pure support suffices for cancellation. This system
cannot occur through the earlier complementary ideal: \(R_0\) is not
divisible there. Since the earlier degree-one functional reads the
common fifth coefficient, in the earlier quotient \(K_-/(z,w)K_-\)
the classes are proportional by \(M_1/m\), with the unweighted class
nonzero. The [spectral Jacobian identity](spectral_jacobian_first_jet_bridge.md)
also gives \(x^2 R_1=z J_{zw}/2\), hence \(\lambda(x^2 R_1)=zM_1\).
Only the weighted class can vanish before the jump, precisely when the
[marked spectral cusp period](spectral_cusp_pole_and_addition.md) is zero. A branchwise layer
alone cannot determine the period: the (8,20) pair \(F^2,G^4\)
from [R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
and the pair \((x^4-z^3w)^2,(y^4-zw^3)^5\) both contain the [ordinary double neighborhood](../normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension) of \(C_+\), but the total periods are eight and
zero, respectively.

## Scope and provenance

Original version-0 Library source `STCI-jump-pairing.tex`, pages 1--7.
This detects loss of a shared fifth section and constrains the actual
leading equation module, with no generic curvilinearity required.
It does not supply independent vanishing of the spectral period or
exclude a singleton CI.

The [grouped residue lift](grouped_residue_balanced_factors.md) extends the class and alternating-product comparison linearly to partial multiplicity vectors, with a separate fifth coordinate for each chosen group. These group quotients do not give a general balanced-subcycle existence statement.
