---
id: STCI-R-0225
type: result
title: First-order motions lowering the normal order of the equations
scope: "#scope"
statement: "#statement"
proofs:
  - name: the angular condition at the attachments and the trace in the graded deformation
    at: "#proof"
    using: [STCI-R-0020, STCI-R-0222, STCI-R-0223]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# First-order motions lowering the normal order of the equations

Can we change how the surfaces contain the curve, even at its
generic point, while keeping the contributions of the fixed curve
to all multiplication traces? There are many such first-order
motions of actual equations. They move the smooth residual too.
They are accessible without starting near a hypothetical solution.

## Scope

Fix \(C=[s^4:s^3t:st^3:t^4]\) in characteristic zero over an
algebraically closed field \(k\), with ideal \(I\) and normal
bundle \(N\). Fix normal orders \(e,f\ge2\). For sufficiently
large degrees \(a,b\) take general homogeneous equations
\[
              F\in H^0(I^e(a)),\qquad G\in H^0(I^f(b)).
\]
Use perturbations \(F+\epsilon P,G+\epsilon Q\) over the dual
numbers with \(P\in H^0(I^{e-1}(a)), Q\in H^0(I^{f-1}(b))\).
Write \(U,V\) for the normal forms of \(F,G\) in orders \(e,f\)
and \(p,q\) for those of \(P,Q\) in orders \(e-1,f-1\).
Such symbols are the restrictions to the exceptional divisor
after dividing out the specified normal powers on the blowup.

## Statement

The proper intersection \(W=Y\cup D\) has primary part \(Y\)
of length \(r=ef\) at generic \(C\), and smooth integral residual
\(D\). The set \(Z\) of common roots of \(U,V\) over \(C\)
projects bijectively to \(C\cap D\), with
\[
       |Z|=f(4a-7e)+e(4b-7f).
\]
Each attachment has reduced length \(1\), full length \(e+f-1\)
and [canonical degree](canonical_degree_and_attachment.md)
\((e-1)(f-1)\).

All these perturbations preserve the generic containment of
\(I^r\) in the primary ideal to first order. To move \(D\) in
the pair one needs exactly **one linear equation at each root**
\[
                    p V' - q U'=0\quad\text{on } Z ,             \tag{1}
\]
where primes denote derivatives in the direction along the
projective normal fiber. These equations may be dependent.
On their joint kernel the remaining condition for
[fixed trace](trace_and_residual_motion.md) is the vanishing of
a single normal field \(v\in H^0(C,N)\). It is obtained from
the first-order traces of the two normal coordinates divided by
\(r\). The field map is onto.

In particular for \(e=f\) the space of **lower symbols** passing
the full trace test has dimension at least \(16(e-1)\). Each
nonzero such tuple lifts to homogeneous first-order changes
moving both the embedded primary part and the residual. These
changes cannot come from changes of generators or projective
symmetries of \(C\).

## Proof

### The actual curves

Blow up \(C\), with exceptional divisor \(E=\mathbf P(N)\)
parametrizing normal lines. The strict transform systems
\(aH-eE,bH-fE\), with \(H\) the hyperplane pullback, are
very ample for \(a,b\) large. Indeed a generated twist of \(I\)
embeds the blowup as the graph closure in a product of projective
spaces. A positive twist in both factors gives the assertion.
Bertini gives smooth integral strict surfaces and a smooth
integral intersection. All the specified symbols are available
independently by Serre vanishing in the ideal-power sequences.

By [the normal splitting](quartic_conormal_characteristic_jump.md),
\(N=\mathcal O_{\mathbf P^1}(7)^2\). On
\(E\simeq\mathbf P^1\times\mathbf P^1\) the two leading forms
have bidegrees \((4a-7e,e)\) and \((4b-7f,f)\). They meet
transversely in the stated number of points. Both angular
derivatives are nonzero at each such point. Vanishing of both
values and one such derivative imposes three independent
conditions at a point varying in dimension two. Likewise two
distinct roots over one point impose four conditions with three
parameters. This also explains why (1) is independent of the
chosen local frames, up to multiplication by a unit.

The intersection upstairs is transverse to \(E\). Its projection
is one-to-one, and a normal coordinate is a local parameter
at each attachment. Thus the image \(D\) is smooth with simple
marked attachments. Explicitly its completed local ring maps
onto the parameter series ring of its sole branch by that
coordinate. The generic binary symbols form a regular sequence
over \(k(C)\), giving length \(ef\) and no graded terms beyond
degree \(e+f-2\). The pure intersection downstairs is the union
of its full primary part and this residual.

### Regularity on the smooth residual

Use coordinates \(t,x,y\) with \(C=(x,y)\), and the chart
\(x=\rho,\ y=\rho\theta\) containing a selected root. Write the
pullbacks as \(\rho^e\widetilde F,\rho^f\widetilde G\).
Take normal variations of \(D\) in \(t,y\) at fixed \(x\).
On \(D\) the matrix of normal derivatives is
\[
 \begin{pmatrix}\rho^{e-1}&0\\0&\rho^{f-1}\end{pmatrix}
 \begin{pmatrix}\widetilde F_t&\widetilde F_\theta\\
                 \widetilde G_t&\widetilde G_\theta\end{pmatrix}
 \begin{pmatrix}\rho&0\\0&1\end{pmatrix}.
\]
The middle matrix is invertible by transversality on \(E\).
The determinant therefore has order \(e+f-1\), the full length
by [the normal derivative calculation](../arguments/residuals/moving_quartic_tangent.md#a-finite-condition-on-the-residual).
Formula (1) is precisely the remaining condition on the restricted
perturbations after dividing their row factors. The normal
field on \(D\) is then unique. The two lengths give the asserted
canonical degree.

The generic containment test alone is automatic.
In the completed generic local ring with maximal ideal \(\mathfrak m\),
\[
 \mathfrak m^r\subset
      \mathfrak m^{r-e} F+\mathfrak m^{r-f}G .
\]
Reduce successive initial forms by the homogeneous regular
sequence, starting in degree \(r\), and use completeness.
Replacing \(F,G\) on the right by \(P,Q\) lands in
\(\mathfrak m^{r-1}\), zero in the original algebra since
\(ef-1\ge e+f-1\). This is [the infinitesimal ideal test](../arguments/residuals/moving_quartic_tangent.md#a-condition-on-the-marked-component).
Yet general \(p\) with \(q=0\) fails (1).

### Traces after the attachment conditions

Give the normal coordinates and \(\epsilon\) weight one in
the generic algebra. The associated graded deformation is
\[
 \frac{k(C)[x,y,\epsilon]}
 {(\epsilon^2,\ U+\epsilon p,\ V+\epsilon q)} .                  \tag{2}
\]
Indeed modulo \(\epsilon\) the two equations form a regular
sequence. The two-step filtration by \(\epsilon\) lifts
regularity to the initial equations, and successive reduction
gives (2). More explicitly any cancellation in their leading
terms is generated by their Koszul relation, which lifts to
the actual relation. Lifts of a homogeneous monomial basis at
\(\epsilon=0\) form a filtered free basis over the dual numbers.

An element of normal order at least two contributes no diagonal
entry in this basis. For a basis vector of weight \(j\), its
diagonal terms can have only weights \(j,j+1\). A normal
coordinate contributes only at weight \(j+1\), computed entirely
in (2). Thus on normal functions the trace divided by \(r\epsilon\)
defines a rational section \(v\) of \(N\), meaning we take the
coefficient of \(\epsilon\) and divide by \(r\). This is intrinsic.
Only the linear normal frame affects the graded expression.
Changing the lift of the parameter changes coefficient functions
by terms of higher normal order. In any such projection all
traces are fixed exactly when \(v=0\), by subtracting the
restriction of a function to the fixed curve.

Under (1) the smooth residual moves and its flat link is available
by [the flag calculation](../arguments/residuals/moving_quartic_tangent.md).
In a projection along the fixed curve the link is finite free on
the completed parameter line by flatness and purity of the
special fiber. Thus the two coordinate traces are regular at
every point, and \(v\) is global. Conversely fixed traces give
the residual motion by [trace subtraction](trace_and_residual_motion.md),
so (1) is necessary for them as well.

For any \(v\in H^0(C,N)\) take
\(p=-\partial_v U,\ q=-\partial_v V\), the contractions of
the binary derivatives with \(v\). They lift in the indicated
degrees. At a common root the radial derivatives vanish by
Euler's identity, so both contractions use the same angular
component and (1) holds. Algebra (2) is translation by
\(\epsilon v\), giving trace field \(v\). This proves surjectivity.

### Counting genuine changes

When \(e=f\) the lower symbol space has dimension
\[
             e(4a-7e+8)+e(4b-7e+8)=|Z|+16e .
\]
Imposing (1) and then the vanishing of the field costs at most
\(|Z|+16\) dimensions. A nonzero surviving lower symbol changes
the primary ideal generically since the original ideal has no
terms in order \(e-1\). It cannot come from a symmetry preserving
\(C\), which preserves normal powers.

It also moves the residual. Otherwise \(P,Q\) vanish on \(D\).
Linkage identifies \(\mathcal I_D/\mathcal I_W\) with
\(\omega_Y(4-a-b)\). But \(I^{e+f-1}\subset\mathcal I_Y\)
by generic length filtration and purity. Hence \(\omega_Y\)
embeds in the dualizing sheaf of the **fixed** thickening
defined by \(I^{e+f-1}\), by finite duality. This thickening
is Cohen–Macaulay by its locally free normal layers. Its
dualizing sheaf has no sections in sufficiently negative twists
by duality and Serre vanishing.
Thus both \(\omega_Y(4-b)\) and \(\omega_Y(4-a)\) have no
sections for the specified large degrees. The two perturbations
would belong to the original ideal, contrary to their lower terms.

There is also a direct check on \(E\). If \(P\) vanishes on
\(D\), then \(p\) vanishes on \(Z\). Write \(\alpha=4a-7e\)
and \(\beta=4b-7e\). Twist the Koszul resolution of the ideal
of \(Z\) by \((\alpha+7,e-1)\). Both middle terms have fiber
degree \(-1\). The left term has bidegree \((7-\beta,-e-1)\)
and zero first cohomology for \(\beta>7\) by Künneth. Thus
\(p=0\), and interchanging the equations gives the same
conclusion for \(q\).

### Why a first-order count can be misleading

The shortest illustration isolates a general issue of descent.
When the two normal forms are quadrics, the pencil meets the
conic of squares in two conjugate points over \(k(C)\). Indeed
the discriminant of the binary discriminant of the pencil is
\(16\operatorname{Res}(U,V)\) by expansion. This has a simple
zero at each of our nonempty set of attachments. Locally the
simple root of \(U\) crosses the root of \(V\) transversely,
and the other root contributes a unit. Thus the discriminant
is nonsquare, independently of the frames up to square factors.

Over the splitting field choose coordinates and generators with
\(U=x^2,\ V=y^2\). In the graded calculation (2) the traces of
\(x,y\) force the \(x\) coefficient of \(p\) and \(y\) coefficient
of \(q\) to vanish. Write \(p=b_1y,\ q=c_1 x\). Conjugation
interchanges the two matched axes and equations up to units,
so for any nonzero descending tuple both \(b_1,c_1\) are nonzero.
Through the next order the leading equations are
\(x^2+\tau b_1 y,\ y^2+\tau c_1 x\), with \(\tau^3=0\).
All new coefficients at order \(\tau^2\) vanish on \(C\), so
have total weight at least three. They cannot affect the
weight-two trace of \(xy\). On \(1,x,y,xy\) the last three
diagonal entries are each \(\tau^2 b_1 c_1\) and the first is
zero. Hence the next trace cannot vanish. This loss of all
nonzero lower symbols is compatible with the first-order count.

## Limitations

The bound concerns first-order symbols on actual high-degree
pairs. The residual has degree \(ab-4ef\). The construction does
not give small residual degree or integration to an arc. The
next test is whether the quadratic trace error lies in the
image of the linear trace map on all admissible new coefficients
of the same two degrees. The nonzero symbols have many lifts.
For a test of actual arcs allowing several lower orders, see
[rescaling and descent](rescaling_and_descent_of_normal_forms.md).

## Review

Independent reconstruction checked the general blowup sections,
the exceptional incidence counts, the matrix and both attachment
lengths, the filtered trace and its change of frame, the field
map and the two embedded motions. The dimension estimate requires
no independence assertion about the conditions at distinct roots.
The second-order control was checked separately by the pencil
discriminant and filtered multiplication on the four basis elements.
