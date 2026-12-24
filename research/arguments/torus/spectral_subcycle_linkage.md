# Subcycle linkage in the actual source and on the spectral cusp

A factor of the homogeneous Chow polynomial specifies a complementary
cycle, not the ideal of a subcurve. Nevertheless, **every split lifts to
a pure linked pair inside a given actual CI** after choosing generic
ideals. The canonical spectral surface also has a colon rule for every
split, without those choices. The two rules agree as operations on the
longitudinal orders for the fixed toric quartic source. In general the
orders differ, and even the canonical colons have a punctual
specialization error.

Throughout, work over an algebraically closed field of characteristic
zero, with all spectral marks in the translated interior.

## Deletion inside a specified actual complete intersection

Let \(Z\) be an actual proper homogeneous CI with cycle
\(\sum_i n_i[C_i]\). Fix any integers \(0\le r_i\le n_i\), with both
subcycles nonempty. At \(\eta_i\), \(A_i=\mathcal O_{Z,\eta_i}\) is
an Artin Gorenstein local ring of length \(n_i\). The ideals in a
composition series of \(A_i\) as a module over itself give an ideal
\(L_i\) with \(\operatorname{length}(A_i/L_i)=r_i\).
[Contract the generic ideals](full_chow_scheme_fibers.md#exact-classification-by-generic-ideals-and-finite-quotients)
to obtain the unique pure subcurve \(D\subset Z\) for these choices.
Containment in \(Z\) follows by contraction of the generic ideal
inclusions.

Set \(\mathcal I_{D'}=\mathcal I_Z:\mathcal I_D\) in the ambient
space. Colon distributes over the primary intersection for \(\mathcal I_Z\);
each term is the contraction of its generic colon, hence \(D'\) is
pure. At \(\eta_i\), \(\mathcal O_{D'}\) is \(A_i/\operatorname{Ann}(L_i)\).
Artin Gorenstein duality gives
\(\operatorname{length}(\operatorname{Ann}(L_i))=r_i\) and
\(\operatorname{Ann}\operatorname{Ann}(L_i)=L_i\). Thus the
complementary lengths are \(n_i-r_i\), and the reverse colon recovers
\(D\). Equivalently this is ordinary CI linkage of locally
Cohen–Macaulay curves; see the
[actual once-link exact sequence](../residuals/residual_liaison.md).
For \(r_i=0,n_i\) there is no generic choice at \(C_i\); there is no
choice at any component of a reduced cycle. More generally there is
no choice at a curvilinear generic local ring: its ideals are the
powers of its maximal ideal.

In particular, cycle deletion gives an **existence statement inside
a specified actual CI**, not a map on the abstract Chow base. The
linked pieces need not themselves be CIs, or realize a prescribed
Rao pairing. In the
[critical two-link argument](marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair),
the second containing CI and the common plane-cut divisor are the
additional data. Neither is produced by splitting the cycle.

## What the actual strict graph preserves

There is a transfer for the first link that does not require
cyclicity or freeness. Write \(E_0\hookrightarrow M\subset Q\) for
the actual local CI ring, a finite pure graph order, and their common
total quotient algebra. For the longitudinal cusp graph this is
the [finite actual order](marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint).
Let \(L\subset E_0\) cut out a pure linked subcurve and put \(L_Q=LQ\).
The strict transforms of the two linked pieces have respective ideals
\[
             L_M=M\cap L_Q,\qquad L'_M=M\cap\operatorname{Ann}_Q(L_Q).
\]
These are kernels of the maps to the generic quotients, retaining the
generic nilpotents. Since \(L_M\) localizes to \(L_Q\), testing an
annihilator in \(Q\) gives
\(\operatorname{Ann}_M(L_M)=L'_M\), and the reverse identity follows
by generic CI double annihilation. This compares the **pure strict
graphs** of linked curves. It does not assert that colons commute with
taking flat special fibers, or that the new ambient curve is Gorenstein.

To transport a frame requires more. Let \(\omega_{E_0}=E_0\alpha\)
be the actual adjunction frame and \(\mathfrak c=(E_0:M)\subset Q\)
the conductor. Finite duality identifies
\(\omega_M=\operatorname{Hom}_{E_0}(M,\omega_{E_0})=\mathfrak c\alpha\)
inside the common generic dualizing module. Indeed, localizing a
homomorphism makes it multiplication by a unique element of \(Q\)
in that frame, and regularity of the map is precisely the conductor
condition. Applying finite duality again to the strict subcurve gives
\[
 \omega_{M/L_M} =
 \bigl(\mathfrak c\cap\operatorname{Ann}_Q(L_Q)\bigr)\alpha
 \ \subset\
 \bigl(E_0\cap\operatorname{Ann}_Q(L_Q)\bigr)\alpha
   =\omega_{E_0/L}.
 \tag{SL0}
\]
In particular the defect for this linked piece is the image of the
actual residual ideal in \(E_0/\mathfrak c\). The formula works with
nonreduced generic quotients, not just trace over separable fields.
A given coefficient in the original adjunction frame comes from
the strict graph exactly when it lies in this conductor. The
comparison of colons alone does not imply that membership.

## The canonical spectral colon

Use the [one-gap surface](quadric_residual_cartier_geometry.md) with
graded rings \(A\subset B\), and \(J(E)=(E)B\cap A\).
Choose two normalized homogeneous spectral factors \(E_1,E_2\)
of positive degrees \(m_1,m_2\); the factors may have common roots.
Set \(E=E_1E_2\), \(m=m_1+m_2\). Then
\[
                 J(E):J(E_1)=J(E_2),\qquad
                 J(E):J(E_2)=J(E_1).                \tag{SL1}
\]
In fact \(J(E_1)J(E_2)\subset J(E)\). For the reverse colon
inclusion, invert \(z=s^4\): \(A_z=B_z\), since \(h=bx/z\), and
the colon becomes ordinary polynomial division by the monic factor
\(E_1\). Contract back using the injective action of \(z\) on
\(B/(E_2)\), which is monic in \(Y\) over the normal quartic ring.
The proof also works with coefficient base change when all the
contractions are recomputed, since \(z\) remains regular on the same
monic quotient.

The canonical curves form a direct **CI link in \(\mathbf P^4\)**
when the *total* first coefficient vanishes: \(J(E)=(E)A\)
and \(D_E\) is the \((2,2,m)\) CI. Finite duality for the closed
immersion of a linked component in \(D_E\) identifies
\(\mathscr Hom_{D_E}(\mathcal O_{D_{E_2}},\omega_{D_E})\)
with \(\omega_{D_{E_2}}\). Thus the kernel of
\(\mathcal O_{D_E}\to\mathcal O_{D_{E_1}}\) is
\(\omega_{D_{E_2}}(1-m)\), with the twist from adjunction. The
input is the usual [finite duality](https://stacks.math.columbia.edu/tag/0BUL),
not a new vanishing theorem. When the sum is unbalanced, (SL1)
is still a colon identity, but on this surface it is not a Cartier
link. Thus on the canonical side the CI link uses balance as an
input, whereas on the actual side the CI is already part of the
source.

### Where the two linkage rules agree

For a source with actual generator \(x^4-z^3w\), work at \(w=1\)
on the strict longitudinal graph, setting \(s=z/x\). The generator
becomes \(x^3(x-s^3)\); the strict closure removes \(x\)-torsion,
so \(x=s^3\), \(z=s^4\) there. The remaining generator restricts
on the normalized graph to a unit times \(E(Y,s)\) with \(Y=y\):
its entire divisor on the fixed carrier has precisely the prescribed
weights, by the
[fixed-carrier normalized mate calculation](fixed_carrier_chow_arrangements.md#exact-realization-by-a-mate-on-x)
after interchanging the ends. The generic algebra is monogenic,
and the completed cusp order is exactly the image of
\(k[[s^2,s^3]][Y]\) in \(k[[s]][Y]/(E)\).
The linked subcurves are the unique pure closures of the generic
factors; their strict cusp orders are the contractions for \(E_1\)
and \(E_2\). Hence the two linkage rules agree on these cusp orders,
including coincident spectral factors. For example, the binomial
quartet with \(q^4=1\) links the two unbalanced pairs
\(\{1,i\}\) and \(\{-1,-i\}\).

For a generically cyclic source the canonical order of each factor
embeds in the corresponding strict graph: after passing to \(Q\),
the ideals for the given split are precisely the ideals of the
monic spectral factors. Each primary cyclic component is
uniserial, so these choices are unique at the generic points.
Contraction then gives the inclusions. This does not identify the
orders. Even the
[cyclic comparison](strict_cusp_graph_gap.md#comparing-the-actual-and-canonical-orders-when-the-spectrum-is-cyclic)
only embeds the canonical order in the actual order. It does not
identify their canonical modules or transport the marked section
between the two plane cuts in the critical linkage proof. A positive
comparison on the fixed quartic indicates what can be transported when
the orders actually agree, without requiring an unrestricted source to
have a fixed quartic generator.

## The embedded cusp point changes the special residual

The canonical model gives a projective test of the difference between
recomputing (SL1) and taking colons of **flat limits**. Take a trait
with uniformizer \(\pi\). Write \(c,d\) for the first coefficients
of \(E_1,E_2\), so \(c+d\) is the first coefficient of \(E\).
Suppose \(c+d\) is nonzero generically and zero in the special
fiber. The [base-change calculation](spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect)
gives the special limit of the total ideal as \(E_0\mathfrak p\),
where \(\mathfrak p=(z,x,b,Y)\) is the homogeneous cusp point.
This also follows by applying (L5) with its regular parameter
replaced by \(c+d\).

If \(c_0,d_0\ne0\), the factor ideals have pure special fibers.
As submodules of \(B\), their multipliers \(J(E_{1,0})/E_{1,0}\),
\(J(E_{2,0})/E_{2,0}\) are generated by \(z,x,b,Y-c_0h\) and
\(z,x,b,Y-d_0h\), respectively, meaning division in \(B\).
Their products belong to \(A\): they multiply \(E_0\) into \(A\),
and \(E_0\) acts injectively on \(B/A\) by \(Y^m\).
All products vanish at the cusp. Thus
\[
      (E_0\mathfrak p):J(E_{1,0})=J(E_{2,0}),
\]
using (SL1) for the reverse inclusion. Here the embedded point of
the total curve does not survive in the residual.

If \(c_0=d_0=0\), the recomputed factor is Cartier. Removing
\(E_{1,0}\) from \(E_0\mathfrak p\) passes the embedded point
to the complement, giving \(E_{2,0}\mathfrak p\).
But removing \(E_{1,0}\mathfrak p\) gives \(E_{2,0}A\).
For this last calculation first invert \(z\) and contract into
\(B\), so a colon multiplier is \(E_{2,0}\mu\) with \(\mu\in B\).
The condition \(\mu\mathfrak p\subset\mathfrak p\) implies
\(\mu Y\in A\), hence \(\mu\in A\) by the injective action of \(Y\)
on \(B/A\). Conversely every \(\mu\in A\) works.

In particular take
\[
 E_1=Y^2+\pi hY+\alpha h^2,\qquad
 E_2=Y^2+\pi hY+\beta h^2,\qquad \alpha,\beta\in k^\times .
\]
All three relative images are flat, with \(c=d=\pi\) and
\(c+d=2\pi\); generically the residual is \(J(E_2)\).
Its flat special limit is \(E_{2,0}\mathfrak p\).
The colon of the two *flat special ideals* is instead
\(E_{2,0}A\). Their quotient is exactly the length-one cusp term,
with the degree shift \(m_2\). Thus the canonical spectral model
has a punctual example of the
[general special-colon discrepancy](../normal-geometry/source_specialization_and_linkage.md#once-linkage-and-the-special-colon).
The Ext argument there also applies with the first factor as
the marked ideal on the whole trait: apply Hom from the quotient
by that relative ideal to multiplication by \(\pi\).
It then identifies the same one-dimensional special-colon error as
the \(\pi\)-torsion in the corresponding \(\operatorname{Ext}^1\). This is a family
of spectral representatives, not a family of actual homogeneous
CI sources in the original \(\mathbf P^3\).

### The discrepancy can occur over a family of actual proper pairs

The new point need not come from a failed specialization of the
**actual** linkage. Take a complete trait with uniformizer \(\pi\),
and choose
\[
 E_1=Y^2+\pi hY+\alpha h^2,\qquad
 E_2=Y^2-\pi hY+(\pi^2-\alpha)h^2,\qquad
 \alpha\in k^\times .
 \tag{SL2}
\]
The product has zero first and second coefficients, and degree four,
so it satisfies all three fixed-carrier gap conditions. In the
original coordinates it is the mate
\[
 F=x^4-z^3w,\qquad
 G_\pi=y^4+(\pi^3-2\alpha\pi)xw^2y+
                   \alpha(\pi^2-\alpha)zw^3.
\]
Both fibers are proper CIs with entire reduced translated cycle.
For reducedness, the special normalized spectral factors have four
distinct roots; their resultant and the product's discriminant are
units over the trait. The factors \(h^3=xw^2,\ h^4=zw^3\) descend
on the original carrier, not just on \(X^\dagger\).

The original two subcurve families remain pure on specialization.
To check this at the only problematic cusp, use \(w=1\) on the
original carrier; its ring is \(k[[s^3,s^4,Y]]\). In the quotient
by this subring the normalized gap basis is \(e_1=s,e_2=s^2,e_5=s^5\)
over the coefficient ring in \(Y\).
For a factor \(Y^2+csY+a s^2\) from (SL2), \(a\) is a unit and
\(c=\pm\pi\). Reducing the products with \(1,s,\ldots,s^5\) on the
gap basis gives the relations
\[
 cYe_1+ae_2,\qquad
 Y^2e_1+cYe_2,\qquad
 Y^2e_2,\qquad ae_5,\qquad cYe_5,\qquad Y^2e_5 .
\]
Higher powers give zero in this gap quotient. Eliminate \(e_5,e_2\);
\(1-c^2/a\) is a unit, so the normalization/image cokernel is
free over the trait on \(e_1,Ye_1\). Elsewhere the normalization
is an isomorphism off the conductor, and the factor misses the
rest of the conductor line where \(Y\) is a unit. Thus the
original contractions commute with specialization. The same monic
colon argument as in (SL1), in the original carrier or its ambient
quotient by \(F\), gives the actual link in both fibers and in the
relative family.

Now take the images of these linked pieces on \(X^\dagger\).
At the cusp the normalization/image cokernel just calculated maps
onto the one-gap cokernel by
\[
 V[Y]/(Y^2)\ \longrightarrow\ V[Y]/(Y^2,cY)
\]
in the \(e_1\) frame, for the trait ring \(V\). The kernel is
\(cV\cdot Ye_1\), whose inclusion in the source specializes to zero.
Thus it is filling the \(s^2\) gap, not a jump in the original
linked family, that creates the punctual Tor class here.
On the generic fiber the identity of orders follows from the
actual quartic generator. The total canonical image stays
Cartier throughout (the first coefficient of the product is
identically zero). Each relative **factor** image nevertheless
acquires one embedded cusp point, since its own first coefficient
jumps from nonzero to zero. The colon of the flat factor
\(E_{1,0}\mathfrak p\) in the total \(E_0A\) is \(E_{2,0}A\),
whereas the flat complementary factor is \(E_{2,0}\mathfrak p\).
Indeed the same localization proof reduces the special colon to
\(\mu\mathfrak p\subset A\), and \(\mu Y\in A\) again forces
\(\mu\in A\). In contrast, recomputing each *pure* canonical image
after specialization gives \(E_{i,0}A\) and respects the colon.
This gives a failure of flat image and linked residual to commute
even over proper actual CI sources with pure linked subfamilies.
It occurs in passing to the canonical images, not in their
actual linkage in \(\mathbf P^3\).

In the [elliptic line section's actual link](elliptic_line_residual_specialization.md),
the full \((4,5)\) family remains a CI while the two linked pieces
acquire matching embedded lengths five or three at \(p_z\), depending
on the arc. The flat complement again has a punctual term absent
from the special colon. Here it arises before taking a canonical
image, and matching lengths need not give dual punctual modules.


A [specified finite map has an exact full-inverse-image test](full_finite_fiber_descent.md#intrinsic-criterion-for-an-entire-inverse-image)
by Fitting ideals and duality. It is stricter than arbitrary primary
colength extraction here. The [projection control](last_power_projection_control.md)
shows that even an actual balanced CI and its natural graph map need
not retain a balanced divisor in the quadric scheme image.

The [grouped residue and additive-compound criterion](grouped_residue_balanced_factors.md) detects admissible balanced vectors of a specified size by actual single-sheet multiplication. An embedded pure linked subcurve need not be itself a CI or a complete fiber of a specified map.
