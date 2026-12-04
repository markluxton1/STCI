# The two fixed endpoints and the map to the spectral cusp

The full quadric-pencil graph gives a map to the spectral cusp. Its two
endpoint sections join at the spectral marks. Their gluing on the
reduced graph remembers the distinct marks. Their gluing on the
reduction of the full Stein factor can also remember nilpotent contact,
but its multiplicities can differ from the Chow multiplicities. An
actual balanced \((16,8)\) pair has a nonzero cusp period for this
two-section gluing divisor.

## From the arrangement to the pencil

Work over an algebraically closed field of characteristic zero. Let
\(Z=V(F_a,G_b)\) be proper with entire cycle
\(\sum_i n_i[C_{[w_i:u_i:v_i]}]\). Set \(A=xy,B=zw\) and let
\([u:v]\) be the homogeneous spectral coordinate. The normalization of
the reduced arrangement sends each separate quartic to its constant
mark. If distinct marks occur, the map cannot descend on the reduced
arrangement through either original endpoint, which each quartic shares.

The full pencil graph is
\[
 Y=V(vA-uB)\subset Z\times\mathbf P^1_{[u:v]},
 \qquad p:Y\longrightarrow\mathbf P^1.
\]
It includes the two sections \(E_0,E_\infty\) over the fixed endpoints
and the translated quartics as vertical curves joining the sections.
Composing with the normalization of the marked cuspidal cubic gives
the map to that cubic. The two sections carry the varying spectral
coordinate. The quartics still map to their individual marks.
See [the full graph and its actual cycle](transverse_chow_quadric_graph_gluing.md#complete-corner-sections-and-the-explicit-logarithmic-lift)
and [the marked spectral cusp](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class).

The [ordinary fibers on the coordinate torus](two_support_overlap_quadric_residual.md#the-graph-fibers-distinguish-the-two-marks)
give a separate readout of the actual graph. In the quartic–quintic pair
they distinguish the heavier mark through punctual nilradical at smooth
crossings of the carrier's quadric sections. These are interior contact
points, away from the endpoint sections used in the contraction below.

On the reduced graph the Stein algebra is the subsheaf of
\(\mathcal O\oplus\mathcal O\) of pairs that agree at every distinct
used mark. A regular function on a vertical projective reduced
quartic is constant, so it identifies the two values at its attachments.
Conversely, the two sections give charts \(z\ne0\) and \(w\ne0\).
On their overlap the reduced graph has only the marked vertical
curves. Functions pulled back from the two copies of the base agree
there exactly when their marked values agree. This proves the
description as an algebra. See [Stein factorization](https://stacks.math.columbia.edu/tag/03H0).

## Gluing that retains the actual equations

Let \(\mathcal S\) be the image of \(p_*\mathcal O_Y\) on the two
reduced sections. Its kernel is the nilradical: a section vanishing
on both sections is also zero on every reduced vertical component.
The diagonal copy of \(\mathcal O\) is in the image, so there is an
ideal \(\mathcal I\) on \(\mathbf P^1\) with
\[
 \mathcal S=\mathcal O\times_{\mathcal O/\mathcal I}\mathcal O .
\]
This defines the reduced Stein factor of the full graph. It can
differ from the Stein factor of the reduced graph.

For a distinct mark \(q\) in the finite coordinate \(T=u/v\), let
\(r_q\) be the largest nilpotence index of \(T-q\) on the actual
generic blocks with that mark. Then
\[
 \mathcal I=\mathcal O(-D_{\mathcal I}),\qquad
 D_{\mathcal I}=\sum_q e_q[q],\qquad 1\le e_q\le r_q .
\]
The upper bound on the ideal comes from the reduced attachment test.
For the lower bound on the ideal, glue the base functions on the
charts \(z\ne0,w\ne0\) whenever their difference annihilates the
actual overlap. On the overlap \(T=xy/(zw)\) acts on the actual
CI ring. Its annihilator is the product of the marked powers \(r_q\).
This can be checked at the generic blocks because the CI is pure.
It follows that the contact divisor can have thickness at the marks
and has no contribution at spectral infinity.

If \(Z\) is invariant under the intrinsic torus of weights
\((0,1,3,4)\) then \(e_q=r_q\). Indeed a lift of the two endpoint values
can be replaced by its weight-zero part since restriction is
equivariant. On \(z=1\) all the ambient affine coordinates have
positive weights and on \(w=1\) all have negative weights. The
weight-zero ring on either graph chart is the base ring. Thus the
only possible invariant lift of a pair is its indicated pair of
base functions, which must agree on the actual overlap.

There is also an equation-space description for arbitrary actual
pairs. Let \(D=\{p_0,p_\infty\}_{\mathrm{red}}\subset Z\),
\(E=D\times\mathbf P^1\subset Y\), and let
\(\ell\in H^1(\mathcal I_{D/Z})\) be the connecting class of
the ordered endpoint values \((0,1)\). Then \(\mathcal I\) is the
annihilator of the image of \(\ell\) in the cokernel of
\[
 H^1(\mathcal O_Z(-2))\otimes\mathcal O(-1)
 \xrightarrow{\,vA-uB\,}
 H^1(\mathcal I_{D/Z})\otimes\mathcal O .
\]
Indeed the graph equation belongs to the endpoint ideal on
\(Z\times\mathbf P^1\) and gives the exact sequence computing
\(R^1p_*\mathcal I_{E/Y}\) as this cokernel. The endpoint restriction
sequence then identifies the congruence ideal as the kernel of
the connecting homomorphism on the difference of the two values.

## A nonzero gluing period for a balanced pair

Put \(f=x^4-z^3w,\ g=y^4-zw^3,\ h=z^{10}(xy-zw)\).
The pair \((f^4+hg,g^2)\) is an invariant proper \((16,8)\) CI.
Intersecting with \(2V(g)\) gives the same cycle as \((f^4,g^2)\),
eight times each translated quartic with \(q^4=1\).
On the torus, put \(S=f/(z^3w)\), \(U=g/(zw^3)\),
and \(\tau=T^4-1\). The transverse equations are
\[
 U^2=0,\qquad S^4+(T-1)U=0,\qquad \tau=S+(1+S)U.
\]
With \(\epsilon=(1+S)U\), one has
\(S=\tau-\epsilon,\ U=T^{-4}\epsilon\).
Hence over \(P=k[T,T^{-1}]\) the transverse algebra is
\[
 P[\epsilon]/(\epsilon^2,\tau^4+\gamma\epsilon),
 \qquad \gamma=(T-1)T^{-4}-4\tau^3.
\]
For example these coordinates are obtained on \(z=1\) by keeping
\(x\) invertible and writing \(w=x^4/(1+S)\), \(y=Tw/x\).
In the basis \(1,\epsilon\) the relation columns are
\((\tau^4,\gamma)\) and \((0,\tau^4)\). Thus the annihilator of
the scalar \(1\) is generated by
\[
                \frac{\tau^8}{\gcd(\tau^4,\gamma)}
                         =\frac{(T^4-1)^8}{T-1}.
\]
The gcd has a simple factor at \(T=1\) and no other factor.
The contact multiplicities are \(7,8,8,8\). Their sum weighted by
the spectral marks is \(-1\), whereas the actual Chow moment is zero.
For \(h=0\) the same computation has \(\gamma=-4\tau^3\). It gives
contact multiplicity five at every root, with the same Chow cycle
and bidegree.

On the cuspidal cubic let \(D^\dagger_{\mathcal I}\) be the same
contact divisor supported at its smooth marks. Pinching the two
spectral infinities separately gives the finite flat algebra
\(\mathcal O_{\rm cusp}\times_{\mathcal O_{D^\dagger_{\mathcal I}}}
\mathcal O_{\rm cusp}\). Its determinant is
\(\mathcal O_{\rm cusp}(-D^\dagger_{\mathcal I})\), since the algebra
splits as \(\mathcal O_{\rm cusp}\oplus\mathcal O_{\rm cusp}(-D^\dagger_{\mathcal I})\)
as a module. The degree-zero correction by the marked origin
therefore has a nonzero additive class for the example.

The full graph does retain the Chow weights in a different operation.
A plane \(z=\lambda w\), with \(\lambda\ne0\), misses the horizontal
sections and cuts four points with multiplicities on each translated
quartic. Its finite cut pushes to \(4\sum_i n_i[u_i:v_i]\) on the
spectral base. This operation retains the weighted period and leads
back to the [ramified-slice norm](spectral_cusp_pencil_descent.md).
The determinant of the two-section contraction measures attachment
contact instead.

The [separated longitudinal cut](separated_longitudinal_cusp_cut.md)
constructs \(D\) directly on each endpoint of the strict blowup model.
Its comparison with the original endpoint Cartier ideals identifies
the frame needed for the weighted norm.

Independent review reconstructed the gluing argument, the invariant
scalar criterion and the transverse algebra of the example.
An exact elimination in Singular also reproduced the contact polynomial.

## An abstract map identifying the spectral origin and cusp

On the marked plane cubic \(E=V(Y^2Z-X^3)\), the pencil
\([X:Y+Z]\) defines a finite map to \(\mathbf P^1\). Its center
\(X=Y+Z=0\) misses \(E\), and a fiber is a line section of degree
three. On the normalization \([X:Y:Z]=[t^2:t^3:1]\) near the cusp,
the target coordinate is \(u=t^2/(1+t^3)\). The fiber over \(u=0\)
contains the reduced origin \(O=[0:1:0]\) and a length-two subscheme
at the cusp. Indeed the cusp local quotient by \(u\) is
\(k[[t^2,t^3]]/(t^2)\), with basis \(1,t^3\).

Every pulled-back target germ restricts to a constant on the
normalization conductor subscheme \(\operatorname{Spec} k[t]/(t^2)\).
The target therefore forgets the first spectral jet that measures
the additive divisor class.

The projection factors through the Ferrand pinch \(E'\) that
identifies the two reduced points \(P\) (the cusp) and \(O\), since
both have image \([0:1]\). The completed ring at their common image
in \(E'\) is \(R'=k[[t^2,t^3]]\times_k k[[v]]\), with \(v=1/t\)
near \(O\). Its normalization is \(N'=k[[t]]\oplus k[[v]]\).
The quotient \(N'/R'\) has dimension two, given by the missing
linear term in \(t\) and the difference of constant terms. Thus
the point has \(\delta=2\).
[Pushouts of curves](https://stacks.math.columbia.edu/tag/0E35)

The normalization of \(E'\) is \(\mathbf P^1\), so the normalization
unit sequence gives \(\operatorname{Pic}^0(E')\simeq N'^\times/R'^\times
\simeq\mathbf G_a\times\mathbf G_m\). The two coordinates are the
normalized \(t\)-linear coefficient and the ratio of constant terms.
The projection and pinch both use the abstract marked spectral
cubic. The two-section gluing above uses the full pencil graph of
the actual equations and records attachment contact.
