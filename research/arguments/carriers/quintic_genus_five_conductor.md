# Sectional genus five: the rank-two conductor over a line

Work over an algebraically closed field of characteristic zero. The genus is the genus of the normalization of a general plane section, not the genus of the conductor. In all applications to a mate, simultaneously require the actual homogeneous equation and its full inverse support.

See the [related proof context](quintic_conormal_and_factor_geometry.md).

This is a calculation on the actual normalization of an arbitrary
integral quintic of normalization sectional genus five, not a return to the
already excluded Gorenstein-normalization A4 family. It does not assume
normalization Gorensteinness, toricity, or an ordinary projection.
The established inputs are the classical Serre conductor-length formula
for a one-dimensional Gorenstein ring
([Battistella, *Gorenstein curve singularities of genus three*, §2.3](https://doi.org/10.1007/s11565-024-00495-8)),
finite duality, the [purity and unit descent results](conductor_descent_algebra.md),
and the actual full inverse-support reduction above. The useful new
application is the explicit cubic-generator algebra and its restrictions
on a marked quartic mate.

### 1. The downstairs conductor is a line

Write \(X=V(F)\), \(\nu:S\to X\) for the normalization, \(H=\nu^*O_X(1)\),
and \(M=\nu_*O_S/O_X\). The general hyperplane section of \(S\) is
smooth and maps finitely birationally onto an integral plane quintic.
Thus its normalization deficit is \(6-5=1\).
The pure one-dimensional sheaf \(M\) has degree one, as follows by
restricting the defining exact sequence to a general hyperplane
(a nonzerodivisor on \(M\)). Consequently its support is one line
\(\ell\), with generic length one. Multiplication by any local equation
of \(\ell\) has image of finite support in \(M\), hence zero by purity.
So \(M\) is the pushforward of a line bundle on the smooth line.
Its annihilator is exactly \(I_{\ell/X}\), the actual conductor
\(\mathfrak a\). This conclusion also agrees with the generic
Gorenstein conductor length formula (downstairs length equals delta).

Since \(X\) is a hypersurface, \(\omega_X=O_X(1)\).
Finite duality identifies \(\nu_*\omega_S=\mathfrak a\omega_X\).
The depth-two property of \(\nu_*O_S\) over the Gorenstein surface
\(X\) gives \(\mathcal Ext^1_X(\nu_*O_S,\omega_X)=0\).
Dualizing the normalization sequence thus identifies
\(\mathcal Ext^1_X(M,\omega_X)=\omega_X/\mathfrak a\omega_X=O_\ell(1)\).
For a line bundle \(M_\ell\) on the CM line, duality for its closed
immersion gives \(\mathcal Ext^1_X(M,\omega_X)=
\mathcal Hom_\ell(M_\ell,\omega_\ell)\). Hence
\[
 M=O_\ell(-3).
\]
No Gorenstein hypothesis on \(S\) occurs in this calculation.

### 2. A single cubic generator of the normalization

Choose linear coordinates \(x,y\) cutting out \(\ell\).
The generic conductor point is singular, so \(F\) and its first
normal derivatives vanish on \(\ell\). Therefore write
\[
 F=x^2 A+xy B+y^2 D,\qquad A,B,D\in k[x,y,z,w]_3.
\]
The quadratic initial form at the generic line point is nonzero:
a reduced plane curve singularity of multiplicity at least three
has delta at least three, whereas this transverse delta is one.
Choose the basis \(x,y\) so that \(A|_\ell\ne0\).
In the rational function field with the indicated homogeneous degree
define
\[
 u=(xA+yB)/y=-yD/x .
\]
This is a rational section of \(3H\) satisfying the homogeneous identities
\[
 yu=xA+yB,\qquad xu=-yD,\qquad u^2-Bu+AD=0.       \tag{GF1}
\]
The monic equation makes \(u\) a regular normalization section of
\(3H\), by working in each pulled-back local frame. Its class in \(M(3)\)
is nonzero at the generic point of \(\ell\): otherwise the first relation
would give a nontrivial relation between the independent first normal
classes of \(x,y\) in the two-dimensional cotangent space of the
generic transverse plane singularity, with nonzero coefficient \(A\).
But \(M(3)=O_\ell\), so this nonzero global section generates it
everywhere. Thus the normalization algebra is generated over \(O_X\)
by this one cubic section, not merely generically so.

Write \(\mathcal D=V(\mathfrak a O_S)\) for the full upstairs conductor.
Modulo the conductor, put \(\xi=2u-B\) and
\(\Delta=(B^2-4AD)|_\ell\in H^0(\ell,O_\ell(6))\).
The conductor quotient is exactly the quadratic algebra
\[
 (\nu|_{\mathcal D})_*O_\mathcal D
   =O_\ell\oplus O_\ell(-3),\qquad \xi^2=\Delta.    \tag{GF2}
\]
Here the displayed expression for \(\xi\) is a section in twist 3;
multiplication on the second summand is given by \(\Delta\).
Indeed the inclusion of the downstairs conductor quotient and the
normalization quotient give an extension of \(O_\ell(-3)\) by
\(O_\ell\); the class of \(u\) generates the quotient and splits
the underlying module locally with the stated twists.
GF1 then gives the algebra structure. In particular the actual
upstairs conductor is a finite flat double scheme over the line,
with its nonreduced case retained.

### 3. Actual homogeneous section powers

For an upstairs section \(Q\in H^0(S,bH)\) having sole zero support
the smooth marked lift \(c\) (as for an actual mate), its restriction
to the full conductor is
\[
 Q|_{\mathcal D}=f+\xi g,\qquad
 f\in H^0(\ell,O_\ell(b)),\quad
 g\in H^0(\ell,O_\ell(b-3)).
 \tag{GF3}
\]
These coefficients are actual restrictions. Equivalently \(Q\) itself
is the sum of an ambient degree-\(b\) section and \(u\) times a lift
of a binary degree-\((b-3)\) form, by the normalization sequence and
\(H^1(X,O_X(b))=0\). A section descends exactly when its
second coefficient on the conductor vanishes. The same test applies
to every power by multiplication in GF2; no additional point
condition remains.

If \(\Delta=0\), the conductor is a split ribbon over \(\ell\).
Since the marked curve does not equal a conductor component,
\(f\) is generically nonzero. In characteristic zero
\[
 (f+\xi g)^N=f^N+N\xi f^{N-1}g.
\]
Consequently a nonzero \(g\) excludes every positive power, while
\(g=0\) gives descent of \(Q\) itself. The intrinsic additive class
is \(\xi g/f\) at the generic line point. There is no phase compression
in this cuspidal case. In particular a quartic root upstairs
(\(5c\sim4H\)) cannot give a mate on this lane, by the already
proved quartic-carrier exclusion; an upstream torsion order greater
than one is not disposed of by that observation.

If \(\Delta\ne0\), the generic conductor algebra is reduced, so
there is no additive obstruction on that generic component.
In the nonsplit quadratic field case, the single-field result
in [conductor algebra §9](conductor_descent_algebra.md#9-split-fields-the-exact-kummer-and-phase-factorization)
gives least descending exponent 1 or 2, conditional on existence.
For \(g\ne0\) eventual descent is therefore equivalent to \(f=0\):
the conjugation must send the section to its negative, or,
equivalently, \(2fg=0\) in the square.
In the split case write \(\Delta=h^2\) for a nonzero cubic on
\(\ell\), with the field square root extending to that section.
The exact condition is that the ratio
\[
 (f+hg)/(f-hg)
\]
be a constant root of unity. A frame on the line does not affect
this ratio. Both factors are generically nonzero because \(Q\) has
sole zero support \(c\). This retains the actual split phase and
does not infer bounded order from the branch count.

### 4. Marked support and a geometric additive obstruction

Under a mate the full inverse of \(C_0\) is the single smooth
\(c\simeq C_0\), with \(c\) rationally proportional to \(H\).
Let \(T=C_0\cap\ell\) be the actual finite intersection, and
\(t=\operatorname{length}T\). The line is not a component of
\(C_0\); its intersection length is at most three. Indeed a line
not on the unique containing quadric has intersection length at
most two, and a ruling line of the quadric meets its \((1,3)\)
curve in length one or three.

There is also a lower bound \(t\ge2\) for a mate. Resolve the
pencil of planes through \(\ell\) on the normalization and retain
the effective exceptional correction to the rational Cartier
relation of \(c\). A general fiber has hyperplane degree three:
the plane section on \(X\) consists of \(2\ell\) and the residual
cubic; the order at the generic point of \(\ell\) is exactly two.
On the smooth strict transform of \(c\) the pencil has degree
\(4-t>0\), obtained by removing the common zero divisor of the two
linear coordinate restrictions. The nef fiber class, intersected
with the total transform of \(c\equiv(4/5)H\), gives
\(4-t\le(4/5)3=12/5\); thus \(t\in\{2,3\}\).
This uses the actual marked total transform, not a ruling
assumed to descend to \(S\).

At every point of \(T\) the fiber of GF2 must have a singleton
underlying set, by full inverse support and \(\nu|_c\) an isomorphism.
If \(\Delta\ne0\), this gives
\(\operatorname{Supp}T\subset\operatorname{Supp}\operatorname{div}\Delta\).
Conversely, if \(Q\) has a nontrivial reduced descending phase,
then every zero of \(\Delta\) must be in \(T\). In the nonsplit
case \(Q|_\mathcal D=\xi g\) vanishes there. In the split case
the two restrictions agree at a collision root of \(h\);
a constant ratio different from one makes both values zero
there. Thus for nontrivial phase,
\[
 \operatorname{Supp}\operatorname{div}\Delta=\operatorname{Supp}T.
 \tag{GF4}
\]
In particular a squarefree sextic discriminant cannot support a
nontrivial phase. If the quadratic algebra is a field and the
phase is nontrivial, the normalization of its conductor curve is
rational: the double cover of the line branches at an even
positive number of odd-multiplicity discriminant zeros, and
there are at most three distinct zeros by GF4, so there are
exactly two branch points. These are necessary conditions, not
existence or a bound for the upstream divisor-class order.

If \(\Delta=0\), every contact of a sole-support mate with the
upstairs reduced conductor must lie in \(\operatorname{Sing}S\).
To prove this, suppose \(p\in c\cap\mathcal D_{\mathrm{red}}\)
is smooth on \(S\). Locally the ribbon GF2 defines a derivation
\(\partial:O_S\to O_{\mathcal D_{\mathrm{red}}}\) by taking the
\(\xi\)-coefficient after trivializing the twists. At \(p\)
this is a nonzero tangent vector (a local lift of \(\xi\)
has derivative 1), in the kernel of \(d\nu\) since ambient
functions have zero coefficient. The tangent of \(c\) is
not this kernel, since its restriction to \(X\) is the
embedding of the smooth \(C_0\). A local equation \(v\) of
\(c\) on the smooth surface therefore satisfies
\(\partial v(p)\ne0\).
Trivialize the polarization by a downstairs frame and write
\(Q=v^m U\) for a unit \(U\) and positive \(m\). On the
reduced conductor the coefficient of \(Q\) is
\[
 \partial Q
   =v^{m-1}\big(mU\,\partial v+v\,\partial U\big).
\]
The factor in parentheses is a unit at \(p\), and the
restriction of \(v\) is nonzero generically because the
conductor line is distinct from \(c\). Consequently
\(\partial Q\ne0\) as a germ on the reduced conductor, hence
\(g\ne0\) in GF3. No positive power descends.
At a singular point of \(S\), \(c\) may be non-Cartier and the
factorization into a local equation \(v\) is unavailable.
This is exactly the remaining contact case, not a reason to
exclude it using the smooth-contact argument.


### A marked zero of the quadratic symbol is necessary

Assume the actual quintic–octic singleton mate exists. Write \(c\) for the marked curve on the normalization and \(D_{\mathrm{cond}}\) for the effective conductor cycle, counting the scheme multiplicities of the rank-two conductor algebra. The mate gives \(10c\sim 8H\), hence \(c\equiv (4/5)H\) as a Q-Cartier divisor. By the rank-two description, \(\nu_*D_{\mathrm{cond}}=2[\ell]\); therefore
\[
 D_{\mathrm{cond}}\cdot c = (4/5)D_{\mathrm{cond}}\cdot H=8/5.
\]
If the conductor were Cartier near every point of \(c\) that it meets, this would be an integer, the sum of its ordinary Cartier restriction lengths on the mark. The statement uses the intersection of a Weil divisor with a Q-Cartier curve and does not assume the conductor is Cartier everywhere.

At a contact over a point of \(\ell\), if \(A\) is a unit, \(y(u-B)=xA\) makes \((x,y)=(y)\) upstairs; if the coefficient \(D\) of \(y^2\) is a unit, \(xu=-yD\) makes it \((x)\). If only \(B\) is a unit, the residue equation \(u(u-B)=0\) ensures that one of \(u,u-B\) is a unit on the chosen local sheet, so one of the same two equations again makes the conductor ideal principal. Thus at least one marked contact lies over a common zero of the three restricted cubic coefficients. This condition is intrinsic vanishing of the quadratic normal symbol of the quintic along the conductor line at a marked point. In particular a basepoint-free symbol, or a squarefree nonzero discriminant \(\Delta=B^2-4AD\), rules out such a mate in this sectional-genus-five lane. A simultaneous zero forces \(\operatorname{ord}\Delta\ge2\). This condition is necessary, not sufficient; it does not require nontrivial reduced phase and does not rule out the remaining cuspidal configurations.

A local control illustrates why singular cuspidal contacts are not excluded just by the nilpotent calculation: take \(R=k[[t,y,x]]/(x^2-y^3t)\) with normalization \(S=k[[t,y,w]]/(w^2-yt)\), \(x=yw\). Its conductor upstairs is \(yS\), with ribbon \(w^2=0\) on the conductor. The smooth mark \(t=y^3,w=y^2\) passes through the singular point of \(S\). The actual downstairs function \(t+y^3-2x\) cuts exactly that mark with multiplicity two: eliminating \(t\) gives \((x-y^3)^2=0\). This is a formal local control, not a quintic–octic construction.

### Reassessment

This computes the full conductor algebra on an actual unresolved
normalization genus, including both reduced and nonreduced
conductor possibilities. The additive obstruction is concrete:
it is the second coefficient in GF3 on the cuspidal lane, and
smooth normalization contact forces it nonzero. The reduced lane
requires the phase/contact condition GF4 or actual descent of
the original section. Neither the existence of an upstairs
primitive quartic root nor the smoothness of any marked
contact is automatic. Singular-contact cuspidal models,
degenerate discriminants, and the normalization class-group
order still require geometry. Genus two through four are
not covered by the defect-one argument. This does not assert
a new general quintic exclusion.


The [point-blowup denominator test](../../investigations/exceptional-endpoint-realization/marked_quintic_denominator.md) constrains the marked common zeros without determining all their Cartier indices or settling descent.

The [ramified conductor control](quintic_ramified_contact_control.md) gives a local descending equation of multiplicity ten and a conditional tangent-cone and line-restriction test for the actual octic. It does not establish a new global exclusion.
