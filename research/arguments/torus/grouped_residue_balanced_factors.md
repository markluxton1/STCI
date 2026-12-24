# Grouped residue classes and balanced-factor tests

## The actual branch contributions

Work in characteristic zero over an algebraically closed field. Let
\(X=V(F_a,G_b)\) be a proper homogeneous CI in
\(\mathbf P^3_{[z:x:y:w]}\) whose entire cycle is
\(\sum_i n_i[C_i]\), where the distinct translates are
\([s^4:s^3t:u_i st^3:v_i t^4]\), \(u_iv_i\ne0\).
In this affine frame of the full paired Chow marks set
\(q_i=u_i/v_i\), \(c_i=u_i^2/v_i\), \(h_i=s^2t^2\),
\(m=ab/4=\sum_i n_i\).
For an integral vector \(0\le d_i\le n_i\) write
\[
 |d|=\sum_i d_i,\qquad M(d)=\sum_i d_iq_i,\qquad
 H_d(A,B)=\prod_i(v_i A-u_i B)^{d_i}.
\]
Balance means \(M(d)=0\) for \(|d|>0\). Its meaning on the
[marked spectral cusp](spectral_cusp_pole_and_addition.md) is
additivity in the connected Picard group. A spectral factor alone
need not determine the vector \(d\) if several full marks share a
spectral value; the vector retains the subcycle of the paired Chow
product.

Put \(A_X=k[z,x,y,w]/(F,G)\), \(B_0=k[z,w]\), \(e=a+b-2\).
The projection center misses \(X\), so \(A_X\) is finite graded free
over \(B_0\). The ordered relative residue \(\lambda:A_X\to B_0\),
of degree \(-e\), gives a perfect product pairing, with
\(\lambda(Jg)=\operatorname{Tr}_{A_X/B_0}(g)\),
\(J=F_xG_y-F_yG_x\), by finite CI duality and the Jacobian trace
(see [the residue conventions](first_loss_complementary_pairing.md#residue-class-and-divisibility),
[Stacks 49.15](https://stacks.math.columbia.edu/tag/0DWM)).
The full section module of each \(C_i\) is free over \(B_0\) on
\(1,x,h_i,y\), by binary exponents modulo four. Let
\([h_i]\) denote the degree \(-1\) coefficient functional on this module.
Perfection defines \(\rho_i\in(A_X)_{e-1}\) uniquely by
\[
 \lambda(\rho_i g)=[h_i]\bigl(g|_{C_i}\bigr),\qquad
 R_0(d)=\sum_i d_i\rho_i,\quad R_1(d)=\sum_i d_iq_i\rho_i .
\]
The \(\rho_i\) annihilate the respective component ideals by perfection
and are independent (localize over \(k(z,w)\), where their supports
are disjoint factors). For any pure \(Y\subseteq X\) with these
lengths, the generic trace of multiplication satisfies
\[
 \lambda(R_1(d)g)=\frac{1}{4w}\operatorname{Tr}_{Y/[z:w]}((y/x)g).
\]
The trace here is over the fraction field, on the corresponding
generic cone algebra. In each reduced quartic field the element
\((y/x)h_i=q_iw\) is scalar, while the other basis elements times
\(y/x\) have trace zero. The generic nilpotent algebra contributes
the length \(d_i\) times that field trace. Hence the residue class
depends on the lengths, not on the chosen generic ideals.

One recovers the branch contributions from the actual equations:
\[
 4x^2R_0(n)=zJ,\qquad zwR_1(d)=xyR_0(d).
\]
Indeed \(x^2=zh_i\), and \([h_i]\bigl(x^2g\bigr)=z[1]\bigl(g\bigr)\) on each branch;
the equality follows from the trace and residue pairing. The second
equality follows from \(xy=q_i zw\). Define the commuting
fraction-field multiplication operators \(Q=xy/(zw)\) and
\(P=zy^2/(wx^2)\) (localization at the regular denominators).
On \(\rho_i\) they act by \(q_i,c_i\) because each annihilates the
component ideal. The pair separates all full marks since
\(u_i=c_i/q_i, v_i=c_i/q_i^2\). Thus
\[
 k[Q,P]R_0(n)=\bigoplus_i k\rho_i .
\]
Joint Lagrange projection recovers \(n_i\rho_i\); applying
\(\lambda(x^2\,\cdot)/z\) recovers \(n_i\). A partial length \(d_i\)
scales this vector by \(d_i/n_i\); it is not an idempotent splitting
the local nilpotent algebra. This is stability of the displayed
\(k\)-span only, not stability of the
[full annihilator](annihilator_spectral_endomorphisms.md).

## A fifth coordinate for each group

Let \(D=X_{\rm red}\), and let \(\Pi\) be a partition of its distinct
branches. In the normalization place an additional coordinate \(h_G\)
for each \(G\in\Pi\), equal to \(h_i\) on a member and zero on the
other branches. Let \(D_\Pi\) be their reduced parametrized union in
\(\mathbf P^{3+|\Pi|}\). Forgetting these coordinates gives a finite
birational map \(D_\Pi\to D\) over the finite projection to
\(\mathbf P^1_{[z:w]}\). The branches are disjoint on the coordinate
torus (the two characters separate them); their only common points
are the two endpoints.

Every section in twist one on the normalization is a combination
of \(z,x,h_i,y,w\) on each branch. In the chart \(z=1\), a regular
germ is the restriction of a local ambient germ, so the constant and
degree-one coefficients in \(x\) must agree, and the degree-two
coefficients are constant within each group: \(h_G\) restricts to
\(x^2\) there, while \(y,w\) start in orders three and four.
In the chart \(w=1\), the constant and degree-one coefficients in
\(y/w\) agree, because the extra coordinates start in order two.
All the resulting candidate linear sections are present as ambient
coordinates. Hence
\[
 H^0(D_\Pi,\mathcal O(1))=
 \langle z,x,y,w\rangle\oplus\bigoplus_{G\in\Pi}kh_G .
\]
Compare with \(D\): there all second coefficients in the first chart
must agree, and in the opposite chart the coefficients divided by
\(c_i\) must agree since \(h_i/w=(y/w)^2/c_i\). Thus the common
fifth section exists on \(D\) precisely when the \(c_i\) coincide
(and is then \(x^2/z=y^2/(cw)\)). This recovers the endpoint
criterion of the [earlier pairing](first_loss_complementary_pairing.md#several-translates-separate-the-period-from-length).

Let \(S_\Pi=\Gamma_*\mathcal O_{D_\Pi}\) be the full graded section
module. Its finite pushforward to \(\mathbf P^1\) is torsion-free,
hence a bundle, so splitting on \(\mathbf P^1\) gives a graded free
\(B_0\)-module. Under restriction along \(A_X\to S_\Pi\) and the
product pairing, the shifted \(B_0\)-dual of \(S_\Pi\) injects into
\(A_X\); call its image \(K_\Pi\). Injection follows from generic
surjectivity and the torsion-free target of a functional. The
functionals defining all \(\rho_i\) extend by their branch
coefficient formulas. A degree \(-j\) functional corresponds to
degree \(e-j\) in \(K_\Pi\).
All branches share endpoints, so \(H^0(D_\Pi,\mathcal O)=k\), and
negative twists have no sections. Therefore the degree-one quotient
of \(S_\Pi/(z,w)S_\Pi\) has basis \(x,y,h_G\). The free-module
pairing with the dual quotient gives, in degree \(e-1\),
\[
 \boxed{[R_1(d)]=\sum_{G\in\Pi}
       \left(\sum_{i\in G} d_iq_i\right) h_G^*},\qquad
 [R_0(d)]=\sum_{G\in\Pi}\left(\sum_{i\in G}d_i\right)h_G^* .
\]
Merging groups adds entries by restriction of duals. For a single
group put \(\epsilon=h^*\): the class has value \(M(d)\epsilon\),
and the classes of complementary subcycles sum to \(M_1\epsilon\).
For mixed \(c_i\) this tests balance on the **lifted** curve, not on
the original reduced support. These classes are linear in the
chosen subcycle and do not imply that a nonempty balanced subcycle exists.

## The partial-weight jump comparison

If the \(c_i\) agree, let \(Y_-\subset Y_+\subseteq X\) be pure
intermediates containing \(D\), at the first step where the shared
fifth section stops lifting, and put
\(K_\pm=\operatorname{Ann}_{A_X} I_{Y_\pm/X}\).
The relative residue identifies these with the shifted duals of
the full section modules: the coordinate-to-section cokernel has
finite length over \(B_0\), whose Hom and Ext\(^1\) into \(B_0\)
vanish. If the \(c_i\) differ, instead take \(K_-\) for the
one-group lift and \(K_+\) for \(D\).
In the common-section case \(\epsilon\) is pulled back along
restriction to \(D\); it is nonzero because the shared section lifts.
In either comparison \([R_0(d)]=|d|\epsilon\),
\([R_1(d)]=M(d)\epsilon\) modulo \((z,w)K_-\), while both
classes vanish modulo \((z,w)K_+\): every linear section of the
later curve has zero fifth coefficient on every branch.

The [full-cycle alternating-product proof](first_loss_complementary_pairing.md#several-translates-separate-the-period-from-length)
applies to each \(d\) linearly. Specifically write
\(R_0(d)=zS_w-wS_z\) through \(K_+\). The branch coefficient
formulas \([h_i]\bigl(xg\bigr)=z[x]\bigl(g\bigr)\), \([h_i]\bigl(yg\bigr)=c_iw[y]\bigl(g\bigr)\)
imply \(xR_0(d)\in zA_X, yR_0(d)\in wA_X\) by perfection.
Freeness over \(B_0\) allows regular cancellation modulo \(z\) and
\(w\) separately to obtain \(S_x=xS_z/z, S_y=yS_w/w\) in \(A_X\),
and then in \(K_+\) (an annihilator ideal, hence saturated with
respect to the regular base variables). The identity
\(zw(xS_y-yS_x)=xyR_0(d)\) gives \(xS_y-yS_x=R_1(d)\).
Consequently in the earlier dual quotient, for \(|d|>0\),
\[
 [xS_y-yS_x]=\frac{M(d)}{|d|}[zS_w-wS_z],
 \qquad [zS_w-wS_z]\ne0 .
\]
Choices can be made linearly by decomposing each \(\rho_i\) first.

In the common case assume also the adjacent kernel
\(\mathcal E=\ker(\mathcal O_{Y_+}\to\mathcal O_{Y_-})\)
is killed by the ideal of \(D\), as for pure nilradical-power
truncations. The [Čech/Serre pairing proof](first_loss_complementary_pairing.md#the-leading-section-and-its-five-quartic-multiples)
works with \(R_1(d)=zU+wV\) through \(K_+\):
under finite duality, \(p=\lambda(U\,\cdot),r=\lambda(V\,\cdot)\)
map the pushed-forward section sheaf to \(\mathcal O_{\mathbf P^1}(-2)\).
On the pushed-forward kernel, \(zp+wr=0\), so
\(p=w\eta_d,r=-z\eta_d\). For local lifts \(u_z,u_w\) of any
preceding section lifting \(h\), the map \(zp+wr\) has value
\(M(d)\), giving
\[
 \eta_d(u_z-u_w)=\frac{M(d)}{zw}-\frac{r(u_z)}z-\frac{p(u_w)}w .
\]
The last two terms are regular sections on the respective charts.
With residue unit \([1/(zw)]\), this gives
\(\langle\eta_d,\partial u\rangle=M(d)\) (common Čech sign).
For balanced \(d\), its class is already zero on \(D\) in the
common-section case, and the decomposition may be chosen through
\(K_-\) so \(\eta_d=0\). The weighted class need not detect the
first loss; the unweighted class detects it.

## Additive compounds on the single-sheet finite slice

Use a moving plane \(w=\ell y\) over \(L=k(\ell)\), chart \(z=1\)
and invert \(xy\). The resulting algebra is
\[
 T=L[x^{\pm1},y^{\pm1}]/
     (F(1,x,y,\ell y),G(1,x,y,\ell y)).
\]
On each branch \(w/y=(v_i/u_i)(t/s)\) is a longitudinal
parameter and the map is one-sheeted. Thus the generic local
factors have length \(n_i\) and residue field \(L\); by entire
support \(\dim_LT=m\). Multiplication \(\Theta\) by \(x/\ell\)
has characteristic polynomial
\(\prod_i(T_0-q_i)^{n_i}\), since \(x/\ell=q_i\) on each
reduced factor. The disjoint \([z:w]\) projection instead counts
four longitudinal sheets.

On \(\bigwedge^j T\), let \(D_j\) be the additive compound,
\[
 D_j(v_1\wedge\cdots\wedge v_j)=
 \sum_{h=1}^j v_1\wedge\cdots\wedge\Theta v_h\wedge\cdots\wedge v_j .
\]
The classical additive-compound spectrum (Bar-Shalom, Dalin,
Margaliot, [Proposition 6](https://arxiv.org/pdf/2204.00676))
gives all \(j\)-slot sums. Over \(L\) it follows by triangularizing
\(\Theta\) (the eigenvalues already lie in \(k\)): the wedge
basis is triangular and its diagonal sums count the selected
slots, including nilpotents. Thus
\[
 \det(tI-D_j)=
 \prod_{\substack{0\le d_i\le n_i\\ |d|=j}}
       (t-M(d))^{\prod_i\binom{n_i}{d_i}} .
\]
For \(1\le j<m\), nonzero kernel is equivalent to a balanced
spectral factor of degree \(j\), equivalently some vector \(d\)
of that size having zero grouped residue class on the one-group
lift. If several \(q_i\) coincide, their spectral factors combine,
but the product formula counts all distinct allowed vectors.
Deletion of one occurrence succeeds exactly when
\(H_n(M_1,1)=0\), because its retained moment is \(M_1-q_i\).

Every successful vector is realized inside the given \(X\):
use the [subcycle linkage](spectral_subcycle_linkage.md#deletion-inside-a-specified-actual-complete-intersection).
Ideals of the required colengths in the generic local factors give
a \(\Theta\)-stable quotient of dimension \(j\) and trace zero.
The top exterior power of the dual quotient embeds into
\(\bigwedge^j T^*\) as a decomposable determinant line killed by
\(D_j^*\). Contracting the ideals gives a pure subcurve and its
linked residual. Not every element of \(\ker D_j\) is a
decomposable determinant line, nor does an arbitrary decomposable
element establish an algebra quotient. This criterion detects a
subcycle in an already specified CI, not a two-equation presentation
of the resulting pure subcurve. Algebraic multiplicity of the zero
eigenvalue is given by the factor exponents; nullity can be smaller.

## Controls and scope

The largest product of opposite pairs in the monic spectral
polynomial \(H(T_0)=\prod_i(T_0-q_i)^{n_i}\) is
\(\gcd(H(T_0),(-1)^mH(-T_0))\). Iteratively removing minimal
balanced factors leaves a factor with no nonempty balanced
subfactor and the original moment. No uniqueness for such general
extractions is asserted.

In the actual [quartic–quintic CI](../../results/quartic_quintic_nonzero_first_moment.md)
with cycle \(3C_++2C_-\), \(q_i=c_i=\pm1\);
\(H=(T_0^2-1)^2(T_0-1)\). The successful proper sizes are two
and four. On the one-group lift \([R_1(2,2)]=0\) and
\([R_1(1,0)]=\epsilon\). The actual residual \(W=X:C_+\)
has balanced cycle \(2C_++2C_-\) but is not a CI. More generally
single deletion of \(C_i\) from any such source gives a pure
linked residual (also when the two share support), with
\[
 H^1(\mathbf P^3,\mathcal I_W(t))\cong
 H^1(\mathbf P^3,\mathcal I_{C_i}(a+b-4-t))^* .
\]
This is CI linkage duality for locally Cohen–Macaulay curves;
Migliore–Nagel, [Corollary 5.11(b)](https://arxiv.org/pdf/math/0205161),
and [the existing linked sequence](../normal-geometry/incoming_coordinate_sections.md).
The latter group for \(C_i\) is one-dimensional in degree one
and zero otherwise: the exponents \(0,1,3,4\) miss two in
degree one and their \(r\)-fold sums fill \([0,4r]\) for
\(r\ge2\); nonpositive twists contribute no defect. The defect
of \(W\) is at \(t=a+b-5\), degree four for the example.
Balance of its cycle cannot remove this Rao obstruction; a
[different quartic pair](chow_realization_moment_separation.md#10-density-of-reduced-arrangements-fails-already-for-44) realizes
the same full paired cycle, not merely the same spectrum: take
\(F=xA-yB+D, G=xB-yA\), where \(A=z^2y-x^3, B=y^3-xw^2,
D=z^2w^2-x^2y^2\).

The [minimal-annihilator quartic example](minimal_spectral_annihilator_layers.md)
\(F=x^4-z^3w, G=y^4-4xyw^2+3zw^3\) has
\(H=(T_0-1)^2(T_0^2+2T_0+3)\). The whole cycle balances, but
there is no proper nonempty balanced subcycle (no zero or opposite
pair, and deletion of one has nonzero moment). The reduced support
alone has moment \(-1\).

For both controls use the particular slice \(w=2y,z=1\), invert
\(xy\) by adjoining \(u\) and \(uxy-1\). Exact lex elimination
over \(\mathbf Q\), order \(u>y>x\), was replayed: the first
two basis relations solve linearly for \(u,y\), with the remaining
monic polynomial
\[
 (x-2)^3(x+2)^2\quad\text{or}\quad
 (x-2)^2(x^2+4x+12),
\]
respectively. Taking multiplication by \(x/2\) in the power basis
and forming the slot sums gives the exact nullities
\((0,2,0,1,0)\) and \((0,0,0,1)\) for \(j=1,\ldots,m\);
in the former example the algebraic multiplicities at zero for
\(j=2,4\) are six and three. These nullities concern the chosen
slice; the characteristic polynomial test is generic.

The unresolved implication for a nonzero-moment CI is that some
proper \(D_j\) must be singular. The [crossed parity family](sign_source_controls.md)
provides a condition in a specified positive-dimensional translated
incidence, not a general theorem. A singleton has no nonempty
balanced subcycle because \(q\ne0\) and the characteristic is
zero. The grouped pairings and classical compound spectrum organize
tests but do not give that missing implication.

Version-0 source: `STCI-balanced-factors.tex`, pp. 1--6. Existing
residue, duality, linkage and spectral-cusp owners supply the inherited
mathematics. The branch-specific projectors, partition lift, partial
weights and additive-compound criterion refine those interfaces
without identifying Chow data with an embedded scheme.
