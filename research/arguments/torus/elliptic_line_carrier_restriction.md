# Restriction from the reversed quartic carriers to the spectral cusp

On each carrier in the reversed quartic family, a plane section
receives a finite map from the marked spectral cusp. Pulling back an
actual mate gives its weighted spectral divisor whenever the entire
cycle consists of translated quartics. On the fixed member in the
[Weierstrass line family](elliptic_line_and_translated_quartics.md#one-line-and-one-quartic-surface),
the same map identifies the residual Cartier contribution from \(8L\).
Work over an algebraically closed field of characteristic zero.

## Restricting an actual mate to the spectral cusp

Write \(G_\beta=y^4+\beta xyw^2-zw^3\) for \(\beta\in k\),
\(L=V(y,w)\), and \(q=xy/(zw)\).
The reversal \((z,x,y,w)\mapsto(w,y,x,z)\) preserves \(q\) and sends
the [carrier \(F_\beta\)](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
to \(G_\beta\). Use the plane section \(H_{\beta,a}=V(G_\beta,x-az)\)
with \(a\ne0\). In the chart \(z=1\), its normalization with coordinate
\(t=1/q\) is
\[
 (y,w)=\bigl(a^3t^2(t-\beta),\ a^4t^3(t-\beta)\bigr).
\]
Scaling \(y,w\) by \(a^{-3},a^{-4}\) identifies \(H_{\beta,a}\) with
the integral plane quartic \(\Gamma_\beta\) in the
[relative conductor calculation](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#3-the-relative-picard-interpretation).
Since both coordinate functions lie in \(k[t^2,t^3]\), the normalization
factors through \(\nu:E\to H_{\beta,a}\), where \(E\) is the marked
spectral cusp. For \(\beta\ne0\), the marks \(t=0,\beta\) both map to
\(L\cap H_{\beta,a}\). At \(\beta=0\) they coalesce to a single
normalization point, with orders three and four for \(y,w\).
On the smooth \(q\)-chart the map is
\[
 [q^4:aq^4:a^3q(1-\beta q):a^4(1-\beta q)] .
\]
It sends \(O\) at \(q=0\) to \(p_w=[0:0:0:1]\). That point is smooth on
\(H_{\beta,a}\) since the \(z\)-derivative of its plane equation at \(p_w\)
is nonzero. The section \(z\), and therefore \(x=az\), has order four there.

Let \(F_b\) be any homogeneous mate of degree \(b>0\) such that the proper
CI \(V(G_\beta,F_b)\) has entire cycle \(\sum_i n_i[C_i]\) of translated
quartics. Degree gives \(\sum_i n_i=b\). On \(E\), consider the
rational function \(F_b/x^b\) pulled back via \(\nu\). It is a unit at
every mark over \(L\cap H_{\beta,a}=[1:a:0:0]\), since that point lies
off the CI.
The plane cuts each translated quartic in one transverse torus point
and three copies of \(p_w\). Cartier intersection with the CI cycle
therefore gives the actual multiplicity \(n_i\) at each torus point and
length \(3b\) at \(p_w\). The map \(\nu\) is an isomorphism at those
points. In particular, the order of the ratio at \(O\) is \(3b-4b=-b\).
Thus for \(\mathcal D=\sum_i n_iP(q_i)\) on the spectral cusp,
\[
             \operatorname{div}_{E}(F_b/x^b)=\mathcal D-bO .
\]
The restriction depends only on the mate modulo \(G_\beta\). The
trace of multiplication by \(q\) on the finite torus part of the
actual plane section is \(\sum_i n_iq_i\). At each local block,
\(q-q_i\) acts nilpotently and the block length is \(n_i\).
The divisor relation on \(E\) makes this trace vanish, including on
repeated supports. The [plane-section multiplicities](chow_endpoint_coordinate_geometry.md#the-homogeneous-restriction-map-weight-systems-and-plane-section-geometry)
hold for general translated CI cycles. The
[one sign-eigen equation theorem](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient)
already gives moment vanishing in this scope. The
[relative mate calculation](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
also classifies the invariant mate chart, which imposes the full
carrier-dependent conductor conditions. Here \(\nu\) is supplied by
the plane sections of the \(G_\beta\) family. The
[quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
shows that a transfer giving the same principal spectral divisor
cannot hold for arbitrary carriers.

## The full quintic weight space and the residual jet

Set \(G=G_{-1}\) and \(H_a=H_{-1,a}\) for the rest of the calculation.
Under intrinsic weights \((0,1,3,4)\) on \((z,x,y,w)\), the degree-five
weight-11 mate space is
\[
 F=A z^2 y w^2+B x^3w^2+C zxy^2w+D x^2y^3.
\]
Since \(G\) has weight 12, restriction is injective on this mate space.
On the torus
put \(r=y^4/(zw^3)=q+1\) on \(G\). Then
\[
 \frac{F}{x^3w^2}
 =\frac{Bq^3+(A+Cq+Dq^2)r}{q^3},\qquad
 p(q)=(B+D)q^3+(C+D)q^2+(A+C)q+A .
\]
The map from coefficients of \(F\) to coefficients of \(p\) is a linear
isomorphism, solving successively for \(A,C,D,B\) from constant term
through leading term. Work on \(AB(B+D)\ne0\). This exactly ensures
that all three roots, counted with multiplicity, are finite with
\(q\ne0,-1\), since \(p(0)=A\) and \(p(-1)=-B\). The torus product
description gives their lengths as the weights of the translated
quartics, including repeated marks.

The only additional curve is \(L\). On \(w=0\), the equation of \(G\)
forces \(y=0\). On \(x=0\) away from boundary intersections the term
with coefficient \(A\) excludes the corresponding curve on \(G\).
On \(y=0\) with \(w\ne0\), \(G\) forces \(z=0\), and the term with
coefficient \(B\) excludes \(V(y,z)\). On \(z=0\) with \(yw\ne0\),
the relation \(y^3=xw^2\) reduces \(F\) to \((B+D)x^3w^2\).
The torus calculation and these boundary restrictions show properness.
Degree exhaustion gives multiplicity eight for \(L\).

At the generic point of \(L\), put \(z=1\), \(x=a\in k(L)^\times\).
In the actual transverse quotient by \(F,G\), let \(\mathfrak m\) be
the maximal ideal generated by \(y,w\). Modulo \(\mathfrak m^4\) one has
\[
 w^2=c\,y^2w+d\,y^3,\qquad
 c=-\frac{C}{Ba^2},\qquad d=-\frac{D}{Ba}.
\]
Indeed the quadratic term of \(F\) is \(Ba^3 w^2\), and the cubic
term of \(G\) is \(-(ay+w)w^2\). The latter imposes no new relation
modulo \(\mathfrak m^4\) after using \(F\), and \(y^2w,y^3\) are
independent in \(\mathfrak m^3/\mathfrak m^4\). It follows that the
moment of the translated part is recovered from the framed embedded
jet by
\[
 M_1=-\frac{C+D}{B+D}=\frac{a^2c+ad}{1-ad}.
\]
Here \(a,y,w\) are specified by the ambient coordinates. The equality
reads a relation in the actual ideal, independently of its
generators, and uses its embedding to distinguish the indicated
monomials. Varying \(A/B\) with the other ratios fixed changes the
spectral cubic by a multiple of \(q+1\) after scaling \(B\) to one,
leaving the framed third jet and the moment unchanged. The
Weierstrass family has \((A,B,C,D)=(1,-1,-(\delta+\lambda),-\lambda)\),
so on the nodal branch this jet gives \(M_1=-\delta\).

## The Cartier correction at the cusp

On \(E\) the same quotient is
\[
 f(t)=\frac{F}{x^3w^2}=(B+D)+(C+D)t+(A+C)t^2+At^3 .
\]
It is a unit at \(t=-1\) with value \(B\). At \(t=\infty\) it has
a pole of order three at \(O\). At \(t=0\) it is a normalization
unit with value \(B+D\). Thus its principal Cartier divisor on \(E\)
is \(\mathcal D-3O+\Delta\), where \(\Delta\) is supported at the cusp,
is represented there by the germ of \(f\), and has zero normalization
degree. The additive local symbol on the normalization is
\[
 \operatorname{Res}_{t=0}\!\left(q\,\frac{df}{f}\right)
   =\frac{f'(0)}{f(0)}=-M_1 .
\]
Each torus root of multiplicity \(n_i\) contributes \(n_i q_i\) to
the residue sum. There is no residue at \(t=-1\) since \(f\) is a unit
and \(q\) is regular there, or at \(O\) since \(q=0\) there. The residue
theorem on the normalization gives the same cancellation as the
Cartier relation. This computation retains the actual source quotient
on the fixed carrier section. [The spectral boundary class](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)

The reference section \(x^3w^2\) and \(F\) have identical normalization
orders at the two branches over \(L\cap H_a\), six at \(t=0\) and two
at \(t=-1\). Their quotient is a unit at the cusp of \(E\) exactly
when \(C+D=0\). On the original section \(H_a\), a local unit must
also have equal values on the two branches, which forces \(D=0\).
Within this mate space the quotient is therefore a unit on \(H_a\)
exactly when \(C=D=0\), in which case it is visibly the unit
\(B+A z^2 y/x^3\) near the residual point. Centered configurations
with \(C+D=0\) and \(D\ne0\) show that matching the full Cartier germs
on \(H_a\) is strictly stronger than matching at the spectral cusp.

## Reading the same residue on the quintic carrier

Use the same ambient frame, with \(z=1\), \(x=a\ne0\), and normal
coordinates \(y,w\) at the point on \(L\). One can take \(a=x/z\) over
\(k(L)\) to compute at its generic point. On the torus the equation
of the quintic slice is
\[
 \frac{F}{w^2}=Ba^3+(A+Cq+Dq^2)y .
\]
The unique component meeting the torus has normalization coordinate
\(q=ay/w\). In \(t=1/q\) its parametrization is
\[
 y=\frac{-Ba^3t^2}{At^2+Ct+D},\qquad w=ayt .
\]
Restrict the other actual equation to this component. Its quotient is
\[
 g=\frac{G}{y^4}=1-\frac{a^3(q+1)}{yq^3}
   =\frac{p(q)}{Bq^3}=\frac{f(t)}B .
\]
Thus the two actual restrictions give the same spectral function
after normalization at infinity. At the unique pole \(t=0\) of \(q\) on this normalization,
\[
 \operatorname{Res}_{t=0}(q\,d\log g)
    =\frac{C+D}{B+D}=-M_1 .
\]
On the normalized projective line the finite torus roots contribute
\(n_iq_i\) and the pole of \(g\) at \(q=0\) contributes zero. This is
ordinary residue reciprocity for the
[additive local symbol](spectral_boundary_modulus.md#3-sufficient-pointwise-trivializations-and-the-remaining-boundary).

The position of the pole on the quintic slice determines its role in
\(8L\). For \(D\ne0\) it lies over \(L\) with orders \(2,3\) for
\(y,w\). The unit \(g\) gives \(G=y^4g\) order eight on this branch.
For \(D=0,\ C\ne0\), the active branch has orders \(1,2\) at \(L\)
and gives length four. The separate factor \(w=0\) gives the other
four since \(G|_{w=0}=y^4\). At \(C=D=0\) the point \(t=0\) is
\((y,w)=(-Ba^3/A,0)\), away from \(L\), and its residue is zero.
At \(L\) the quintic is then a unit times \(w^2\), so \(8L\)
comes from the doubled boundary factor. The Cartier lengths on the
active component are its normalized vanishing orders.

The slice meets the pencil base locus at the residual point, which
lies in the actual intersection. The
[center-free norm construction](spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm)
therefore does not apply directly. Here the actual quintic equation
identifies the branch carrying the nonconstant map, and the actual
quartic supplies the unit whose jet measures its boundary contribution.
