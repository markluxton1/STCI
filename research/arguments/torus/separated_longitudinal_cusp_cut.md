# Separating the branches and taking the weighted cusp cut

The separated blowup model has a map to the spectral cusp and
pushes back to the original embedded scheme in \(\mathbf P^3\).
Its two longitudinal endpoint cuts each give the weighted spectral
divisor with no degree-four factor. On the original scheme, the two
moving endpoint divisors have nonzero and opposite ordinary Picard
classes to first order. Their equation frames, kept at both ends,
recover the weighted period.

Work over an algebraically closed field of characteristic zero.
Let \(Z=V(F_a,G_b)\) be proper with entire cycle
\(\sum_i n_i[C_i]\) of the interior translates, and put \(m=\sum_i n_i\).
Use \(A=xy,B=zw\), with homogeneous spectral marks \([u_i:v_i]\)
and their finite coordinates \(q_i=u_i/v_i\). Write \(P(q)\) for
the point of the smooth locus of the marked spectral cusp at \(q\),
and \(O=P(0)\). The target divisor class is
\([D-mO]\), where \(D=\sum_i n_iP(q_i)\).
See [the cusp period](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class).

## An ordinary blowup model of the separated scheme

The strict separation comes from the prior
[separated toric product](relative_arrangement_blowup_family.md#3-a-smooth-simultaneous-blow-up-model-on-the-resolved-quotient)
and [actual finite closure](transverse_neighborhood_motion_and_conormal.md#5-return-to-the-projective-geometry).
Here is an explicit ordinary-blowup presentation. Near \(p_0\) set
\(z=1,\ r=x\). Blow up the three successive common points, taking
the \(r\)-chart each time. After the third, the coordinates are
\[
 (r,U,W_3)=(r,y/r^3,w/r^3).
\]
A reduced branch has \(U=u_i,\ W_3=v_i r\), where these branch
parameters use the standard representative with first coordinate
\(s^4\). Blow up the line \(r=W_3=0\) in the last exceptional plane.
Its \(r\)-chart has \(V=W_3/r\), with contraction
\[
                  (r,U,V)\longmapsto [1:r:r^3U:r^4V].
\]
The opposite sequence gives the reversed chart at \(p_\infty\).
The two transverse coordinates there are \(V^2/U^3,V^3/U^4\),
and its longitudinal coordinate \(r^-=y/w\) satisfies \(r r^-=q\).

Take the scheme closure \(W\) from the original coordinate-torus
part of \(Z\) in these blowups. It retains the original generic
Artinian blocks and has disjoint reduced branches. Its map to \(Z\)
is proper with finite fibers, since each reduced branch maps
isomorphically onto its original quartic. The closure also has
scheme-theoretic image \(Z\). Indeed it agrees on the torus, and
the original CI is pure, so no nonzero section of its structure
sheaf is supported only at the endpoints.
See [strict transforms under blowup](https://stacks.math.columbia.edu/tag/080C).

Equivalently, this finite modification adjoins the two invertible
characters
\[
                 U=z^2y/x^3,\qquad V=z^3w/x^4
\]
inside the actual generic total quotient algebra. On each generic
block these characters and their inverses are integral, since their
residues are nonzero constants and their differences from those
constants are nilpotent. The two chart descriptions give exactly
the corresponding extensions of the original rings. The smaller
finite modification adjoining just \(q=U/V\) can leave different
paired marks joined. The
[two-trisecant modification](chow_endpoint_plane_filtrations.md)
is an intermediate construction: near \(p_0\) the ideal
\((y,w)\) pulls back to \((r^3)\) on \(W\), and the next spectral
corner chart adjoins \(w/(ry)=1/q\).

The choice of ambient centers can matter for the full scheme.
If the fourth blowup uses just the occupied points on the line,
the strict ring can also adjoin \((U-u_i)/r\) on the block of \(C_i\).
For the actual binomial-square pair
\(((x^4-z^3w)^2,(y^4-zw^3)^2)\), the line-blowup chart has constant
transverse ring given by \(((1-V)^2,(U^4-V^3)^2)\).
The element \(U-u_i\) survives modulo \(r\) in that block, so the
point-only model strictly enlarges the ring. The two models have
the same reduced separation and generic lengths.

## The normalization and the two weighted cuts

Ordinary [normalization](https://stacks.math.columbia.edu/tag/035E)
normalizes the reduction. Here it is the disjoint union of the
smooth translated quartics. It maps to the cusp by a constant mark
on each component. To obtain \(D\) on that model one supplies the
weights \(n_i\) from the cycle. The actual strict model \(W\) keeps
them in its rings. If distinct marks occur, the componentwise map
cannot factor through the reduced arrangement in \(\mathbf P^3\),
because its branches share the same two endpoints there. What
factors through that image is the contraction to \(\mathbf P^3\).

The separated model carries the finite flat longitudinal map
\(W\to\mathbf P^1_r\), of rank \(m\). Near the opposite endpoint
one uses \(1/r=r^-/q\). The actual generic blocks have ranks \(n_i\),
which follow the separate support branches. Torsion-freeness at each
end comes from closure of the torus scheme, so the two Cartier
endpoint fibers have length \(n_i\) on the block of \(C_i\).
The regular unit \(q\) gives a spectral map from \(W\) to the smooth
part of the cusp. It contracts the reduced longitudinal branches
and is finite on each of the two endpoint cuts. Each cut pushes
forward to \(D\), retaining those lengths even at repeated marks.
The principal divisor of \(r\) therefore supplies the relation
\(D-D\) on the cusp. The fixed endpoint cuts still need a comparison
with \(mO\).

The longitudinal hyperplane construction also has a simple lift.
The full plane \(z=\lambda w\), \(\lambda\ne0\), pulls back on
each reduced branch to a degree-four divisor away from the
endpoints, and gives \(4D\). The endpoint comparison above reduces
the degree because it uses the separated longitudinal coordinate
and its two degree-one Cartier fibers.

## The framed comparison on the original scheme

Let \(\epsilon^2=0\). On \(Z_{k[\epsilon]}\), the Cartier divisor
of \(B-\epsilon A\) splits into two flat effective Cartier divisors
\(D_0(\epsilon), D_\infty(\epsilon)\), according to the two disjoint
supports of its special fiber. On \(D(z)\) the first has equation
\(w/z-\epsilon A/z^2\); it is empty on \(D(w)\).
The quotient by the original local equation \(w/z\) is
\(1-\epsilon q\) on the overlap. Use this ratio of ideal frames for
\(\mathcal O(D_0(0)-D_0(\epsilon))\). The opposite endpoint gives
the inverse transition.

The ordinary tangent class of the first line is, up to that sign,
\([q]\in H^1(\mathcal O_Z)\). In the exact base-point-free
sequence
\[
 0\longrightarrow\mathcal O_Z
 \xrightarrow{(-w,z)}\mathcal O_Z(1)^2
 \xrightarrow{(z,w)}\mathcal O_Z(2)\longrightarrow0
\]
this is the connecting class of \(xy\). Its two local lifts
\((xy/z,0)\) and \((0,xy/w)\) differ by \(q(-w,z)\).
The class is nonzero on every actual entirely translated CI.
Its Koszul sequence identifies \(H^0(\mathcal O_Z(j))\) with the
degree-\(j\) coordinate piece for \(j=1,2\). There is no quadratic
equation, so \(xy\) is outside
\(zH^0(\mathcal O_Z(1))+wH^0(\mathcal O_Z(1))\).
See [absence of a quadratic generator](spectral_translation_projection_graph.md#4-the-fixed-algebra-marks-the-same-origin).

On \(W\), the pullback of the same local equation is
\(r^4V(1-\epsilon q)\). The last two factors are units, so the
pullback of \(D_0(\epsilon)\) is four times the fixed Cartier
endpoint cut, independent of \(\epsilon\). The opposite calculation
has the same conclusion. The ordinary relative Picard class
pulls back to zero since \(q\) extends on \(W\). The endpoint
movement on \(Z\) depends on the contraction.

The finite flat map \(\pi=[z:w]\) has rank \(4m\).
The determinant norm of the displayed transition is
\[
       \operatorname{Nm}_{\pi}(1-\epsilon q)=1-4\epsilon M_1 .
\]
Its ordinary line on the longitudinal \(\mathbf P^1\) is trivial,
since its transition is constant. Keeping both chart frames and
identifying the two longitudinal endpoints gives a line on a nodal
rational curve with that gluing parameter, up to inversion.
Its additive tangent parameter is the period of \(4(D-mO)\) on
the spectral cusp. This compares the two framed classes without
identifying the nodal longitudinal curve with the spectral cusp.
See [the finite locally free determinant norm](https://stacks.math.columbia.edu/tag/0BD2).

The full ordered first-order Cartier ideals alone forget this
framing. On the very same \(Z\) and with the same \(F,G\),
\[
           B-\epsilon(A+cB)=(1-c\epsilon)(B-\epsilon A)
\]
gives identical endpoint schemes but changes the norm parameter
by \(-ab\,c\) in its linear coefficient. The shift changes the
lift of the pencil tangent, and \(xy\) remains the distinguished
factorable quadric in the original problem. Thus neither individual
endpoint lines nor their automatic product cancellation supplies a
vanishing argument. The problem uses the distinguished global frame
on the comparison between the two endpoint divisors.
The [spectral shear calculation](factorable_frame_shear.md)
shows why changing one of the two factors on the separated
model cannot give a flat first-order image. The
[embedded endpoint frames](two_endpoint_cut_frames.md) use the
original \(xy\) frame instead and identify its jet from the actual cuts.

Independent proof reconstruction checked the ordinary blowup charts,
the full scheme closure and its weighted cuts, and the ordered
Cartier ideals, norm transition and frame change.
