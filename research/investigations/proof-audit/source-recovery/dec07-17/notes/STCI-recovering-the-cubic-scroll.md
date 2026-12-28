# Recovering the cubic scroll from the quartic–quintic intersection

**Research note • 17 December 2026**
Work over an algebraically closed field of characteristic zero. All constructions concern embedded curves in projective three-space. Statements about parametrizing pencils below concern geometric points and reduced closures.

**Result.** The embedded reduced union $Y=C_+\cup C_-$ determines a line, a distinguished conic and an isomorphism between them in the space of quartic equations. The joining lines sweep a smooth cubic scroll. Exactly two rulings have a fixed cubic factor. Every other ruling is a proper complete-intersection pencil with cycle $2[C_+]+2[C_-]$, and every such pencil occurs. The original $(4,5)$ quartic identifies the parameter line of the scroll with the heavier component. Trying the identical identification on the lighter component gives a different conic.

## Starting point and scope

Use $[z:x:y:w]$ and write
$$
C_\epsilon=[s^4:s^3t:st^3:\epsilon t^4],\qquad
Q_\epsilon=xy-\epsilon zw,\qquad \epsilon=\pm1.
$$
Write $Q_\epsilon$ for either the form or its surface according to context. Put
$$
H=z^2y-x^3,\qquad J=y^3-xw^2,\qquad D=Q_+Q_-=x^2y^2-z^2w^2.
$$
The source $Z$ is the intersection of
$$
F_{45}=D+zH-wJ,\qquad G_{45}=(x^2+yw)H+(y^2+zx)J.
$$
Its cycle is $3[C_+]+2[C_-]$ by [R-0089](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_nonzero_first_moment.md). We may recover $Y$ directly by reduction. [R-0106](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/opposite_sign_quartic_union_canonical_module.md) gives the saturated ideal $I_Y=(H,J,D)$, its Hilbert–Burch resolution and the residual line $L=V(x,y)$ of the cubic pencil. In particular there is no quadric containing $Y$ and
$$
W=I_Y(3)=\langle H,J\rangle,\qquad I_Y(4)=S_1W\oplus kD
$$
where $S_i$ denotes the degree-$i$ forms in the ambient space. Each component has its own unique quadric, which specifies the line $kD$ independently of coordinates.

The [existing classification of quartic pencils](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/quartic_chow_pencils.md) determines the equations of the target family. The question here is how to find the family from the source without putting those equations into the construction. Sections 1–3 construct it, §4 proves exhaustiveness, and §5 connects it to symmetric presentations. The broader problem of excluding a single curve in arbitrary degrees remains open.

## 1. Two pairings from the first normal behavior of the cubic pencil

Let $U=I_L(1)$ be the pencil of planes through the residual line. The first normal restriction along $L$ gives a canonical map
$$
j:W\longrightarrow U\otimes H^0(L,\mathcal O_L(2)).
$$
In coordinates this amounts to working modulo $(x,y)^2$,
$$
j(H)=y\otimes z^2,\qquad j(J)=-x\otimes w^2.
$$
In particular a general member has a tangent plane varying along $L$. Exactly two have a constant tangent plane at general points of $L$, because $z^2,w^2$ are independent. The two decomposable tensors recover the unordered pairs $(H,y),(J,x)$ up to individual scalar factors. Geometrically, $H$ goes with the plane $y=0$, and $J$ goes with $x=0$.

Multiply the paired forms, then cross the pairings and add the product of the two component quadrics. This constructs
$$
\Lambda=\mathbf P\langle yH,xJ\rangle,\qquad
\Pi=\mathbf P\langle -xH,D,yJ\rangle.
$$
The disjoint line and plane span a projective four-space. This follows from the absence of degree-four syzygies in the given resolution. In particular the distinguished plane is independent of any choice of a complement to the cubic multiples in $I_Y(4)$.

## 2. First-order contact constructs the conic

Use completely free members of the line and plane,
$$
A=u\,xJ-v\,yH,\qquad B=dD-a\,xH+b\,yJ.
$$
At the generic point of either component, $H,J$ are a basis of the conormal space. Two equations giving a double intersection there must have dependent first normal classes. Conversely dependence gives length at least two there whenever the intersection is proper.

The identities
$$
xD=z^2J-y^2H,\qquad yD=x^2J-w^2H
$$
follow from the cubic linkage. Set $z=1,\ x=r,\ y=r^3,\ w=\epsilon r^4$. The determinant in the frame $H,J$ is
$$
\begin{vmatrix}
-vr^3 & ur\\
-ar-dr^5 & br^3+d/r
\end{vmatrix}
=(ua-vd)r^2+(ud-vb)r^6.
$$
Thus contact on either one of the two components forces contact on both, for this line and plane. The equations $ua=vd,\ ud=vb$ have the unique projective solution
$$
\boxed{[a:d:b]=[v^2:uv:u^2].}
$$
They recover both the conic $ab=d^2$ and its matching with the line. The union of the joins is the classical smooth rational normal scroll $S(1,2)$ in $\mathbf P^4$. See [Harris–Roth–Starr, §5.1, descriptions (3)–(4)](https://www.math.stonybrook.edu/~jstarr/papers/ajc1.pdf#page=10). The scroll lives in the space of quartic **equations**. Its points represent surfaces in $\mathbf P^3$ and its ruling lines represent pencils of surfaces.

For $uv\ne0$, set $\lambda=v/u$. Normalize the two generators separately to obtain
$$
A_\lambda=xJ-\lambda yH,\qquad B_\lambda=D-\lambda xH+\lambda^{-1}yJ.
$$
The identity
$$
x^2 B_\lambda=(z^2+\lambda^{-1}xy)A_\lambda+\lambda H^2
$$
makes the ideal $(A_\lambda,H^2)$ on $x\ne0$. Its support there is $H=J=0$ and the two generic lengths are exactly two. On $x=0$ the equations reduce to $-\lambda z^2y^2$ and $-z^2w^2+\lambda^{-1}y^4$, giving only the two endpoints. This proves properness. The resulting CI is pure. At $u=0$ the whole pencil contains the cubic $H$, and at $v=0$ it contains $J$. These are the two excluded rulings.

## 3. How the original quartic labels the scroll

The degree-four part of $I_Z$ is one-dimensional. Choose any representative of its quartic line, and normalize a candidate $B$ in $\Pi$ by $B|_L=F_{45}|_L$. In the displayed coordinates this means $d=1$. The normalization works because the other two generators of $\Pi$ vanish along $L$ and $D|_L=-z^2w^2$. Scaling the original quartic scales the entire matching problem.

Through the point of parameter $r=t/s\ne0,\infty$ on $C_\epsilon$, take the line of the ruling on $Q_\epsilon$ meeting $C_\epsilon$ in degree one,
$$
R_{\epsilon,r}:\quad x=rz,\qquad w=\epsilon r y.
$$
This choice of ruling is intrinsic from the bidegree of $C_\epsilon$. Along this line the two cubics restrict to
$$
H=z^2(y-r^3z),\qquad J=y^2(y-r^3z).
$$
The restrictions of $xH$ and $yJ$ are therefore independent. Since $D$ vanishes on $Q_\epsilon$, equality of the actual restrictions $B|_{R_{\epsilon,r}}=F_{45}|_{R_{\epsilon,r}}$ fixes
$$
a=-1/r,\qquad b=-\epsilon r,\qquad ab=\epsilon.
$$

| Ruling chosen on | Locus of matching quartics | Consequence |
|---|---|---|
| Heavier $Q_+$ component | $ab=d^2$ | Precisely the conic from first normal contact |
| Lighter $Q_-$ component | $ab=-d^2$ | Interior members fail the preceding contact equations |

Both conics have the same two boundary points and the same tangent at each. The signs distinguish their interiors. The heavier component gives the projectivity $r\mapsto\lambda=-1/r$ to the parameter line of the scroll. It extends across the two endpoints by assigning the two exceptional rulings. At an endpoint one uses this extension, since the restriction test alone loses rank there.

For the full fixed-cycle fiber, [R-0147](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_ideal_fiber.md) writes the original quartic as $D+\kappa zH-\kappa^{-1}wJ$. The same argument gives $a=-\kappa/r,\ b=-\epsilon r/\kappa$. Thus both conics stay fixed while the identification of $C_+$ with the ruling parameter changes.

The agreement with the original triple is visible independently. Let $R$ be residual to $Y$ in $Z$. In the normalized case the extra quotient $I_Y/I_R$ of R-0147 sends $H,J,D$ to $s,-t,-(s^5+t^5)$. Applying it to the target pair gives
$$
\rho(A_\lambda)=-s^2t^2(s+\lambda t),\qquad
\rho(B_\lambda)=-(s^4+\lambda^{-1}t^4)(s+\lambda t).
$$
After removing $s+\lambda t$, the two remaining forms have no common zero. Thus the base point of the projected pencil is exactly $[-\lambda:1]$, the point obtained using the ruling. The original five marked points $r^5=-1$ correspond to $\lambda^5=1$. No single interior ruling is distinguished by the whole source. Indeed the source symmetry $[z:x:y:w]\mapsto[z:\xi x:\xi^3y:\xi^4 w]$, $\xi^5=1$, acts by pullback as $\lambda\mapsto\xi^{-4}\lambda$.

## 4. Why this construction finds every proper pencil of cycle $2Y$

This argument uses the length-two schemes on the residual line. It gives an independent way to discover $\Lambda$ without having chosen either of the two product pairings.

Let $A,B$ be an arbitrary proper quartic pencil with cycle $2Y=2[C_+]+2[C_-]$. Both belong to $I_Y(4)$. They cannot both be in $S_1W$, since then their intersection would contain $L$. Thus a unique member up to scalar lies in $S_1W$. Choose generators
$$
A=lH+mJ,\qquad B=D+nH+pJ
$$
with $l,m,n,p$ linear forms. In the following quotient the wedges are of **first conormal classes**. On the dense open where $H,J$ give a frame, dependence of $A,B$ gives
$$
q_A=\frac{A\wedge D}{H\wedge J}=mn-lp.
$$
In particular this rational section agrees with an ambient quadric on both components. Such an extension is unique because $I_Y(2)=0$. The two syzygies from §2 give, on $Y$,
$$
xq_A=lz^2+my^2,\qquad yq_A=lx^2+mw^2.
$$
The identities hold through the endpoints by reducedness, using the extension on the left.

At $p_0$, use $z=1$ and reduce the first identity modulo $x$ on $Y$. What remains is $y=0,\ w^2=0$, the length-two subscheme of $L$ at $p_0$. Hence $l$ vanishes on this subscheme. A linear form on a line vanishing to order two vanishes identically. At $p_\infty$, use $w=1$ and reduce the second identity modulo $y$. Now $x=0,\ z^2=0$, so $m$ vanishes on all of $L$ as well.

Write $l=\alpha x+\beta y,\ m=\gamma x+\delta y$. Using the two syzygies on $Y$ gives
$$
q_A=\alpha z^2+\beta x^2+\gamma y^2+\delta w^2.
$$
By uniqueness this is the ambient quadric $mn-lp$. The latter vanishes on $L$, so $\alpha=\delta=0$. This forces $A\in\langle yH,xJ\rangle$. If either remaining coefficient were zero, the expression $mn-lp$ would be divisible by $x$ or $y$ but the displayed quadric would be a nonzero multiple of the square of the other variable. Thus $\beta\gamma\ne0$.

Rescale $A$ so $m=x,\ l=-\lambda y$. The quadric equation becomes
$$
xn+\lambda yp=-\lambda x^2+y^2.
$$
Its solutions differ from $(n,p)=(-\lambda x,\lambda^{-1}y)$ by the linear syzygy $c(-\lambda y,x)$. This merely adds $cA$ to $B$. The resulting pencil is exactly the one found in §2. The argument requires no sign-invariance hypothesis on the unknown pencil.

## 5. The quadric nets and the symmetric presentation

A second construction explains the role of the net of quadrics. In characteristic different from two, the converse of [Casnati–Catanese, *Quadratic sheaves and self-linkage*, Theorem 2.4](https://arxiv.org/pdf/math/0106104#page=9) produces a self-linkage for a pure codimension-two subscheme with the stated symmetric ideal presentation, using the symmetric determinant and its bordered determinant. In $\mathbf P^3$ the theorem has no additional parity condition. For the local counterpart see [Kleiman–Ulrich, Lemma 2.5 and Theorem 2.6](https://arxiv.org/pdf/alg-geom/9509005#page=10).

Put $e=(y,-x)^t$ and $k=(x,y)^t$. Look for a symmetric matrix $M$ of quadrics for which $Me$ is an ordered basis of the cubic pencil. If $Me=(\alpha H+\beta J,\gamma H+\delta J)^t$, comparing coefficients modulo $(x,y)^2$ makes the off-diagonal entry on $L$ equal to both $\beta w^2$ and $\gamma z^2$. Thus $\beta=\gamma=0$. This is the same pairing of cubics and planes found in §1.

For $Me=(vH,uJ)^t$ one symmetric lift is
$$
M_{u,v}=
\begin{pmatrix}
vz^2+uxy & vx^2+uy^2\\
vx^2+uy^2 & uw^2+vxy
\end{pmatrix}.
$$
The two determinants recover the ruling without any division by parameters,
$$
\det\begin{pmatrix}0&k^t\\k&M_{u,v}\end{pmatrix}
=-e^tM_{u,v}e=u xJ-v yH,\qquad
-\det M_{u,v}=uvD-v^2xH+u^2 yJ .
$$
For $uv\ne0$ the maximal minors of the matrix with first row $k^t$ and remaining block $M_{u,v}$ generate $(H,J,D)$. Hilbert–Burch gives the required exact presentation with source $\mathcal O(-5)^2$ and target $\mathcal O(-4)\oplus\mathcal O(-3)^2$. Thus the two quartics self-link $Y$. The first proof in §2 also verifies the cycle and properness directly.

The only freedom in a symmetric lift is adding $c\,kk^t$ for a scalar $c$. Indeed a row annihilating $e$ is a multiple of $k^t$, and symmetry forces the two linear multiples to be $cx,cy$. This changes the determinant by a multiple of the bordered determinant and leaves the pencil unchanged. The choice whose determinant lies in $\Pi$ is unique. Its entries span the associated net of quadrics. See also the [geometry of the nodal quartic and its double cover](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/quartic_exceptional_carrier_geometry.md).

## What survives the calculation

The first normal map along the residual line explains why a one-parameter family is possible. The ratio of conormal determinants explains why this family exhausts the smaller pencils. Matching along the quadric rulings explains what the original scheme contributes beyond the reduced union. The resulting smaller schemes are rebuilt on $Y$. They need not be subschemes of the original intersection.

This is a reconstruction for the opposite pair. It uses the residual line, the independent quadratic coefficients on it, and the two endpoint schemes. No general rule asserting the existence of a balanced subcycle, a residual line, or a smaller complete intersection in other degrees follows from it.
