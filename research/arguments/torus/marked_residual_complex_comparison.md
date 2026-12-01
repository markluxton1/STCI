# The marked residual complex and its central comparison

Work over an algebraically closed field of characteristic zero, with the
actual homogeneous, center-avoiding proper CI and notation of the
[full-support account](full_translated_support_compatibility.md):
\[
 S=k[z,w,x,y],\quad B=k[z,w],\quad I=(F_a,G_b),\quad R=S/I,
 \quad d=a+b-2,
\]
\[
 F=f+zp+wq+\cdots,\qquad G=g+zr+ws+\cdots,
 \quad D=F_xG_y-F_yG_x,\quad M=F_zG_w-F_wG_z.
\]
Put \(A=k[x,y]/(f,g)\), \(J=J_{f,g}\), and \(P=ps-qr\).
The target is \([P]=0\) in \(A_d\), equivalently
\(\Theta=\operatorname{Res}_{f,g}(P)=0\). Under entire translated
support, \(\Theta=2M_1\). All derivatives below are of the actual
equations and actual polynomial identities, not chosen representatives
of reduced-support Tor classes.

The comparison constructs a global support homotopy, but does not prove
this target. It identifies the central specialization error and the
remaining marked cofactor correction explicitly.

## The residual complex contracts to a colon presentation

Use the ordered, weighted free module
\[
 E=S(-d)e_D\oplus S(-a)e_F\oplus S(-b)e_G,
 \qquad L=Z_1(D,F,G)\subset E.
\]
Let \(J_Y=I:D=\sqrt I\), \(C=S/J_Y\), and
\(\mathcal N=J_Y/I=\operatorname{ann}_R(D)\). The residual complex
of Hassanzadeh--Naéliton, [§§2 and 4, Theorem 4.4](https://arxiv.org/pdf/1405.4586),
contracts, after splitting two identity summands, to
\[
 0\longrightarrow S(-2)
 \xrightarrow{\ b_0\ }L(d)
 \xrightarrow{\ \pi\ }S\longrightarrow C\longrightarrow0,
 \quad b_0=(0,G,-F),\quad\pi(c,u,v)=c.                 \tag{MC1}
\]
This exactness can also be proved directly: the image of \(\pi\)
is \(I:D\), and a cycle with first coordinate zero is a multiple
of \((0,G,-F)\), because \(F,G\) form a regular sequence.

For the explicit cancellation, put \(b_1=(-G,0,D)\) and
\(b_2=(F,-D,0)\). The unreduced terms and maps, with consistent
Koszul signs, are
\[
 S(-2)\oplus S(-b)\oplus S(-a)
 \longrightarrow L(d)\oplus S(-a)\oplus S(-b)
 \longrightarrow S,
\]
\[
 (h_0,h_1,h_2)\longmapsto
 (h_0b_0+h_1b_1+h_2b_2,-h_2,h_1),\qquad
 (\alpha,U,V)\longmapsto\alpha_0+FU+GV.
\]
Changing to \(\beta=\alpha+Ub_2-Vb_1\) gives (MC1) and the two
identity summands. Thus in this regular-pair case the construction does
not introduce an additional perfect pairing beyond the colon data.

There is a canonical comparison from (MC1), without its augmentation,
to the original Koszul complex \(K(F,G)(d)\):
\[
 \phi_0(h)=Dh,\qquad
 \phi_1(c,u,v)=(-u,-v),\qquad \phi_2(h)=h.              \tag{MC2}
\]
The identities \(Dc+Fu+Gv=0\) and \(b_0=(0,G,-F)\) verify
both chain squares, using \(\partial(e_F\wedge e_G)=Fe_G-Ge_F\).
On zeroth homology this is the injection
\(C\hookrightarrow R(d)\) induced by multiplication by \(D\).
At the center it multiplies by \(J\). Since \(J\) spans the top
socle, this comparison kills every positive-degree class after
multiplication; it does not recover that class before multiplication.

## Central specialization is not recomputation of the cycle module

Write \(\bar C=C/(z,w)C\),
\(T=\operatorname{Tor}_1^B(C,k)\), and \(Q=S/(F,G,D)\).
The reduced ring \(C\) is finite and torsion-free over \(B\):
each translated component dominates this projection. Consequently it
has projective dimension at most one over the regular surface \(B\).
The exact sequence
\[
 0\longrightarrow C(-d)\xrightarrow{D}R
 \longrightarrow Q\longrightarrow0
\]
gives
\[
 \operatorname{Tor}_2^B(Q,k)=T(-d),\qquad
 \operatorname{Tor}_1^B(Q,k)=\bar C_+(-d).                \tag{MC3}
\]
Indeed \(\bar C(-d)\to A\) sends \(1\) to the nonzero socle
generator \(J\); its kernel is exactly the positive-degree ideal
\(\bar C_+\).

The module \(L\) is \(B\)-flat: in
\(0\to L\to E\to S\to Q\to0\), it is a second syzygy
relative to \(B\)-free modules, and \(B\) has global dimension
two. Thus tensoring (MC1) with \(k\) computes
\[
 H_0=\bar C,\qquad H_1=T,\qquad H_2=0.
\]
The natural map into the newly computed central cycle module fits in
\[
 \boxed{0\to T(-d)\to L\otimes_B k
 \longrightarrow Z_1(J,f,g)
 \longrightarrow\bar C_+(-d)\to0.}                      \tag{MC4}
\]
To see both ends, split the preceding second-syzygy sequence at the
ideal \((D,F,G)\), tensor the resulting short exact sequences, and
use (MC3). This accounts for the kernel and cokernel without assuming
that cycle formation commutes with base change.

In contrast, recomputing the residual complex at the center resolves
\(k\), since \((f,g):J=(x,y)\). Every positive-degree \(P\)
is already a boundary in that recomputed complex. A boundary in the
specialized actual complex lies in the image of \(J_Y\) in
\(k[x,y]\). Neither statement is the required membership in \((f,g)\).

## The actual equation markings and their differentiated differential

The marked differential \(b_0\), viewed in its fixed ambient module,
has actual normal derivatives
\[
 b_{0,z}|_0=(0,r,-p),\qquad b_{0,w}|_0=(0,s,-q),
 \qquad
 [b_{0,z}|_0\wedge b_{0,w}|_0]_{e_F\wedge e_G}=P.        \tag{MC5}
\]
These vectors need not be central cycles: their images under the
central Koszul differential are \(fr-gp\) and \(fs-gq\).
Differentiation of an equation-dependent cycle is not an internal
differential on its cycle module. Exactness of (MC1) cannot simply be
applied to their wedge.

The same issue is visible in the canonical involution markings.
For \(\tau(z,w,x,y)=(z,w,-x,-y)\), set
\[
 H_F=\tfrac12(F-(-1)^a\tau F),\qquad
 H_G=\tfrac12(G-(-1)^b\tau G).
\]
The reduced translated support is \(\tau\)-stable, so these lie in
\(J_Y\cap(z,w)S\), with actual first jets \((p,q)\) and
\((r,s)\). If \(H_FD=A_FF+B_FG\), then centrally
\((A_F^0,B_F^0)=(h_Fg,-h_Ff)\). Adding \(h_Fb_0\)
to the cycle \((H_F,-A_F,-B_F)\)
makes its central polynomial coefficient vector zero. Its specialized
class belongs to the kernel in (MC4), hence to \(T\) after the shift.
Changing cofactor choices changes only the corresponding boundary.
The construction for \(H_G\) is identical. The actual markings
therefore have canonical Tor classes, but their determinant still needs
the actual lifts, as the
[higher-nilpotence representative-change example](full_translated_support_compatibility.md#why-reduced-support-tor-classes-lose-the-marked-determinant)
demonstrates.

## A global support homotopy exists but has the wrong central multiplier

Retain the two full polynomial identities, with allowed homogeneous
spectral marks in \(K=\prod_j(v_jxy-u_jzw)\):
\[
 KD=UF+VG,\qquad xyD-2zwM=AF+BG.                         \tag{MC6}
\]
For every \(n\in\mathcal N\), the second identity gives
\(2zwMn=xyDn=0\) in \(R\). Freeness over \(B\) permits
cancellation here, proving
\[
                         M\mathcal N=0.                 \tag{MC7}
\]
The [existing residue radical comparison](residue_cycle_and_scheme.md)
gives the stronger \(\operatorname{ann}_R(M)=\mathcal N\), or equivalently
\(I:M=I:D=J_Y\). Generically on component \(i\), the socle
calculation gives \(M=(q_i/2)D\), with \(q_i\ne0\). Thus the
generic annihilators agree; injection into the generic localizations
of the \(B\)-free ring \(R\) gives the global equality.
In particular \(MK\in I\). In the ordinary Koszul complex on
\((D,F,G)\), let
\[
 c_K=Ke_D-Ue_F-Ve_G,\qquad c_\Delta=xye_D-Ae_F-Be_G.
\]
Then \(\partial c_K=0\), \(\partial c_\Delta=2zwM\), and
\(\partial(c_K\wedge c_\Delta)=-2zwM c_K\).
There is a global boundary even before inverting \(zw\).
Choose \(MK=L_1F+L_2G\). Regularity gives a homogeneous \(T_0\)
such that
\[
 MU-L_1D=T_0G,\qquad MV-L_2D=-T_0F,
\]
and hence
\[
 \boxed{\partial(-L_1e_D\wedge e_F-L_2e_D\wedge e_G
                  +T_0e_F\wedge e_G)=M c_K.}            \tag{MC8}
\]
This retains the actual equations and cofactors. Its first central
coordinate, however, is
\[
             K_0P=\Bigl(\prod_jv_j\Bigr)(xy)^sP=0
             \quad\text{in }A.
\]
This is already automatic because \(P\in A_d\) is in the top
degree and \(\deg K_0=2s>0\). Removing the factor \(K_0\)
is not cancellation by a nonzerodivisor.

Eliminating \(xy,zw\) between the two identities also gives
\[
                   \prod_{j=1}^s(2v_jM-u_jD)=0\quad\text{in }R.
\]
Indeed \(D^sK(xy,zw)=K(xyD,zwD)=(zw)^sK(2M,D)\), and
\(zw\) is regular. At the center this becomes
\(\prod_j(2v_jP-u_jJ)=0\); for \(s\ge2\) that too is
automatic, since the square of the positive-degree socle is zero.

Relative CI duality gives another exact interpretation of (MC7):
\[
 \lambda_M:C\longrightarrow B,\qquad
 h\longmapsto\operatorname{Res}_{F,G}(Mh)
\]
is well defined and homogeneous of degree zero. If \(K_B=k(z,w)\)
and \(K_i/K_B\) are the reduced component fields, its generic formula is
\[
 \lambda_M(h)=\tfrac12\sum_i n_iq_i
                       \operatorname{Tr}_{K_i/K_B}(h_i),
 \qquad q_i=u_i/v_i.
\]
Here \(n_i\) are the actual generic CI lengths, retained when the
functional factors through the reduced ring. Each field degree is four,
so \(\lambda_M(1)=2\sum_i n_iq_i=2M_1\).
The remaining assertion is \(\lambda_M(1)=0\); factorization through
the reduced ring does not impose that value.

## The exact marked correction left by mixed differentiation

Put \(t=F_{zw}|_0\), \(u=G_{zw}|_0\), and
\(J(h,j)=h_xj_y-h_yj_x\). Differentiate the second identity
in (MC6) once in each normal direction. In the original central
algebra, the result is
\[
 \boxed{\begin{aligned}
 2P\equiv{}&xy\{J(p,s)+J(q,r)+J(t,g)+J(f,u)\}\\
 &-A_z^0q-A_w^0p-B_z^0s-B_w^0r-A_0t-B_0u
 \pmod{(f,g)}.\end{aligned}}                              \tag{MC9}
\]
Every term has degree \(d\). The lower-order equations for these
same cofactors are
\[
 \begin{aligned}
 xyJ&=A_0f+B_0g,\\
 xy\{J(p,g)+J(f,r)\}&=A_z^0f+B_z^0g+A_0p+B_0r,\\
 xy\{J(q,g)+J(f,s)\}&=A_w^0f+B_w^0g+A_0q+B_0s.
 \end{aligned}                                           \tag{MC10}
\]
The correction is independent modulo \((f,g)\) of the homogeneous
cofactor choice: all changes are \(A\mapsto A+cG\),
\(B\mapsto B-cF\), with \(c\in k\), and their mixed terms cancel.
This does not allow the actual second jets or cofactor derivatives in
(MC9) to be set to zero.

The first support identity has total degree \(d+2s\). Its central
equations after fewer than \(2s\) normal derivatives have degree
greater than \(d\), so their images in \(A\) vanish automatically.
For \(s\ge2\), differentiating it only through order two gives no
additional central socle equation to cancel (MC9). Its first potentially
nontrivial remainder occurs at order \(2s\), coupled to the higher
equation and cofactor layers. This describes the direct images in \(A\),
not an assertion that lower-order cofactor choices have no indirect
compatibility consequences. For \(s=1\), the full identities instead
give \(2vM=uD\), and centrally \(2vP=uJ\ne0\). UM1 then
requires emptiness of that source stratum, as already explained in the
[one-mark comparison](full_translated_support_compatibility.md#one-spectral-mark-exposes-the-missing-existence-argument).

## Consequence and remaining gap

The complex, its canonical map to the original Koszul complex, the
marked differential, the central base-change error, and the support
homotopy are now explicit. The displayed homotopy proves (MC7)--(MC8),
whose central multiplier kills the target socle
automatically. Recomputing the residual complex centrally would discard
(MC4) and would test the wrong boundary ideal.

What remains is an actual-source compatibility theorem showing that
the degree-\(d\) correction in (MC9) has zero residue for every full
cofactor solution of (MC6). For this comparison route, the missing
ingredient is a marked construction that detects \(P\) before multiplication
by \(J\) or \(K_0\), for example in \(K(f,g)\) or directly under
the residue functional. Higher coupled support equations or the geometry
of the actual source are possible inputs. The displayed colon comparison
and natural homotopy do not supply the vanishing; these calculations do
not prove that every other use of lower-order compatibility must fail.
This is a specific remaining implication, not a counterexample to it.
No actual full-support pair with nonzero \([P]\) has been constructed.

The whole degree-labelled plane-pencil comparison remains a distinct
alternative, with its
[single-plane boundary limitation](residual_plane_poisson_boundary.md)
already demonstrated. Returning to it is meaningful if it supplies this
missing source coupling; repeating residual exactness or abstract Tor
descent is not a further step toward that comparison.

## Review scope

Independent proof review on November 30, 2026 reconstructed the actual
Hassanzadeh--Naéliton terms and cancellation, the graded colon complex,
the central Tor exact sequence, and the canonical marked classes. The
top sign in (MC2) was corrected to match the ordinary exterior Koszul
convention. A separate reviewer reconstructed (MC7)--(MC10), the explicit
boundary, the length-weighted trace, and the spectral elimination.
The final conclusions retain the review's distinction between failure of
these displayed comparisons and impossibility of every other comparison.
The [full-support proof boundary](full_translated_support_compatibility.md#the-precise-stopping-point-and-the-needed-advance)
remains the all-degree radical-containment question.
