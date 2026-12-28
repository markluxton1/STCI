# A single endpoint test for the earlier equation

Work over an algebraically closed field of characteristic zero. Let
$$
C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{z,x,y,w},\qquad
4\le a\le b,\quad n=ab/4\in\mathbf Z.
$$
Write $Y$ for a pure predecessor of cycle $(n-1)[C]$. The test below uses the actual embedded endpoint algebra of $Y$. The construction and its proof are uniform in the transverse algebra.

## Inputs and scope

Use the preceding residue-rank reduction on its stated locus. The simple minimum quotient $I_Y\twoheadrightarrow\omega_C(4-a-b)$ defines $X$ by its kernel. The two shifted moments span the old generic moment space and the residue-one class has nonzero image in $H^1(\mathcal O_X(a+b-4))$. For the original graph pairing assume also that it is defined. The only global input needed is the dichotomy
$$
X\text{ is a CI of type }(a,b)
\quad\Longleftrightarrow\quad H^0(I_Y(a-1))=0.
\tag{1}
$$
On this locus both sides are equivalent to full binary rank. For a necessary condition on actual CIs, no prior reduction is needed.

The classical input is the [Davis–Geramita–Orecchia residual formula, Gold–Little–Schenck, Theorem 1.2](https://arxiv.org/pdf/math/0311129#page=3). It applies to mutually residual zero-dimensional subschemes of a projective complete intersection over an infinite field, including nonreduced schemes. The [crossed plane filtrations](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_endpoint_plane_filtrations.md) apply that theorem to different plane cuts. See also the project's [penultimate quotient](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) and [marked apolar criterion](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_apolar_realization.md).

## One plane and one ideal

Take $H=(z=0)$ and dehomogenize by $w=1$. Then $C\cap H$ has ideal
$$
J=(x-y^3,y^4)=(x-y^3,xy,x^2),\qquad \mathfrak m=(x,y).
$$
Set $A=\mathcal O(Y\cap H)$, a punctual algebra of length $ab-4$, $V=k[x,y]_{\le a-1}$ and
$$
K=\mathfrak m^{b-2}+(y^{b-4}).
$$
The symbols $x,y$ in $A$ retain their actual plane embedding. Consider multiplication on the ideal $KA$:
$$
\Phi_K: V\longrightarrow\operatorname{End}_k(KA),\qquad f\longmapsto f|_{KA}.
$$
Then on (1)
$$
\boxed{H^0(I_Y(a-1))\ne0\quad\Longleftrightarrow\quad\ker\Phi_K\ne0.}
\tag{2}
$$
One can replace $K$ by any larger ideal, in particular $\mathfrak m^{b-4}$ or the unit ideal. Equivalently it suffices to keep the images of polynomials in $A/\operatorname{Ann}_A(KA)$. In particular the numerical inequality
$$
\dim_k A/\operatorname{Ann}_A(KA)<\binom{a+1}{2}
$$
alone forces the earlier equation. Equality or larger dimension still requires the embedded evaluation test. At the other endpoint exchange $z,w$ and $x,y$. Either endpoint alone decides the question.

**Global to plane.** A least-degree surface through $Y$ cannot contain $H$ as a component because $z$ is a nonzerodivisor on $Y$. Its restriction is nonzero, and multiplying up in the plane gives the required element of $V$ annihilating all of $A$.

**Plane to global.** By (1) it suffices to prove injectivity on an actual CI. Put $\Gamma=X\cap H$, with affine ring $R$. It is a plane CI of degrees $a,b$ supported at the origin. The kernel of $R\to A$ is annihilated by $J$ and has length four, by the exact sequence cutting off the last layer and regularity of $z$ on $Y$. Since $R$ is Artin Gorenstein, $\operatorname{Ann}_R(J)$ has length $\dim R/J=4$. Hence the kernel is exactly this annihilator.

For any ideal $L$ supported at the origin or equal to the unit ideal, $fLA=0$ means $fLJ=0$ in $R$. Let $B_L\subset\Gamma$ have ring $R/LJ$, and take its residual in $\Gamma$. The forms under consideration are precisely those through this residual. There are no equations of $\Gamma$ below degree $a$. The residual formula with complementary degree $(a+b-3)-(a-1)=b-2$ therefore gives
$$
\dim\ker\Phi_L=h^1(H,I_{B_L/H}(b-2)).
\tag{3}
$$
For $L=K$ every class in $k[x,y]/KJ$ has a representative of degree at most $b-2$. Indeed
$$
y^{b-1}=xy^{b-4},\qquad y^b=0,\qquad
x\mathfrak m^{b-2}=y^3\mathfrak m^{b-2}=0
$$
where the last equality of ideals follows because any monomial of degree at least $b+1$ containing $x$ lies in $(x^2,xy)\mathfrak m^{b-2}$, and pure powers there vanish by $y^b=0$. Thus degree $b-2$ interpolates on $B_K$, proving (2).

## The sharp cutoff for ordinary powers

Write $U_t=\ker\Phi_{\mathfrak m^t}$. For every actual CI,
$$
U_{b-4}=0,\qquad
\dim U_{b-3}=\begin{cases}
1&\text{if }\operatorname{length}(X\cap\ell)=b,\\
0&\text{otherwise},
\end{cases}
\quad \ell=(z=x=0).
\tag{4}
$$
Here $\ell$ is the tangent line to $C$ at this endpoint. Indeed modulo $\mathfrak m^{b-3}J$ the only possible missing monomial in degree $\le b-2$ interpolation is $y^{b-1}$. The relations reduce $y^b$ to $xy^{b-3}$, kill $y^{b+1}$ and kill every monomial of degree at least $b-1$ containing $x$. The coefficient of $y^{b-1}$ upon setting $x=0$ annihilates the ideal and all polynomials of degree $\le b-2$. It descends through the further quotient by $I_\Gamma$ exactly when all equations of $\Gamma$ on $\ell$ vanish to order at least $b$. If one has smaller order, multiplication by a power of $y$ supplies a relation with nonzero missing coefficient. The line intersection has length at most $b$ because the two restricted equations cannot both vanish identically. Now use (3).

When this exception occurs, some degree-$a$ plane equation is $x f$. For $a<b$ the degree-$a$ equation restricts identically to zero on $\ell$, and for $a=b$ the two restrictions have a linear combination that does so. The other equation restricts to a nonzero multiple of $y^b$. Consequently $xf=y^bf=0$ in $R$, giving $f\mathfrak m^{b-3}J=0$. This $f$ spans the exception. It is detected by $y^{b-4}f\ne0$ in $A$ by (2) for the ordinary power $b-4$ and $xf=0$.

Sharpness here is for plane CI data containing the fixed four-jet. The example $R=k[x,y]/(x^a,y^b)$ has $J$ as the ideal of that jet in $R$, and $f=x^{a-1}$ gives the exception. No global singleton CI is asserted.

## Support alone cannot force an earlier equation

There are genuine global pure singleton thickenings with no earlier equation, even with $U_{b-3}=0$ at both ends, for all $5\le a\le b$ as above. They deliberately omit the prescribed minimum quotient.

Choose a sufficiently high degree smooth surface $S$ containing $C$ with the following local equation jet at $p_\infty$, and its reflected jet at $p_0$:
$$
(x-y^3)-(y^4-z)y^{a-4}\pmod{(x,y,z)^{ab+1}}.
$$
These jets belong to $I_C$ and have nonzero differential. For existence, restriction to the two finite jets is surjective for high twists by Serre vanishing applied to its kernel. The subsystem with zero jets generates $I_C$ away from the two points in sufficiently high degree. Bertini gives smoothness off $C$, and a singularity at a specified other point of $C$ imposes two independent conormal conditions. Their incidence over the curve has positive codimension. This proves existence with both jets simultaneously.

Take $Y=(n-1)C$ as a Cartier divisor on $S$. Locally on $S$ the function $z-y^4$ cuts out $C$ since the two equations have independent differentials there and contain the smooth curve. Hence
$$
A=k[y]/(y^{ab-4}),\qquad x=y^3+y^a.
$$
In particular $\mathfrak m A=(y)$. The test for $U_{b-3}$ is injectivity of substitution on $V$ modulo $y^{ab-b-1}$. The highest exponents $ai+j$ of $(y^3+y^a)^iy^j$, $i+j\le a-1$, are distinct. For $b>a$ they all lie below the cutoff. For $b=a$ only $x^{a-1}$ loses its highest term. Its next term has exponent $a(a-2)+3$, still below $a(a-1)-1$ for $a\ge5$ and above every other leading exponent, with coefficient $a-1\ne0$. Thus injectivity persists. The two endpoint tests hold on the same global thickening.

For $s=\deg S$ large, $I_Y/I_C I_Y$ contains the surface subline of degree $-4s$, with line quotient of degree $-(n-1)(14-4s)$ by adjunction. Its minimum splitting degree is at most $-4s<14-4(a+b)$, and there is no surjection to the required line since only the surface subline can map nontrivially to it and any such map has zeros. These examples are outside (1).

## What is unresolved

The remaining assertion would be that the operators $x^i y^j$ for $i+j<a$ are linearly dependent on $KA$ for every singleton satisfying the global quotient, cyclicity and residue hypotheses. Thus purity, the support and the multiplicity do not force dependence even when we test both endpoints of the same curve. The geometric restriction still needed must use the extra global hypotheses. No classification of transverse local algebras is used in the criterion.
