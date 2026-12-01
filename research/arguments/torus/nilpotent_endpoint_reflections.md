# First-order reflections of the actual endpoint algebras

The quadric parameter can be reflected on the actual nilpotent
endpoint schemes to first order without a reflection of the full
framed family. The ordered residue and the ambient Jacobian minor
give a local test that retains the cusp class. Other actual
balanced pairs have no first-order reflection at either endpoint.

## The marked first-order test

Work over an algebraically closed field of characteristic zero.
For a proper homogeneous pair \(F,G\) with entire ordered
translated-quartic cycle, set \(t=zw/(xy)\), the base parameter
of \(zw=txy\). In the chart \(z=1\) substitute \(w=txy\), and
in \(w=1\) substitute \(z=txy\). The two restricted equations
give one finite flat completed local algebra at each endpoint.
The special equations form a regular sequence in \(k[[x,y]]\),
so the two restrictions followed by \(t\) are regular in
\(k[[t,x,y]]\), giving flatness over \(k[[t]]\).

At either end let \(\lambda_t\) be the ordered relative residue
with chart volume \(dx\wedge dy\). This convention removes the
overall negative sign of the infinity chart in the global
orientation. For the ambient minor \(M_{12}=F_xG_y-F_yG_x\)
the [endpoint calculation](quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components)
then gives
\[
        \lambda_t(M_{12})=ab+4M_1t+O(t^2).
\]
On the full endpoint family over \(k[t]/t^2\), suppose an
involution \(\sigma\) over \(\iota(t)=-t\) satisfies
\(\lambda_t(\sigma a)=s\,\iota(\lambda_t(a))\) and
\(\sigma(M_{12})=s M_{12}\), with the same sign \(s\).
Then \(\lambda_t(M_{12})\) is even modulo \(t^2\), forcing
\(M_1=0\). A reflection at one endpoint suffices. It can
be defined on this finite scheme alone.

On the special fiber the mixed class \(M_{03}\) is
\((2M_1/ab)\) times the CI Jacobian in the one-dimensional
socle. An algebra automorphism acts on both elements by the
same socle character. Also every nonzero ideal in an Artin
local Gorenstein ring contains its socle, by taking the last
nonzero power of the maximal ideal acting on the ideal.
Thus a proper algebra quotient kills the marked socle class
for every value of \(M_1\). The first-order base motion and the
ordered residue retain information lost by that quotient.
[Full endpoint socle comparison](normal_motion_endpoint_restriction.md#the-actual-jacobian-class-is-already-an-endpoint-socle-class)

## An actual pair with both local framed reflections

Take \(F=z^2y-x^3,\ G=y^4-xyw^2-zw^3\), the
[cubic–quartic source](framed_norm_torsion_coalescence.md#what-a-single-actual-pair-distinguishes)
with three simple marks and \(h(t)=1-t^2-t^3\). At \(p_0\),
the rows modulo \(t^2\) are \(y-x^3,y^4\). Both the residue
frame and \(M_{12}\) are constant to this order, so take
\(\sigma(t)=-t\) and fix \(x,y\).

At \(p_\infty\) the rows modulo \(t^2\) are
\(-x^3,y^4-(1+t)xy\). Use
\[
       t\longmapsto -t,\qquad
       x\longmapsto(1+2t/3)x,\qquad
       y\longmapsto(1-4t/9)y .
\]
The two row factors are \(1+2t\) and \(1-16t/9\).
Their product equals the coordinate Jacobian \(1+2t/9\), so the
ordered residue is equivariant with sign \(+1\).
The map squares to the identity and fixes the image of
\(M_{12}=-12x^2y^3+3x^3\bmod t^2\) in the algebra.
Thus both ends have a first-order reflection in the original
frame. They cannot have the same framed equivariance to all
orders, because
\(\lambda_t(M_{12})=12+8t^2+12t^3+O(t^4)\).

The underlying two formal algebras do admit unmarked reflections
to all orders. At \(p_0\), eliminating \(y=x^3\) gives
\(x^{12}h(t)=0\), with \(h(t)\) a unit. At \(p_\infty\)
first put \(X=(1+t)x\), so the ideal is generated, up to units,
by \(y^4-Xy\) and \(X^3-t^2(1+t)X^2y^3\).
With \(c=h(t)^{-1/3}\) and \(U=cX+(1-c)y^3\), the latter
expression equals \(h(t)U^3\) modulo \(y^4-Xy\).
Indeed they agree modulo both \(y\) and \(X-y^3\), whose
principal ideals intersect in their product. Also
\(y^4-Uy=c(y^4-Xy)\). This gives the constant family
\(k[[t,U,y]]/(U^3,y^4-Uy)\), on which base reflection is
available. It still has the non-even actual framed residue.

## An actual pair that obstructs the lift at both ends

Use the binomial quartics \(f=x^4-z^3w,\ g=y^4-zw^3\) and set
\[
 \begin{aligned}
 K&=z^3y^3(x-y)^2+z^2x^6,& V&=g^3+Kf,\\
 L&=w^3x^3(x-y)^2+w^2y^6,&
 F&=f^5+LV,\qquad G=V^2.
 \end{aligned}
\]
The pair has degrees \((20,24)\) and radical \((f,g)\).
Along each binomial branch \(f,g\) are transverse parameters,
and multiplication of Cartier divisors gives generic length
\(2\cdot5\cdot3=30\), using \(F\bmod V=f^5\) and
\(V\bmod f=g^3\). The four translates exhaust the degree.

The closed endpoint ideals are
\[
 \begin{array}{ll}
 p_0:&(x^{20},(P+x^{10}+y^{12})^2),\quad
           P=x^4y^3(x-y)^2,\\
 p_\infty:&(P'+y^{18}+x^{20},y^{24}),\quad
           P'=y^{12}x^3(x-y)^2.
 \end{array}
\]
An automorphism lifts to formal coordinates by taking lifts of the
two tangent generators. It preserves the lowest initial relation
line, generated by \(P^2\) or \(P'\). In each case the three
projective roots have distinct multiplicities, forcing the tangent
action to be scalar. More precisely, for tangent scalar \(d\),
write the lowest relation as \((P+Q+\cdots)^e\) with
\(\deg P=n,\ \deg Q=n+1\), using \(P',Q=y^{18},e=1\)
at \(p_\infty\). Compare degree \(en+1\) with its image.
After canceling \(e(d^nP)^{e-1}\), the comparison reads
\[
   C+(d^{n+1}-d^n)Q=\ell P ,
\]
where \(C\) is a linear combination of the derivatives of \(P\)
with quadratic coefficients, and \(\ell\) is linear.
On \(y=0\) at \(p_0\) and \(x=0\) at \(p_\infty\), \(P\)
and its derivatives vanish and \(Q\) survives. Thus \(d=1\).
An involution with identity tangent action is the identity,
by averaging lifts of the tangent generators.

A first-order involution over \(t\mapsto-t\) would therefore
reduce to the identity on the special algebra. Writing its
coordinate corrections as \(x\mapsto x+tu,\ y\mapsto y+tv\),
the lifted relation \(E_0+tE_1\) requires
\[
                  2E_1=u(E_0)_x+v(E_0)_y
\]
in the special algebra, by expansion and flatness. At \(p_0\)
the \(F\)-row has \(E_1=-5x^{17}y\), which survives modulo
\((x^{19},(P+x^{10}+y^{12})^2)\). In degree \(18\) the
only initial relation is a multiple of \(P^2\), divisible
by \(y^6\). At \(p_\infty\) the \(G\)-row has
\(E_1=-6xy^{21}\), which survives modulo
\((y^{23},P'+y^{18}+x^{20})\) since degree \(22\)
initial relations there are divisible by \(x^3\).
Hence neither end admits even the unmarked first-order
reflection. The [mixed Jacobian transfer](endpoint_jacobian_transfer.md)
computes balance directly on both full endpoint schemes using the
same defining equations and no spectral roots.

## The longitudinal thickening gives a different test

At \(p_0\) use the longitudinal base parameter \(r=w\) in
the chart \(z=1\), and at \(p_\infty\) use \(r=z\) with
\(w=1\). The actual completed curve over \(k[[r]]\) has
\(\operatorname{Tr}(xy)=4rM_1\): on branch \(i\) the
residual value is \(q_i r\), with field degree four and
Artinian weight \(n_i\). Thus already modulo \(r^2\) an
automorphism scaling \(r\) and \(xy\) by different scalars
forces \(M_1=0\) by trace covariance. This test uses the
actual projection and retained factor \(xy\).
The balanced \((20,24)\) control above has no such involution
either. Its special action must be the identity, and \(xy\)
survives there. Therefore the putative sign would have to
change \(r\). The analogous identity-on-fiber lift test
has longitudinal coefficients \(-5x^{16}\) at \(p_0\)
and \(-6y^{20}\) at \(p_\infty\), which survive the same
Jacobian-row quotients.

Independent review checked the ordered residue covariance,
the actual weighted control and the two separate lift failures.
