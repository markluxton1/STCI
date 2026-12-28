# The moving plane filtration and the common lift

Work over an algebraically closed field of characteristic zero. Let
$$
C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{z,x,y,w},\qquad
4\le a\le b,\quad n=ab/4\in\mathbf Z,\quad d=a+b-4.
$$
Let $Y$ be a pure predecessor of cycle $(n-1)[C]$, with simple minimum quotient
$$
q:I_Y\twoheadrightarrow T=\omega_C(-d),\qquad I_X=\ker q.
$$
All twists are ambient. For $H=(h=0)$ write $D_h=C\cap H$, $Y_h=Y\cap H$, and
$$
F_j(h)=q_h H^0(H,I_{Y_h/H}(j))\subset H^0(D_h,T(j)|_{D_h}).
$$
The targets have different twists. Multiplication by plane forms relates the pieces without choosing a trivialization. No plane contains $C$, so the defining sequences restrict exactly, including at multiple sections.

**Summary.** For a CI the first nonzero piece is a line of degree $-1$ on the dual projective space. It records the trisecant ruling. Multiplication fails to fill the next piece precisely on the dual quadric. The missing value there can be supplied by the same three global quadratics for every plane. A single cohomology test detects whether the first line lifts linearly over all planes. The numerical minimum alone does not force an earlier equation. The full singleton exclusion is open.

## Established inputs and the remaining issue

* [Incoming coordinate sections](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/incoming_coordinate_sections.md) computes the boundary in every twist for an actual link. Its only nonzero image is dual to the missing $s^2t^2$. The [determinant triple](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/singleton_determinant_cut_defect.md) already identifies the three global generators in degree $d+1$. See also the [linked resolution](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/residual_liaison.md).
* [Davis–Geramita–Orecchia, as stated by Gold–Little–Schenck, Theorem 1.2](https://arxiv.org/pdf/math/0311129#page=3) gives the residual Hilbert-function identity for mutually residual finite schemes in a projective CI over an infinite field. It allows nonreduced sections. We use [duality on proper curves](https://stacks.math.columbia.edu/tag/0E31) and the [projective Euler sequence](https://perso.imj-prg.fr/wp-content/uploads/debarre-pub/CIMPA2014.pdf#page=7).
* The preceding minimum-quotient note (STCI-minimum-quotient-and-endpoint-multiplication.md) constructs a single global $q$ with independently adjustable endpoint graphs and no equation in degree $a-1$. Those examples fail generic cyclicity and the global residue test. Below the **surviving locus** means that $X$ is generically Gorenstein and the class $\tau$ of $1$ under $H^1(\omega_C)\to H^1(\mathcal O_X(d))$ is nonzero. We use the preceding least-surface reduction (STCI-residue-rank-and-least-surface.md) on this locus, including the [marked apolar criterion](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_apolar_realization.md). There failure of CI is equivalent to $H^0(I_Y(a-1))\ne0$. Necessary conditions below apply to an actual CI without relying on this converse.

## 1. The family of possible images

Put $W=\langle s^4,s^3t,st^3,t^4\rangle$, and let $\epsilon$ extract the coefficient of $s^2t^2$ on all binary quartics. Suppose $\tau\ne0$. For $j\le d+1$ we have
$$
F_j(h)\subseteq
\operatorname{im}\big(H^0(H,\mathcal O_H(d+1-j))\to H^0(D_h,\mathcal O_{D_h}(d+1-j))\big)^\perp.
\tag{1}
$$
The pairing is the trace on $\omega_{D_h}=\omega_C(1)|_{D_h}$ using the equation $h$ for adjunction. Scaling $h$ scales the trace and leaves orthogonality unchanged. Indeed, multiply a plane equation through $Y_h$ up to degree $d+1$ and take its value on $X\cap H$. The boundary to $H^1(\mathcal O_X(d))$ is zero because the polynomial lifts. By naturality it is the trace of the value in the added layer times $\tau$.

The length-four scheme $D_h$ has plane Hilbert function $1,3,4,4,\ldots$ for every $h$. Linear forms give $W/kh$ and all binary octics are products in the linear span of $W\cdot W$. Hence the bounds in degrees $\le d-1,d,d+1,d+2$ are $0,1,3,4$. On every CI they are attained by residual duality, since $Y_h$ is residual to $D_h$ in $X\cap H$. All later images are full as well.

In degree $d$, the boundary
$$
\partial_h:H^0(\omega_C|_{D_h})\hookrightarrow H^1(\omega_C(-1))=H^0(\mathcal O_C(1))^*
$$
identifies the allowed line with $k\epsilon$. On the dual space $\mathbf P(W)$ the universal divisor sequence puts the target in $H^1(\omega_C(-1))\otimes\mathcal O(-1)$. Thus the allowed line is $k\epsilon\otimes\mathcal O(-1)$. In degree $d+1$ the trace kernel is the constant rank-three bundle $H^0(\omega_C(1))\otimes\mathcal O$, the binary quadratics restricted to $D_h$. Its restriction is injective since $\deg\omega_C(1)=2<4$.

## 2. The ruling seen by the filtration

Write
$$
h=s^3 A_h+t^3 B_h,\qquad
A_h=h_0s+h_1t,\quad B_h=h_2s+h_3t.
$$
In the identification $\omega_C=\mathcal O_{\mathbf P^1}(-2)$, a generator of the allowed line is
$$
\sigma_h=B_h/s^3=-A_h/t^3\quad\text{on }D_h .
\tag{2}
$$
The two formulas agree where both are defined. Their difference before restriction is $h/(s^3t^3)$, so the boundary is the class $1/(s^3t^3)$, dual to $s^2t^2$ up to orientation. This calculation is regular across all collisions. For $h=z$ it gives $-y$ on $k[y]/y^4$ in the earlier frame.

On the quadric $Q=(zw-xy=0)$, the point of $C$ is the tensor $(s^3,t^3)\otimes(s,t)$. Varying the first factor traces the trisecant ruling. At a point of $D_h$, (2) vanishes precisely when the corresponding ruling lies in $H$. For a second linear form $k$,
$$
k\sigma_h=(B_h A_k-A_h B_k)|_{D_h}.
\tag{3}
$$
Thus the multiplication image inside the three quadratics is $A_h H^0(\mathcal O_{\mathbf P^1}(1))+B_h H^0(\mathcal O_{\mathbf P^1}(1))$. Its determinant degenerates on
$$
Q^\vee=(h_0h_3-h_1h_2=0).
$$
Indeed modulo $kh$ the multiplication map has domain $(W/\mathcal O(-1))\otimes\mathcal O(-1)=T_{\mathbf P(W)}(-2)$, whose determinant is $\mathcal O(-2)$. The target is trivial of rank three. Since the map is an isomorphism for independent $A_h,B_h$, its determinant cuts out exactly the reduced dual quadric.

On $Q^\vee$ write $h=(\alpha s^3+\beta t^3)L$. The image is the space of quadratics divisible by $L$. The missing quotient is evaluation at $L=0$, the point remaining after subtracting the trisecant divisor. This is a divisor subtraction even if the point coincides with one of the other three. The line $k\sigma_h$ vanishes there with length one. The cokernel on the dual quadric is the pullback of $\mathcal O(2)$ from the factor parametrizing $L$.

## 3. One global lift versus separate lifts

Write
$$
M_j=H^1(\mathbf P^3,I_Y(j)),\qquad
c_j=H^1(q(j)):M_j\longrightarrow H^1(T(j)).
$$
The space $M_j$ is the space of sections on $Y$ modulo ambient forms. There is an exact formula for **any** $q$:
$$
\partial_h F_j(h)=c_{j-1}\big(\ker[h:M_{j-1}\to M_j]\big).
\tag{4}
$$
Here $\partial_h$ is the boundary from $T(j)|_{D_h}$ to $H^1(T(j-1))$. More precisely, the part in its kernel is the restriction of the global image $qH^0(I_Y(j))$ **together with** any images of plane equations whose boundary lies in $\ker c_{j-1}$. For $j=d$ the boundary is injective. Formula (4) follows by mapping the hyperplane exact sequence of $I_Y$ to that of $T$. It measures exactly when the allowed first line is actually present.

Under $\tau\ne0$, $c_d=0$ by the long exact sequence of $I_X\to I_Y\to T$. Hence $c_{d-1}$ takes values in $k\epsilon$, since multiplication by every linear form kills its image. The following is the simultaneous test:
$$
\boxed{\epsilon\in c_{d-1}\left(\ker\left[M_{d-1}\xrightarrow{(z,x,y,w)}M_d^{\oplus4}\right]\right).}
\tag{5}
$$
It is equivalent to the existence of a family of degree-$d$ plane equations through $Y_h$ lifting $\sigma_h$ **linearly in $h$**. To see this, represent a class $v$ in (5) by a section $u$ of $\mathcal O_Y(d-1)$. Choose ambient forms $P_i$ of degree $d$ lifting $x_i u$ for the four coordinates. Then $P_h=\sum h_iP_i$ restricts to zero on $Y_h$, and (4) gives $q_h(P_h)=\sigma_h$ after fixing signs. Conversely, for such a linear family, evaluation at a point of $Y$ gives a linear functional in $h$ vanishing on its incidence hyperplane. Scheme-theoretically this follows by restricting the universal equation to $Y\times\mathbf P(W)$ and dividing by $h$ there. The incidence over $Y$ is a projective bundle, and vanishing on every plane fiber implies vanishing on the incidence because the projection to the plane space is finite flat. The quotient is pulled back from a section $u$ on $Y$. A linear family specified only modulo $h$ has ambient linear representatives by $H^1(\mathbf P(W),\mathcal O)=0$ applied to the universal plane sequence twisted by $\mathcal O(1)$. This recovers (5).

On an actual CI, $M_{d-1}$ is one-dimensional and $M_d=0$ by the incoming-layer calculation, so (5) holds. Separate nonzero images in (4) allow different classes for different planes. The simultaneous test checks a single common class.

**How the missing quadratic is supplied.** The forms
$$
kP_h-hP_k\in H^0(I_Y(d+1))
$$
map by $q$ to $B_h A_k-A_h B_k$. This is true on $D_h$ by (3) and hence globally by injectivity of restriction for quadratics. Taking all pairs spans the three quadratics, including the missing value on each tangent plane. Their products by ambient linear forms span all binary sextics. These restrict surjectively to every $D_h$. Consequently (5) and $\tau\ne0$ give the entire maximal image filtration simultaneously. This explains why the rank-two multiplication on tangent planes by itself creates no contradiction.

The Euler sequence gives another formulation. The four forms $P_i$ represent a section of $T_{\mathbf P^3}(d-1)\otimes I_Y$. Its image by $q$ must generate
$$
H^0(C,T_{\mathbf P^3}|_C\otimes\omega_C(-1))=k.
$$
Indeed the restricted Euler sequence identifies this space with $k\epsilon$. The line in the tangent bundle is exactly the direction of the trisecant ruling, since that tangent line subbundle has degree six and $\omega_C(-1)$ has degree minus six. Thus the obstruction in (5) is lifting that direction through the whole predecessor. Failure of (5) on the surviving locus forces the earlier equation.

## 4. A numerical comparison of the global sections

Here impose the CI Hilbert polynomial as well as the surviving hypotheses. This is necessary for any realization. Put
$$
N_j=\ker c_j,\qquad r=\min\{i:H^0(I_Y(i))\ne0\}.
$$
For $j\le d$, $H^0(T(j))=0$, so $N_j=H^1(I_X(j))$. In particular these are precisely the nonambient section classes on $Y$ that lift to $X$. They can be read on any plane pencil with axis disjoint from $C$: the incidences over $X$ and $Y$ are their graphs over the pencil, and global sections on the swept family are just sections on the original curve. This computation uses the maps and their kernels in addition to the image flag.

The two complementary twists give
$$
\boxed{\dim N_{b-1}-\dim N_{a-3}
=\tfrac12(b-a+2)(a-r)(b-r).}
\tag{6}
$$
In particular positivity is equivalent to an earlier equation. Since a CI has $N_j=0$ in this range, a single nonzero class in $N_{b-1}$ is necessary and sufficient for the earlier equation under the stated hypotheses. Equivalently a single section of $\mathcal O_Y(b-1)$ that lifts to $X$ but has no ambient lift detects the failure. With $\Delta$ the left side of (6), the general binary rank is
$$
r=\frac{a+b-\sqrt{(b-a)^2+8\Delta/(b-a+2)}}{2}.
$$
 For $a\ge5$ one can use $M$ in place of $N$ at both twists: $c_d=0$ and the products of at least two linear forms span every corresponding binary degree on $C$, so $c_j=0$ for $j\le d-2$ by duality.

**Proof.** A normalized dualizing section gives an injection $\mathcal O_X\hookrightarrow\omega_X(-d)$ because it generates generically and $X$ is pure. Indeed it is nonzero on the added generic socle line. The finite cokernel has length zero by the Hilbert polynomial, so $X$ is subcanonical. Compare with a reference CI $X_0$ of the same type. By duality and equality of Euler characteristics, $h^0(\mathcal O_X(j))-h^0(\mathcal O_{X_0}(j))$ has the same value at $j=b-1$ and $d-j=a-3$. Subtracting the dimensions of the ambient images gives the difference in (6) as
$$
h^0(I_X(b-1))-h^0(I_X(a-3))-\dim S_{b-1-a},
$$
where $S$ is the polynomial ring in four variables, with zero negative pieces.

For completeness, if $X$ is not a CI, the earlier-equation reduction gives $r<a$. The normalized section gives a rank-two Serre bundle $0\to\mathcal O\to E\to I_X(a+b)\to0$. A least-degree equation lifts to a section of $E(r-a-b)$ having no divisorial zeros by minimality. Thus $0\to\mathcal O(a+b-r)\to E\to I_D(r)\to0$ for a subscheme of codimension at least two. Twisting shows $h^0(I_X(j))=\dim S_{j-r}$ for $j<a+b-r$. Here $I_X,I_Y$ have the same global equations through degree $b$ by negativity of $T(b)$. In the CI case $r=a$ and the same counts hold at the two relevant twists. Substituting gives
$$
\binom{b-r+2}{3}-\binom{a-r}{3}-\binom{b-a+2}{3},
$$
which expands to (6). This identity is a count of the global failure of ambient lifting. It does not assert independent information beyond the low-degree ideal dimensions.

## 5. Conclusion

A single global minimum quotient does not force an earlier equation, by the previous global graph examples. With the normalized residue, every image lies in the ruling filtration. With a common linear lift the images fill it on every plane. The image filtration then depends only on the original quartic and the shift. The nontrivial information is in which equations lift, their kernels, and how they multiply. Neither the dual quadric nor the common-lift calculation proves a universal rank drop for a surviving singleton. Such a theorem would settle the unrestricted characteristic-zero problem. [Djaljapayan, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1#page=1) reports the exclusion through smaller degree five.
