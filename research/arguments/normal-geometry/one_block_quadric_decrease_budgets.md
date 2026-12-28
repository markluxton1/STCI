# Can one pair of equations produce all the decreases?

The [occupied-quadric length identity](../torus/occupied_quadric_residual_layers.md)
treats arbitrary block types. In the one-block singleton case, the
same normal tangency appears in every residual loss. Additional losses
at a point share the common vanishing divisor of the first normal rows;
they cannot be prescribed independently.

## 1. Scope and inputs

Let \(Y=V(F_a,G_b)\) be a proper homogeneous complete intersection in \(\mathbf P^3\) over an algebraically closed field of characteristic zero. First suppose its entire cycle is \(mC\) for the rational quartic \([s^4:s^3t:st^3:t^4]\), and multiplication by the equation \(\kappa\) of its smooth quadric \(Q\) has one generic Jordan block. Thus \(ab=4m\), and generically \(\kappa\) generates the algebra with relation \(\kappa^m=0\). Sole support by itself would not imply this. Take \(m\ge2\). The [scheme linkage comparison](../torus/occupied_quadric_residual_linkage.md) treats arbitrary block lengths separately.

* [Bănică–Forster, §3](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf) describe the line bundles and multiplication divisors of a quasiprimitive curve. [Manolache, §2, theorem and Remark 2](https://imar.ro/journals/Revue_Mathematique/pdfs/2023/1-2/10.pdf) give perfect complementary multiplication for Gorenstein multiple structures of free type on smooth support. In the quasiprimitive case the canonical filtrations agree. Here the layers are torsion-free of rank one on a smooth curve and \(Y\) is Gorenstein.
* The [saturated filtration calculation, CF1–CF2](curvilinear_genus_and_defects.md) identifies the total punctual contribution of the quadric cut. The [symbolic multiplication criterion, IX2](../carriers/symbolic_flag_cartier_index.md) detects the local Cartier index from the steps attaining the maximum. The [sextic calculation](../carriers/sextic_residual_two_cuts.md) treats the first two cuts in detail.
* [Ellia](https://arxiv.org/abs/1409.3801) treats everywhere primitive complete intersections. The [fixed-curve quartic carrier exclusion](../../results/quartic_carrier_exclusion.md) supplies the corresponding degree bound here.

The gap here is how successive residuals of the same pair constrain one another, including where neither surface is smooth. The following conditions and two-mark comparison leave sole-support existence open in arbitrary degrees.

## 2. The common contribution

Write \(C=(s=0)\) on \(Q\), now using \(s\) for its defining section of bidegree \((1,3)\). Write \(F|_Q=sf\) and \(G|_Q=sg\). One block gives exactly one common divisorial copy of \(C\). Hence \(W_0=V_Q(f,g)\) is a finite complete intersection supported on \(C\), of length
\[
L=(a-1,a-3)\cdot(b-1,b-3)=8m+6-4(a+b).
\]
For \(0\le j<m\) the image of \((\mathcal I_Y:\kappa^j)\) on \(Q\) is \(s\mathcal I_{W_j}\). Define divisors on \(C\) by
\[
Z_i=\sum_p(\ell_p W_{i-1}-\ell_p W_i)[p],\qquad 1\le i<m .
\]

In \(\mathcal O_Y\) let \(V_i\) be the saturation of \((\kappa^i)\), removing finite torsion from the quotient. Thus \(V_0=\mathcal O_Y\), \(V_1=\mathcal I_{C/Y}\) and \(V_m=0\). Put \(E_i=V_i/V_{i+1}\). These are the saturated layers of the nilradical by comparison at the generic point. Define
\[
\Theta=\operatorname{div}\big(\mathcal O_C(-2)\xrightarrow{\kappa}E_1\big),
\qquad D_i=\operatorname{div}(E_1^{\otimes i}\longrightarrow E_i),\qquad D_0=D_1=0 .
\]
Here \((-2)\) is an ambient twist. Put \(\delta_i=D_i-D_{i-1}\) for \(1\le i<m\). These divisors are effective by multiplication by \(E_1\). The [perfect complementary saturated pairings](curvilinear_genus_and_defects.md#2-direct-proof-of-the-saturated-duality-and-effective-defects) give \(D_i+D_{m-1-i}=D_{m-1}\), hence \(\delta_i=\delta_{m-i}\).

**Individual decreases.** With \([W_0]\) denoting the divisor of local lengths,
\[
\boxed{Z_i=\Theta+\delta_i=Z_{m-i}},\qquad
W_{m-1}=\varnothing,\qquad [W_0]=(m-1)\Theta+D_{m-1}. \tag{1}
\]
Indeed, trivialize locally and put \(M=\mathcal O_{Y,p}\). Purity gives \(\operatorname{Ann}_M\kappa^j=V_{m-j}\) since this holds generically. Its image in \(M/\kappa M\) is \(s\mathcal I_{W_j}/s\mathcal I_{W_0}\). For \(j=m-1\) it gives all the torsion \(V_1/\kappa M\), proving the endpoint assertion. At step \(i\), use \(V_{m-i}\cap\kappa M=\kappa V_{m-i-1}\) to obtain
\[
\frac{s\mathcal I_{W_i}}{s\mathcal I_{W_{i-1}}}
\simeq \frac{V_{m-i}}{V_{m-i+1}+\kappa V_{m-i-1}}
=\operatorname{coker}(E_{m-i-1}\xrightarrow{\kappa} E_{m-i}).
\]
The length is the order of \(\Theta+\delta_{m-i}\). This also identifies the local quotient as a cyclic module on the indicated divisor.

The [conormal splitting](../../results/quartic_conormal_characteristic_jump.md) gives \(\mathcal O_{\mathbf P^1}(-7)^2\twoheadrightarrow E_1\). Since \(\mathcal O_C(-2)=\mathcal O_{\mathbf P^1}(-8)\),
\[
1\le \deg\Theta\le \left\lfloor\frac{8m+6-4(a+b)}{m-1}\right\rfloor .
\]
Thus strictness throughout already follows from one nonempty divisor. On a smooth local defining surface with \(C=(v=0)\), the mate cuts \(v^m\) up to a unit and \(\kappa=vu\). Each colon replaces \(v^m\) by \(v^{m-j}\). The same zero of \(u|_C\) contributes every time.

If all drops have the same degree, \(\delta_1=0\) and effectivity force every \(\delta_i=0\). This is the everywhere primitive situation by §3. With \(l=8-\deg\Theta\), the numerical equality becomes
\[
(m-1)l=4(a+b)-14,\qquad
(la-16)(lb-16)=4(l^2-14l+64).
\]
For \(a,b\ge5\), \(1\le l\le7\). The right side never vanishes, so this mechanism alone allows only finitely many degree pairs.
The [shared-singularity theorem](../../results/shared_singularity.md)
excludes equal drops for an actual sole-support CI on this quartic
in characteristic zero. Therefore at least one extra loss occurs.

## 3. Why consecutive extra losses compete

Let \(B\) be the common zero divisor on \(C\) of the two first normal rows of \(F,G\). They take values, after their respective twists, in the line \(\ker(N^*_{C/\mathbf P^3}\to E_1)\). Write \(E=W_0\cap C\) as a divisor. Then
\[
E=\Theta+B.
\]
In local coordinates \((s,\kappa)\) normal to \(C\), let their images in \(E_1\) be \((u,v)\) in a frame. They generate the unit ideal. Both rows are multiples of \((v,-u)\), so the gcd of their \(s\)-coefficients \(f|_C,g|_C\) has divisor \(\operatorname{div}(v)+B\).

At a point \(p\) abbreviate \(b_p=B(p)\), \(d_i=D_i(p)\) and \(\epsilon_i=\delta_i(p)\). The following bounds include nonreduced \(B\) and points of \(\Theta\cap B\).

\[
\boxed{\epsilon_i+\epsilon_{i+1}\le b_p,\qquad
 b_p\le d_{m-1}\le(\lfloor m/2\rfloor-1)b_p.} \tag{2}
\]

More precisely, if \(d_{m-1}>0\) and \(r=\min\{i:d_i>0\}\), any \(r\) consecutive \(\epsilon_i\) have sum at most \(b_p\), and
\[
d_{m-1}\le(\lfloor m/r\rfloor-1)b_p. \tag{3}
\]
Here \(r\) is the first failed multiplication, which need not be a local Cartier index.

**Proof.** Work in the completed local algebra \(M\) over the curve parameter ring \(A=k[[t]]\). Choose normal coordinates \(x,y\) such that \(x\) generates \(E_1\) and \(y\) has zero image in \(E_1\). Thus \(y\in V_2\). In the auxiliary cut \(x=0\) take the finite module
\[
T=V_1/xM,\qquad T_i=(V_i+xM)/xM\quad(1\le i\le m).
\]
The auxiliary coordinate removes the contribution of \(\Theta\) even when contact and singularity coincide. As in §2, \(V_i\cap xM=xV_{i-1}\), so
\[
\ell(T_i/T_{i+1})=\ell(E_i/xE_{i-1})=\epsilon_i.
\]
Also \(T/yT=V_1/(xM+yV_1)\) is generated by the class of \(y\) modulo the two linear coefficients of \(y\) in the equations. Its length is \(b_p\). This proves \(b_p\le\ell T=d_{m-1}\). If the latter vanishes there is nothing left to prove.

For \(2\le j<r\), \(x^j\) generates \(E_j\) at \(p\). Successively subtract a multiple over \(A\) of each \(x^j\) from \(y\) to arrange \(y\in V_r\). This leaves its action on \(T\) unchanged. Multiplication now takes \(T_i\) into \(T_{i+r}\). Therefore
\[
\sum_{j=i}^{i+r-1}\epsilon_j
=\ell(T_i/T_{i+r})\le\ell(T_i/yT_i)
=\ell\ker(y|_{T_i})\le\ell\ker(y|_T)=b_p.
\]
Interpret terms beyond the flag as zero. The equality between kernel and cokernel lengths uses finite length. By symmetry the possibly nonzero steps lie from \(r\) through \(m-r\). Covering that interval by \(\lfloor m/r\rfloor-1\) groups of at most \(r\) terms gives (3), and \(r\ge2\) gives (2).

**Sharpness.** In \(k[[t,x,y]]\) take \((x^r-t^b y,y^q)\) for \(r,q\ge2\) and \(b>0\), so \(m=rq\). The basis \(x^i y^j\), \(0\le i<r\), \(0\le j<q\), has distinct generic orders \(i+rj\). Thus \(d_i=b\lfloor i/r\rfloor\), and the extra drops are \(b\) at the multiples of \(r\) and zero elsewhere. This attains (3). It is a local model.

**A first-cut exclusion.** Write \(w=\ell_p W_0\), \(e=\ell_p(W_0\cap C)\), \(\theta=\Theta(p)\) and \(h=\lfloor m/2\rfloor-1\). The restrictions of the two equations alone determine \(w,e\). Any lift must admit an integer \(0\le\theta\le e\) satisfying
\[
\boxed{e-\theta\le w-(m-1)\theta\le h(e-\theta).} \tag{4}
\]
These choices must also fit the degree of \(\Theta\) in §2. For example, for **every** \(k\ge1\) the pair
\[
w=k(m-1),\qquad e=k+1
\]
is impossible. Indeed \(\theta>k\) overspends \(w\), while \(\theta=k\) leaves one common first-order zero and no defect. For \(\theta<k\) put \(u=k-\theta\ge1\). Then \((m-1)u\le h(u+1)\) contradicts \(2h<m-1\). In particular \(w=m-1,e=2\) fails although \(w=m-1,e=1\) is the ordinary simple tangency model.

### A scheme test when the normal direction misses the quadric tangent

At a point where \(\Theta(p)=0\) and \(W_0\) is nonempty, take
\(x=\kappa\) as the generator of \(E_1\). Let \(r\ge2\) be the first
failed multiplication index as in (3), finite since
\(D_{m-1}(p)=\ell_p W_0>0\). Let \(H=\mathcal O_{W_0,p}\) and
\(J_i=\mathcal I_{W_i}/\mathcal I_{W_0}\subset H\); set \(J_i=0\) for
\(i\le0\). Lift the local equation \(s\) of \(C\) on \(Q\)
to a normal element \(y\). Subtract multiples over the base DVR of
\(x,x^2,\ldots,x^{r-1}\) successively. Those powers generate the
corresponding saturated layers at \(p\), so the adjusted lift belongs
to \(V_r\) without changing its class modulo \(\kappa\).

The image of \(V_{m-i}\) in \(T=V_1/\kappa M=sH\) is \(sJ_i\).
Multiplicativity of the saturated flag gives
\[
 sJ_i\subset J_{i-r},\qquad J_{m-r}=H .
\]
The second equality holds because the adjusted lift of \(s\) belongs
to \(V_r\) and maps to the cyclic generator of \(sH\).
The first \(r-1\) losses vanish (\(\Theta(p)=0\) and \(D_i(p)=0\)
for \(i<r\)), so \(J_i=0\) for \(i<r\). Iterating from \(J_{m-r}\)
gives the scheme condition
\[
                   s^{\lfloor m/r\rfloor-1}=0\quad\text{in }H .
\tag{4a}
\]
By complementary symmetry \(r\le\lfloor m/2\rfloor\) in this nonempty
case. In particular \(s^{\lfloor m/2\rfloor-1}=0\); this is a
condition on the actual fixed first-cut scheme, not just its length.

For a hypothetical length-nine one-block singleton, consider the local
plane complete intersection \(H=k[[t,s]]/(ts,t^2+s^4)\) with \(C=(s=0)\).
It has basis \(1,t,s,s^2,s^3,s^4\), so \(w=6,e=2\). The length test
(4) forces \(\theta=0\), then permits \(2\le6\le3\cdot2\).
The abstract flag
\[
\begin{gathered}
 J_0=J_1=0,\ J_2=(s^4),\ J_3=(s^3),\ J_4=(t+s^2,s^3),\\
 J_5=(t,s^2),\ J_6=(t,s),\ J_7=J_8=H
\end{gathered}
\]
has dimensions \((0,0,1,2,3,4,5,6,6)\) and complementary ideals
\(J_{8-i}=\operatorname{Ann}J_i\):
\(\operatorname{Ann}(s^4)=(t,s)\),
\(\operatorname{Ann}(s^3)=(t,s^2)\), and the length-three middle
ideal has square zero by \((t+s^2)^2=0\).
The loss sequence has \(r=2\) and every two-window is at most two.
But \(s^3\ne0\), contradicting (4a); for example \(sJ_7\not\subset J_5\).
Thus this specified first residual and abstract complementary flag
cannot occur even though they pass numerical and linkage screens.
It is not a proposed global homogeneous source.

## 4. A homogeneous comparison with arbitrarily many steps

Take the [known quartic–quintic pair](../../results/quartic_quintic_nonzero_first_moment.md) in \([z:x:y:w]\),
\[
\begin{aligned}
U&=z^2y-x^3,\quad V=y^3-xw^2,\quad Q_\pm=xy\mp zw,\\
F&=zU-wV+Q_+Q_-,\\
G&=(x^2+yw)U+(y^2+zx)V.
\end{aligned}
\]
For \(n\ge1\) the same pair \((F,G^n)\) produces the cycle \(3nC_++2nC_-\) with one generic block at each mark. The following are the degrees of the drops indexed from \(i=1\).

| Mark | Block | Decrease at step \(i\) |
|---|---:|---:|
| \(-1\) | \(2n\) | \(10\) for \(1\le i<2n\) |
| \(+1\) | \(3n\) | \(5+5\mathbf 1_{3\mid i}\) for \(1\le i<3n\) |

To check this directly, on \([1:t:t^3:c t^4]\) the determinant of the \((y,w)\) derivatives of \(F,Q_c\) is \(t^{10}-c\). In the chart \(w=1\) at infinity \(F_x=1\) and \(Q_c\) has a nonzero \(z\) derivative. At \(c=-1\) all ten contacts are simple smooth-surface contacts. At \(c=1\) the five points \(t^5=-1\) are of this same type. Each contributes one at every step.

At \(c=1,t^5=1\), \(dF\) vanishes simply along \(C_+\) and the determinant for \(G,Q_+\) equals \(-4t^2\). Thus \(q=Q_+\) and \(u=G\) are transverse coordinates. Modulo \(u\), \(F\) is a unit times \(q^3\) by the original multiplicity three and sole local support. Consequently \(F\) is a unit times \(q^3-\tau u\) with \(\tau\) a curve parameter, since the linear coefficient of \(u\) vanishes simply. The powered pair is the preceding sharp model with \(r=3\), \(b=1\), \(y=u\) and exponent \(n\) (for \(n=1\) there is no extra drop). Explicitly, after the \(j\)th colon the residual length there is \(\lfloor(3n-j-1)/3\rfloor\), by the basis \(q^i u^l\) of generic order \(i+3l\). Hence the five extra units occur precisely at multiples of three.

At each mark the displayed losses sum to \(20n-10\), the entire initial length \((3,1)\cdot(5n-1,5n-3)\). This accounts for the whole decrease, including the endpoints. The example has two different marks. It shows why length of the flag alone is a poor obstruction and supplies no one-mark example.

The [companion linkage argument](../torus/occupied_quadric_residual_linkage.md)
retains the ideals of the successive residuals as well as their lengths.
All these conditions are necessary tests on actual homogeneous sources,
not a construction of such a singleton.

## Provenance

December 20 consolidation of `STCI-simultaneous-decreases.md`. The
one-block calculation refines the existing determinant of a Cartier cut
by tracking individual drops and their common normal-row budget. The
powered two-mark example is a whole-cycle comparison, not a singleton.
The creative and constructive reviews developed (4a) from multiplicativity
of the saturated flag; fresh correctness review reconstructed the shift
and the sharper exponent. The [exact replay](../../computations/verify_occupied_quadric_residuals.py)
checks the local Artin algebra, numerical screens and powered-pair
normal-gradient controls.
