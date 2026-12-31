# From the predecessor to a least equation or a common plane lift

An embedded predecessor is one layer short of the proposed cut. The
[restored notes](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-homogeneous-realization-from-one-pair.md)
give ways to recover a candidate last layer and recognize its two
equations. They lead to different research questions depending on
whether one already has a global residue.

## Which embedded input is given?

Work on the fixed quartic over an algebraically closed field of
characteristic zero. Use ambient twists and measure splitting degrees
on the parameter line. For an embedded pure curve \(V\) put
\(M_V=\mathcal I_V/\mathcal I_C\mathcal I_V\). There are several
exact ways to recognize homogeneous generation, with different inputs.

**Pure top.** Give \(Z\) of cycle \(m[C]\) with \(m\ge2\). Let
\(\alpha\) be its **least** containing degree, and \(s\) the **largest**
splitting degree of \(0:_{\mathcal O_Z}\mathcal I_C\).
[R-0209](../../results/least_surface_socle_bound.md#statement) gives
\[
 s\ge 14-4\alpha-16m/\alpha .
\]
Equality characterizes a CI and completes **any** nonzero least form.
No generic Gorenstein assumption is needed. The genus version does
require local Gorensteinness. The final passage from a Cartier divisor
to its twist uses torsion-freeness of Picard **modulo the hyperplane**
on the full least hypersurface, even when nonreduced.

On an integral degree-\(a\) carrier, if \(Z\) is the full primary part
of an actual proper cut, the [attachment discrepancy](../../results/residual_attachment_and_socle.md)
\(A-4\deg R/a\) uses reduced attachment and residual cycle \(R\).
It exceeds the socle discrepancy above by
\(4(a-\alpha)(1-4m/(a\alpha))\). When \(\alpha<a\), cutting by the
least form gives \(a\alpha\ge4m\), with equality already exhausting
degree. Thus the two tests can measure the same loss. Factoring an
actual cut \(J\) of degree \(d\) on **any** hypersurface \(V(F_a)\)
into two given pure parts \(Z,R\) without common components has its
own [full attachment criterion](../../results/factoring_on_the_full_attachment.md).
Some degree-\((d-a)\) correction \(D\) must give
\(J+DF\in H^0(\mathcal I_Z\mathcal I_R(d))\) using the ambient
sheaf product. For Cartier parts this tests extension of the divisor
line bundle to the first hypersurface neighborhood.

**Whole equation bundle.** Now prescribe \(5\le a\le b,\ ab=4m\),
\(H=\mathcal O_C(-a)\oplus\mathcal O_C(-b)\) and
\(T=\omega_C(4-a-b)\). Supply either \(M_Z\simeq H\) for the pure top,
or \(M_Y\simeq H\oplus T\) everywhere for a pure predecessor of cycle
\((m-1)[C]\), requiring the enlargement by the unique quotient onto
\(T\) to be generically Gorenstein. For that input \(V=Z\) or \(Y\),
[R-0208](../../results/one_equation_realization.md#statement) identifies
CI realization of \(Z\) with nonzero image, equivalently surjectivity, of
\[
 H^0(\mathcal I_V(a))\longrightarrow H^0(M_V(a)).
\]
At equal degrees the image has dimension zero or two. A containing
form may have zero class. Without this bundle hypothesis,
[the fixed predecessor test](../../results/penultimate_coordinate_sections.md#testing-a-fixed-predecessor)
uses a coprime pair through \(Y\) and failure of the full degree-\(b\)
space to span the generic equation fiber. A supplied family with a
proper generic pair has a [stronger converse](../residuals/primary_specialization.md#the-incoming-family-and-its-converse).

## The two degree tests

Over an algebraically closed field of characteristic zero take the
fixed quartic \(C=[s^4:s^3t:st^3:t^4]\), \(5\le a\le b\),
\(4m=ab\), \(d=a+b-4\). Suppose \(Y\) is pure of cycle
\((m-1)[C]\), with a surjection
\[
 q:\mathcal I_Y\to T=\omega_C(-d),\qquad \mathcal I_Z=\ker q .
\]
It suffices to be given the **actual map**. A simple minimum summand
\(T\) of the torsion-free part of \(\mathcal I_Y/\mathcal I_C\mathcal I_Y\)
specifies one uniquely up to scalar by [R-0151](../../results/penultimate_coordinate_sections.md).
Then \(Z\) is pure of cycle \(m[C]\). The equations through \(Y,Z\)
coincide through degree \(b\), since \(\deg T(b)=14-4a<0\).

Suppose first that \(Z\) is generically Gorenstein. Its full socle
is \(T\), since the quotient by the added line is pure.
By [R-0209](../../results/least_surface_socle_bound.md#a-gap-in-the-possible-least-degrees)
one obtains an exact test without a global residue hypothesis.
\[
 Z\text{ is a CI of type }(a,b)
 \ \Longleftrightarrow\
 H^0(\mathcal I_Y(a-1))=0\ \text{ and }\ H^0(\mathcal I_Y(b))\ne0 .
                                                                    \tag{1}
\]
If \(Y\) lies on an integral degree-\(a\) surface, both conditions
already hold. Indeed a lower equation would cut it properly in degree
at most \(a(a-1)<ab-4=\deg Y\). For a specified integral carrier and
a kernel generically principal on it,
[R-0207](../../results/socle_and_branch_variation.md#consequence-for-a-proposed-last-layer)
also works in either degree order. For an arbitrary predecessor on a
fixed integral surface the [product of ideals](../../results/carrier_predecessor.md)
tests the existence of the map and the mate together.

For an incoming family the generic pair supplies more low equations
after specialization. The [test on the relative equation module](../../results/moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts)
can then start with just the minimum and the absence of a common
factor in degree \(b\).

## What an existing moving moment space supplies

Let \(P=k[z,x,y,w]\) and \(r=x/z\). Take the full generic dual space
\(W\) of the embedded algebra of \(Y\) over \(k(r)\). In the chart
\(z=1\) put \(G=y-r^3,\ F=w-r^4\). Write
\[
 L=W\cap\big(k[r,G,F]/(G,F)^{m-1}\big)^{\vee_{k[r]}}
\]
for the integral functionals, using the dual of the finite free
truncation. Purity identifies \(L\) with the dual of the actual
algebra on this chart. Let \(X_1,X_2\) be dual multiplication by
\(G,F\) on \(L\). The [compatible pairs](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-predecessor-moment-pairs.md)
\[
  \frac{\{(\alpha,\beta)\in L^2:X_2\alpha=X_1\beta\}}
       {\{(X_1\eta,X_2\eta):\eta\in L\}}                         \tag{2}
\]
give the dual of the predecessor equation module on the chart.
They act by \(GA+FB\mapsto\alpha(A)+\beta(B)\).
The Koszul relation gives compatibility. Conversely a functional
on \(\mathcal I_Y/\mathcal I_C\mathcal I_Y\) extends to
\(\mathcal I_C/\mathcal I_C\mathcal I_Y\) since the quotient
\(\mathcal I_C/\mathcal I_Y\) is free over \(k[r]\). The ambiguity
is exactly one old functional, since the augmentation splits.
Use the ambient ideal before truncating. Otherwise the last equations
can be lost.

For the other chart use the actual coordinate \(y/w\), which is
\(u/(vr)\) for \(y=r^3u,\ w=r^4v\) in the first chart. Replacing it
by \(1/r\) is valid on the reduction only. Intersecting the two
lattices with increasing allowed pole order gives the splitting
degrees. Indeed for a summand of degree \(c\), the corresponding dual
starts contributing to global sections of the twist by
\(\mathcal O_{\mathbf P^1}(j)\) at \(j=c\). Counting the dimension of
the evaluation image at a fixed point detects the first two jumps.

A genuine embedded pair representing \(q\) also tests generic
Gorensteinness. Its two sets of shifts span \(W\) exactly then.
To see this, extend the pair to a functional \(\lambda\) on the
generic algebra of \(Z\) by an arbitrary value on 1. It is nonzero
on the added socle line. The shifted span is \(\mathfrak m\lambda\)
for the maximal ideal, and \(\lambda\) adds one independent dimension.
It is cyclic precisely when the algebra has one-dimensional socle,
since every nonzero ideal meets the socle.

In particular the old moments give the two inputs of (1) by taking
kernels **over the ground field** of
\[
 P_j\to W^*,\qquad
 A\mapsto[\mu\mapsto\mu(A(1,r,r^3+G,r^4+F))] .
\]
The [short homogeneous test](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-homogeneous-realization-from-one-pair.md)
also works before generic cyclicity. Ask for a degree-\(a\) equation
and for the whole degree-\(b\) system to have no base point on a
fixed line disjoint from \(C\). Any fixed surface meets that line,
so finite avoidance supplies a coprime pair. Both forms contain \(Z\),
hence exhaust its degree. The converse follows by restriction of a CI.
This second test does require the supplied quotient.

## What the normalized residue changes

Let \(\tau\) be the image of a trace-one class under
\(H^1(\omega_C)\to H^1(\mathcal O_Z(d))\). Impose \(\tau\ne0\)
and generic Gorensteinness. Choose
\(\theta\in H^0(\omega_Z(-d))\) with \(\theta(\tau)=1\).
This generates generically by its pairing with the socle. For a
disjoint line \(\ell=V(z',w')\), pair binary forms on it of degrees
\(a-1,b-1\) by
\[
                (f,g)\mapsto\theta([fg/(z'w')]).
\]
The fractions are Čech classes of lifts. Changing lifts adds regular
terms. The graph prescription using \(q\) alone additionally requires
all the classes in the span of \(\tau\).
The [general-line calculation](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-residue-rank-and-least-surface.md)
works for **each** normalized choice of \(\theta\).

The rank on a general line is precisely the least surface degree of
\(Y\). Here is the argument. The [rank-two reflexive correspondence](https://faculty.tcu.edu/snollet/research/NRV00.pdf#page=7)
gives \(0\to\mathcal O\to E\to\mathcal I_Z(a+b)\to0\).
The restricted extension, twisted by \(-b-1\), has connecting map
equal to the pairing up to sign. Indeed dualizing restriction of
extension classes gives the Koszul boundary for \(z',w'\) on \(Z\).
Lifting a product using \(1/z'\) and \(1/w'\) on the two opens gives
the displayed fraction. If the splitting on \(\ell\) is
\((h,a+b-h)\) with \(h\) smaller, the kernel has dimension
\(\max(0,a-h)\). Full rank on any such line is equivalent to the CI
by [R-0155](../../results/marked_apolar_realization.md), since the
generic cyclic length is bounded by \(m\).

If general rank \(h<a\), the gap between summands is at least two.
[Grauert–Mülich, Theorem 3.1.2](https://ncatlab.org/nlab/files/HuybrechtsLehn.pdf#page=71)
for torsion-free sheaves forces instability. The saturated maximal
line is reflexive, and its degree is \(a+b-h\) by restriction to a
general line avoiding the codimension-two defect of the quotient.
The restricted destabilizing sequence splits by the degree difference.
Comparing the sequences for \(E\) gives
\(H^0(\mathcal I_Z(j))=F_h P_{j-h}\) for \(j<a+b-h\).
Thus every equation through degree \(b\) contains the same least
surface. This proves the rank assertion and shows why with the
residue only the first test in (1) remains. At a special center
the rank can drop further. Compare the
[earlier biliaison interpretation](../../investigations/proof-audit/dec28-source-reconciliation/equations/STCI-kernel-graph-and-boundary.md).

## One lift over the space of planes

The [moving-plane test](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-moving-plane-filtrations.md)
retains a different piece of information. Set
\(M_j=H^1(\mathcal I_Y(j))\), the space of sections of \(Y\)
modulo ambient forms, and \(c_j=H^1(q(j))\). When \(\tau\ne0\),
\(c_d=0\), so \(c_{d-1}\) takes values in the line of the functional
\(\epsilon\) extracting the coefficient of \(s^2t^2\) in a binary
quartic. Indeed it is killed by multiplication by all four ambient
coordinates. The simultaneous condition is
\[
 \epsilon\in c_{d-1}\!\left(
       \ker[M_{d-1}\xrightarrow{(z,x,y,w)}M_d^{\oplus4}]\right). \tag{3}
\]
For a CI it holds by the [incoming boundary](../normal-geometry/incoming_coordinate_sections.md).
A preimage is one section \(u\) of \(\mathcal O_Y(d-1)\) whose four
products \(x_i u\) lift to degree-\(d\) forms \(P_i\). On a plane
\(h=\sum h_i x_i\) take \(P_h=\sum h_iP_i\). It vanishes on the plane
section of \(Y\). Its \(q\)-value has boundary \(\epsilon\), the same
line for every plane. Conversely a linear family with this property
lifts to such forms by the universal plane sequence and
\(H^1(\mathcal O)=0\) on the dual projective space. Its restriction
to \(Y\) is divisible by the universal plane equation, giving the
single section \(u\).

In coordinates write \(h|_C=s^3 A_h+t^3 B_h\) with \(A_h,B_h\)
linear in \(s,t\) from the two pairs of coefficients. On the plane
section of \(C\) the value is \(B_h/s^3=-A_h/t^3\), whose boundary
is \(1/(s^3t^3)\) up to sign. This records the trisecant ruling
on the quadric. For another plane \(k\), the forms \(kP_h-hP_k\)
therefore have \(q\)-values \(B_hA_k-A_hB_k\) as binary quadratics.
Restriction to a length-four divisor is injective for quadratics.
Together they span all three quadratics even though fixing one tangent
plane can lose a value.

This common linear lift and [one marked-plane potential](branch_jet_comparison.md)
are different. A normalized \(\theta\) already gives a potential.
For \(g\in H^0(\mathcal I_Y(d+1))\), duality gives
\(g\theta=q(g)\) in the embedded copy of \(H^0(\omega_C(1))\),
since \(\theta\) restricts to 1 on the added line. Thus differentiation
of the same potential by these alternating forms recovers the three
quadratics **if** (3) supplies the forms.

The distinction is visible on the [smooth cubic control, §5](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-homogeneous-realization-from-one-pair.md).
There \(Z\) is subcanonical and \(\tau\ne0\), but \(2C-H\) has an
effective representative disjoint from \(C\). Hence
\(\mathcal O_Z(1)\simeq\mathcal O_Z(2C)\). All five sections on \(C\)
lift, by \(H^1(\mathcal O_{\rm cubic}(C))=0\) from \(C^2=2\) and
rationality. Duality gives \(c_{d-1}=0\), so (3) fails.

Finally the [one-endpoint multiplication test](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-singleton-endpoint-relation.md)
uses the actual embedded plane algebra and the equivalence on the
residue locus. The [independently adjustable graphs](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-minimum-quotient-and-endpoint-multiplication.md)
have the prescribed minimum but fail generic cyclicity and the
nonzero-residue condition. Conversely a full-rank local plane example
comes with no global lift. Neither realizes the global pair in (1).
