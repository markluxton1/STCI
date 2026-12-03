# Spectral infinity turns nodal multiplication into cusp addition

The last simple pole in the actual corner differential and the
additive period on the spectral cusp measure the same coefficient.
Coalescing two marked points at spectral infinity explains how the
nodal ratio becomes this additive period. The calculation keeps the
first derivative of the ratio, which is the information retained
by the two equation frames after blowdown.

## The marked slope line and its divisor class

The spectral pencil gives \(q=xy/(zw)\). On the
[strict projection graph at the physical endpoint](spectral_translation_projection_graph.md#3-the-marked-tangent-directions-at-the-endpoint),
the two tangent coordinates on \(w=1\) are \(h=z/x\) and \(y\). A branch
of mark \(q_i\) has \(y=q_i h\), and an exceptional line of the full
equation pullback marks slope zero. Thus the spectral line has a tangent
interpretation with a distinguished zero. Pinching its doubled infinity
to one point gives the marked spectral cubic \(E_{\rm sp}\). Equivalently
the normalization map is \([Q:S]\mapsto[QS^2:S^3:Q^3]\). Near infinity
it keeps \(t^2,t^3\) for \(t=S/Q\). On the
[intermediate cusp surface](quadric_residual_cartier_geometry.md#the-spectral-cusp-as-a-curve-of-directions),
the same map is supplied by three cubic sections. The blowup of the
normalized endpoint chart exhibits the spectral line as its exceptional
line of directions.

For the marked origin \(O=P(0)\), the Abel map
\(P(q)\mapsto[\mathcal O_{E_{\rm sp}}(P(q)-O)]\) is an isomorphism of the
smooth locus with \(\operatorname{Pic}^0(E_{\rm sp})\simeq\mathbb G_a\).
The group is the quotient of the normalization units by the units of the
cusp. A normalized unit has the form \(1+bt\) modulo \(t^2\), and
multiplication adds \(b\). Choose the sign for which the point \(P(q)\)
has coordinate \(q\). For \(D=\sum_i n_iP(q_i)\) of positive degree \(m\),
its class relative to \(mO\) is then \(M_1\). In characteristic zero,
\(D\sim mP(M_1/m)\), with a unique smooth point in this role.
Balance means that this center is the geometrically marked zero.
The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
has a nonzero center. Sending the center back along the pencil gives the
[mean quadric](canonical_quadric_pencil_geometry.md#a-mean-quadric-and-an-infinitesimal-intersection-criterion),
the unique repeated member matching the weighted arrangement on the
doubled infinity quadric. For a balanced cycle, the divisor belongs to
\(|mO|\), preserving the full Cartier multiplicities on the smooth locus. The familiar
collinearity criterion is its degree-three plane form. The
[actual fixed cubic carrier](../../literature/cuspidal_periods_relative_classes.md#an-actual-mate-gives-a-line-including-at-a-collision)
supplies such a line from its mate, also when roots coincide.

The [full pencil graph](spectral_cusp_endpoint_contraction.md#from-the-arrangement-to-the-pencil)
maps to \(E_{\rm sp}\) through the spectral line, keeping the two
horizontal endpoint sections. A transverse longitudinal cut pushes
the actual cycle to \(4D\). In contrast, the two-section Stein gluing
may give a different divisor of contact multiplicities. The
[explicit balanced control](spectral_cusp_endpoint_contraction.md#a-nonzero-gluing-period-for-a-balanced-pair)
has a nonzero contact period. The cycle pushforward and the gluing
construction measure different data even on the same pencil graph.
[Rosenlicht's generalized Jacobian](https://www.jstor.org/stable/1969715)
gives the group interpretation of the pinch.

## The rank-two modulus

Work in characteristic zero. For the weighted spectral divisor
\(D=\sum_i n_i[q_i]\) of an actual pair with entire translated cycle,
write \(m=\sum_i n_i\). In the coordinate \(t=1/q\) at spectral
infinity let
\[
 h_D(t)=\prod_i(1-q_i t)^{n_i},\qquad
 \Phi_D(t)=\sum_i\frac{n_iq_i}{1-tq_i}.
\]
The function \(h_D\) represents \(D-m[0]\) on the normalization,
where \(0\) denotes the origin in the \(q\)-coordinate.

Over \(R=k[\delta]\), pinch the divisor \(t(t-\delta)=0\) on
the spectral \(\mathbf P^1_R\) to a single section. This is the
plane cubic \(Y^2Z-\delta XYZ=X^3\). On the chart \(Z=1\), set
\(X=t(t-\delta),\ Y=tX\). The pinched ring is
\(R+XR[t]=R[X]\oplus R[X]Y\), since \(R[t]\) is free over
\(R[X]\) on \(1,t\). The relation is \(Y^2-\delta XY=X^3\).
The identity is the smooth point over \(t=\infty\). Each nonzero
\(\delta\) gives a nodal cubic and \(\delta=0\) gives the
cuspidal cubic. Both have arithmetic genus one. The smooth locus
has group \(\mathbb G_m\) in the nodal fibers and \(\mathbb G_a\)
in the cuspidal fiber. These constructions use the
same conductor quotient as the generalized Jacobian.
[Ferrand](https://www.numdam.org/articles/10.24033/bsmf.2455/)
and [Sekiguchi–Suwa](https://www.jstage.jst.go.jp/article/math1924/29/2/29_2_221/_article/-char/en)
give the general constructions.

In \(R[t]/(t(t-\delta))\), normalize a unit by its value at
\(t=0\) and write it as \(1+bt\). Its unit condition is that
\(1+\delta b\) be invertible. These units modulo constants
parametrize the degree-zero clutching classes. Their product has
coordinate \(b+c+\delta bc\). For \(h_D\), on the open where
\(h_D(\delta)\) is a unit, the coordinate is
\[
 b_D=\frac{h_D(\delta)-h_D(0)}{\delta}.
\]
The quotient denotes the polynomial divided difference, defined
before specialization. For \(\delta\ne0\), the multiplicative
coordinate is the ratio \(h_D(\delta)/h_D(0)\). At \(\delta=0\)
the additive coordinate is \(-M_1\). Equivalently, in smooth-point
coordinates the group law is \(q+q'-\delta qq'\). The family
identity is \(b_D=0\). The bare equation \(h_D(\delta)=1\)
is \(\delta b_D=0\) and loses the identity condition on the
cuspidal fiber.
For a fixed nonempty spectrum \(h_D\) is nonconstant, so even
a balanced cusp class need not give the nodal identity as
\(\delta\) varies.
The [framed torsion comparison](framed_norm_torsion_coalescence.md)
shows that a fixed source can have identity along a two-moving-mark
arc exactly when its norm is ramified at spectral infinity.

## The two pole orders

The invariant differential, with the sign coming from \(q=1/t\), is
\[
 \omega_\delta=-\frac{dX}{2Y-\delta X}
              =-\frac{dt}{t(t-\delta)} .
\]
At the node its pullback has residues \(+1/\delta,-1/\delta\)
on the two branches. Pairing the normalized function with those
residues gives
\[
 \operatorname{Res}_{t=0}(h_D\omega_\delta)
 +\operatorname{Res}_{t=\delta}(h_D\omega_\delta)
 =-b_D .
\]
At the cusp the pullback of \(\omega_0=dq=-dt/t^2\) has a double
pole and zero residue. It is regular as a dualizing differential
on the cusp: multiplying it by a cusp function gives zero residue,
since that function has no linear coefficient in \(t\). The
pairing with \(h_D\) at the missing coefficient gives
\(\operatorname{Res}_{t=0}(h_D\,dq)=M_1\).

The actual differential on the corner section of the pencil graph
is a different differential with the same residue:
\[
 \theta_0=-t^{-1}d\log h_D(t)=\Phi_D(t)\frac{dt}{t},
 \qquad \theta_\infty=-\theta_0 .
\]
Its remaining pole at spectral infinity is at most simple, with
residue \(M_1\). Thus its regularity at that point is equivalent
to \(h_D\) descending to \(k[[t^2,t^3]]\). This connects the
[pole criterion on the actual graph](transverse_chow_quadric_graph_gluing.md#complete-corner-sections-and-the-explicit-logarithmic-lift)
to the missing linear term in the cusp ring. The two opposite
corner residues cancel in their sum for every actual source.
If the embedded cut is invariant under the
[matched endpoint exchange](matched_endpoint_exchange.md), it
gives the stronger equality that forces their individual vanishing.

The connection with the two actual equations can be seen before taking
any trace. The quartic tangent identities in the actual CI make the
Jacobian of the restriction to \(zw=txy\) at the first endpoint equal to
\(M_{xy}-2tM_{zw}\), where \(M_{ij}=F_iG_j-F_jG_i\). Its residue is the
constant intersection length. The ambient minor \(M_{xy}\) has residue
derivative \(4M_1\) there, which is exactly the compensation for the
term \(-2tM_{zw}\). At \(t=0\), \(M_{zw}\) on either full endpoint cut
is \(2M_1/(ab)\) times its plane Jacobian in the local frame. The
residue signs are opposite with the global orientation. Equivalently
\(M_{zw}/(zw)\) gives on the normalized physical branches the logarithmic
forms with residues \(2n_iq_i\) at one end and \(-2n_iq_i\) at the other.
Regularity on the arrangement asks for the sum at each physical endpoint
to vanish. On the spectral cusp the same class is read by the single
residue against \(dq\). This compares the two residue obstructions via
the actual lengths and tangent identities. The two physical signs alone
give their sum, whereas a source argument must give one-sided regularity,
equivalently \(M_{zw}\in(F,G,zw)\).
[Moving endpoint Jacobian](quadric_pencil_endpoint_residues.md#why-constant-intersection-length-does-not-give-stationarity)
and [the full endpoint socle](normal_motion_endpoint_restriction.md#the-actual-jacobian-class-is-already-an-endpoint-socle-class).

## Addition from the actual scheme to the cusp

Adding weighted cycles multiplies their \(h_D\)'s. At the scheme
level the determinant of multiplication factors along any exact
sequence stable under that multiplication, using the actual generic
lengths. For instance, if \(F=F_1F_2\) in a proper pair with \(G\),
multiplication by \(F_2\) embeds the generic block cut by \((F_1,G)\)
in the block for \((F,G)\), with quotient cut by \((F_2,G)\).
The two determinant contributions multiply even where the factors
meet along a branch.

In the [blowdown comparison](separated_longitudinal_cusp_cut.md#the-framed-comparison-on-the-original-scheme),
keep the frames of \(B=zw\) and \(B-\delta xy\) over the open
\(h_D(\delta)\ne0\). There the moving divisor still has just the
two fixed endpoint supports. On the overlap the frame ratio
\(1-\delta q\) is a unit. The finite flat map \([z:w]\) has
degree four on each reduced branch, so the exact determinant of
this ratio is \(h_D(\delta)^4\). The underlying longitudinal line
is trivial. Retaining the frames gives this constant as a gluing
parameter at the fixed longitudinal node. Its divided difference
has cusp specialization \(-4M_1\), the coordinate of
\(4(D-m[0])\) in the \(b_D\) convention. The moving spectral node
in the rank-two modulus and the fixed longitudinal node play
separate roles.

The sum can cancel across actual layers. In the
[collided quartic calculation](minimal_spectral_annihilator_layers.md#an-actual-ci-whose-top-layer-is-not-balanced)
the top layer has moment \(-1\) and its complementary quotient
has moment \(+1\). Both contributions belong to the same marked
determinant comparison. Passing only to the normalized reduction
requires restoring the cycle weights separately.

The ordinary first-order movement of the two endpoint divisors on the
original scheme gives opposite classes \([q]\) and \(-[q]\) in
\(H^1(\mathcal O_Z)\), up to orientation. The class \([q]\) is the
connecting image of \(xy\) for the pencil \((z,w)\) and is nonzero on
an actual entirely translated CI. The framed determinant can still have
zero first coefficient. Replacing \(xy\) by \(xy+c zw\) leaves those
endpoint divisors and their ordinary classes unchanged to first order,
while the normalized determinant coefficient changes by \(-4mc\).
Thus the class on the spectral cusp uses the distinguished lift of the
pencil direction. [The two Cartier divisors and their framed norm](separated_longitudinal_cusp_cut.md#the-framed-comparison-on-the-original-scheme)

Over characteristic zero the additive class has no nonzero torsion.
A source relation making the **framed** class torsion would therefore
force balance. Multiplicative torsion on a reduced two-point modulus
allows roots of unity and only records the ratio at its two marks.
Representations of \(\mathbb G_m\) split into characters, as in the
ambient torus weight decompositions used to choose eigen-equations.
Representations of \(\mathbb G_a\) can have unipotent extensions.
For the spectral class the surviving datum is the first-order
framed ratio \(b_D\), or the divided difference of
\(h_D(\delta)^4\) for the actual norm.

<a id="the-ordinary-cusp-is-the-sharp-fixed-target"></a>

## Sharp targets for balanced and unrestricted norm germs

The actual pair \(z^2y-x^3,\ y^4-xyw^2-zw^3\) gives
\(h_D(t)=1-t^2-t^3\). On the torus the first equation sets \(u=1\)
and the second gives \(q^3-q-1=0\); the three distinct translates
exhaust Bézout. In characteristic zero
\(-\log(1-t^2-t^3)=\sum_{r\ge1}(t^2+t^3)^r/r\) has a nonzero
coefficient in every degree \(j\ge2\), since such \(j\) is a sum
of twos and threes and the rational coefficients are positive.
This balanced source shows that no higher power sum vanishes
universally even within the balanced class.

With the sign scaling of the actual source, the two norm germs
\((1-t^2\pm t^3)^4\) supply elements of orders two and three by
taking their sum and difference after subtracting constants.
Their products and \(t\)-adic closure generate \(k[[t^2,t^3]]\).
Every balanced source has norm germ in this cusp ring, so it is the
smallest closed \(k\)-subalgebra containing the balanced norms.

The [actual type-\((4,5)\) source](../../results/quartic_quintic_nonzero_first_moment.md)
has spectral marks \(1,-1\) of lengths \(3,2\), and its normalized
finite-cut norm is
\[
 N(t)=\bigl((1-t)^3(1+t)^2\bigr)^4=1-4t+O(t^2).
\]
An ambient diagonal scaling of the marks by \(\lambda\in k^\times\)
realizes \(N(\lambda t)\). All nonzero linear coefficients therefore
occur on actual sources of this type. Since \(N(t)-1\) is a uniformizer,
formal inversion gives \(k[[N(t)-1]]=k[[t]]\). The full normalization
is the smallest closed \(k\)-subalgebra containing all actual normalized
norms. Moreover \(N(t)^s\) has linear coefficient \(-4s\) for each
positive integer \(s\), so taking a positive power cannot give descent
to the ordinary cusp in characteristic zero.

Independent review reconstructed the pinch, invariant differential
and both residue comparisons, the weighted determinant through
blowdown, and the two balanced norm germs generating the cusp ring.
