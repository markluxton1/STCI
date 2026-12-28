---
id: STCI-R-0151
type: result
title: The four coordinates and the last layer cut by two surfaces
scope: "#scope"
statement: "#statement"
proofs:
  - name: linkage duality and the four coordinate sections
    at: "research/arguments/normal-geometry/incoming_coordinate_sections.md#the-boundary-in-every-twist"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#proof-scope"
  - name: the complete degree-b source and its generic rank
    at: "#testing-a-fixed-predecessor"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#proof-scope"
  - name: the quotient line of the penultimate equation module
    at: "research/arguments/normal-geometry/penultimate_equation_bundle.md#detecting-the-last-step-on-a-fixed-embedded-curve"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#proof-scope"
  - name: the least degrees that recover the predecessor as a primary component
    at: "#how-much-degree-it-takes-to-remove-the-last-layer"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#proof-scope"
---
# The four coordinates and the last layer cut by two surfaces

## Scope

Fix the quartic \(C=[s^4:s^3t:st^3:t^4]\subset P=\mathbf P^3\) over an
algebraically closed field of characteristic zero. Let \(5\le a\le b\),
\(4\mid ab\), \(m=ab/4\), \(s_0=a+b-4\). These degrees include every
possible sole-support pair by the [quartic exclusion](quartic_carrier_exclusion.md).
Twists in parentheses are ambient. A proposed predecessor \(Y\subset P\)
is pure of generic length \(m-1\) and reduced support \(C\). Its local
or generic transverse algebra may be non-Gorenstein.

## Statement

If \(X=V(F_a,G_b)\) has sole support \(C\), its unique pure predecessor
is the once-linked curve \(Y=X:C\). Restriction
\[
 H^0(X,\mathcal O_X(1))\longrightarrow H^0(Y,\mathcal O_Y(1))
\]
is an isomorphism of four-dimensional spaces. On \(X\) the ambient bundle
is the unique globally generated lift of \(\mathcal O_Y(1)\). The first
failure of surjectivity from \(X\) to \(Y\) in *any* twist occurs at
\(s_0-1=a+b-5\), the only exceptional twist. Its one-dimensional boundary
is dual to the omitted binary quartic \(s^2t^2\).
[All twists and individual lifts](../arguments/normal-geometry/incoming_coordinate_sections.md).

For a specified \(Y\), the complete degree-\(b\) equation space gives
one generic rank test. Together with coprimality it is necessary and
sufficient for an actual endpoint. A second test uses a map to the
line \(T=\omega_C(-s_0)\). At an actual endpoint the predecessor has
local Cohen–Macaulay type two precisely where the two defining surfaces
are both singular on \(C\). The common zero scheme, including its
multiplicities, is \(\operatorname{Fitt}_1(\omega_Y)\).
[Equation bundle and simultaneous singularities](../arguments/normal-geometry/penultimate_equation_bundle.md).

The [polar argument](shared_singularity.md) guarantees at least one
such point. Two complementary tests now apply. Given an integral
surface through \(Y\), use the [product of the relative ideals](carrier_predecessor.md).
Given the quotient with generically Gorenstein enlargement, use the
[two equation degrees](../arguments/equations/predecessor_residue_comparison.md#the-two-degree-tests).

The full \(C\)-primary component of an actual pair with just four degrees
of residual cycle can never be the predecessor of a sole-support pair
of any bidegree. When the generic endpoint is curvilinear, the exact
minimum residual degree for realizing its predecessor as a primary
component is \(t(t-3)+4\), where \(t\) is the least degree of an
equation through \(X\) smooth at the generic point of \(C\). When the
generic endpoint has embedding dimension two, two equations can never
realize that predecessor as their full \(C\)-primary component.

For degree recovery, the local determinant in rank three and the separate
[global wedge test](../arguments/normal-geometry/penultimate_equation_bundle.md#recovering-the-degrees-and-testing-the-minimum-quotient), use the minimum quotient of the embedded predecessor.

The [early-stage graph test](early_fifth_coordinate_loss.md) concerns
pure powers of the nilradical rather than the once-link. It forces the
omitted binary quartic to disappear by the pure third truncation in
hypothetical (6,6) and (5,8) sole-support pairs. This does not change the
terminal duality theorem or supply an existence test for such pairs.

## Testing a fixed predecessor

Write \(J=\mathcal I_Y\), \(I=\mathcal I_C\), \(H_d=H^0(P,J(d))\),
\(K=k(C)\), and \(V=J_\eta/I_\eta J_\eta\) at \(\eta=\eta_C\). Let
\(U_b\subset V\) be the \(K\)-span of the images of *all* degree-\(b\)
forms through \(Y\), using any generic frame of the twist. An actual
degree-\((a,b)\) endpoint containing \(Y\) exists if and only if

1. \(H_a,H_b\) are nonzero and no irreducible surface divides every
   form in both spaces.
2. \(\dim_K U_b<\dim_K V\).

Condition 1 gives a coprime pair. Choose \(F\in H_a\) avoiding the
finitely many factors fixed by \(H_b\), then \(G\in H_b\) avoiding
the factors of \(F\). The field is infinite. A nonzero linear form
at \(\eta\) brings \(F\) to degree \(b\) without changing its generic
direction. If condition 2 holds, Nakayama makes \((F,G)_\eta\) strictly
smaller than \(J_\eta\). The extra unit of length exhausts Bézout.

Conversely suppose the endpoint exists. At \(\eta\) the ideal of \(Y\)
in the transverse Artin Gorenstein algebra is its one-dimensional
socle. Linkage identifies that ideal along the whole curve with \(T\):
the once-link and \(Y\) are both pure, so generic equality identifies
their ideals. In particular \(I_\eta J_\eta\subset (F,G)_\eta\).
The sequence \(0\to\mathcal I_X\to J\to T\to0\) gives
\(H_d=(I_X)_d\) for every \(d\le s_0\), since \(T(d)\) has negative
degree there. Hence \(U_b\) is exactly the hyperplane
\((F,G)_\eta/I_\eta J_\eta\) in \(V\). Every proper pair in these two
source spaces gives this same ideal. The degree-\(a,b\) pieces recover
the two generators.
[Reverse linkage proof](../arguments/residuals/residual_liaison.md#2-the-residual-uniquely-remembers-the-complete-intersection).

In condition 2 one can equivalently require
\(\operatorname{Hom}_C(J/IJ,T)\ne0\) when condition 1 holds. Both
degrees have zero image under every such map by the negativity of
\(T(a),T(b)\). The resulting nonzero generic quotient forces the extra
length. Under these two conditions the Hom space is a line and every
nonzero map is surjective. The [adjugate sequence](../arguments/normal-geometry/penultimate_equation_bundle.md#the-adjugate-sequence-for-an-actual-last-step)
calculates \(J/IJ\). In generic symbol rank one its torsion is supported
on the common singular divisor. In rank zero it is a rank-three bundle.

For \(\dim_K V\ge3\), any coprime pair entails the last step by Nakayama
applied to its two individual sections. An actual endpoint has
\(\dim_K V\le3\) by the local three-generator presentation of the
once-link. Thus if \(\dim_K V\ge4\), condition 1 necessarily fails.
For three generators, existence is exactly condition 1. For two,
condition 2 tests whether the whole degree-\(b\) source spans at most a line.

## How much degree it takes to remove the last layer

Fix an actual endpoint \(X\) and its unique \(Y\). Every proper pair
through \(Y\), of ordered degrees \(c\le d\), satisfies \(c\ge a\)
and \(d\ge b\). Indeed \(J\) has no forms below degree \(a\) and, if
\(a<b\), all forms below degree \(b\) are multiples of \(F_a\). At
product \(ab\) this forces the same bidegree and the same ideal. In
particular, varying the bidegree while fixing the product cannot turn
the primary part of a pair with residual degree four into such a \(Y\).

Now require a proper pair through \(Y\) to have generic length
**exactly** \(m-1\) on \(C\), so \(Y\) is its full primary component.
If \(X_\eta\) has embedding dimension two, both equations have zero
linear part and the once-link has three minimal generators at \(\eta\).
Equality of its generic ideal with a two-generated ideal is impossible.

If \(X_\eta\) is curvilinear, the completed ideals of \(X,Y\) are
\((u,v^m)\), \((u,v^{m-1})\) respectively. Images of equations of
\(X\) in \(V\) span the line \([u]\). The smallest degree of a form
through \(X\) smooth at \(\eta\) is \(t=a\) or \(b\), and one of
the original generators has that degree and is smooth there. All
degree-\(<t\) forms through \(Y\) have zero image in \(V\).
All degree-\(\le s_0\) forms through \(Y\) belong to \(I_X\).
Consequently \(c\ge t\) and \(d\ge s_0+1\).

Both inequalities are attained together. Choose that original
generator \(E_t\). By Koszul vanishing, \(H_{s_0+1}\) maps onto
\(H^0(T(s_0+1))=H^0(\mathbf P^1,\mathcal O(2))\). A lift \(G'\) of
a nonzero binary quadratic has nonzero image in the complementary
direction \(V/\langle[u]\rangle\). The space \((I_X)_{s_0+1}\)
contains multiples of both original coprime equations and has no
fixed surface. Adding one of its sections to \(G'\) can therefore
avoid every factor of \(E_t\). The resulting proper pair has generic
ideal \(J_\eta\) by Nakayama. Purity identifies its full primary
component with \(Y\). Multiplying the two forms by suitable powers
of independent linear forms preserves their generic ideal and their
coprimality. Thus every ordered bidegree satisfying the two inequalities
is realized for this \(Y\). The exact minimum residual degree is
\[
 t(s_0+1)-4(m-1)=t(t-3)+4\ \ge14 .
\]
The construction also respects individual singularities on \(C\).
Choose \(E_t\) from the original pair when each generator is singular
somewhere. The generic first symbols of \(J\) span a line in
\(I/I^2\). Its saturation on \(C\), twisted by \(t\), has the
nonzero section given by \(E_t\). Its twist by \(s_0+1>t\) has
positive degree. Thus the higher mate's first symbol either vanishes
identically or has a zero on \(C\). One can even prescribe a shared
singular point of this comparison pair at any singular point \(p\) of
\(E_t\) on \(C\). If the other original generator is singular there,
the local presentation \(J=(F,G,\Delta)\) has all three generators
singular at \(p\). Otherwise its nonzero first symbol spans the line
at \(p\). A multiple of that generator of additional degree \(t-3\)
cancels the first symbol of the lift at \(p\). Vary the multiplier by
forms vanishing at \(p\) to avoid the finitely many factors of \(E_t\).
Since \(t-3\ge1\), this linear system has no fixed surface.

On either original carrier that is smooth at \(\eta\), the first mate
degree giving length \(m-1\) is exactly \(s_0+1\). Indeed that carrier
has a discrete valuation ring at \(\eta\), so every mate of order
\(m-1\) there has the same full \(C\)-primary part \(Y\). The preceding
construction works with the specified smooth-at-\(\eta\) generator.
In particular a deformation from \(m-1\) to \(m\) at fixed bidegree
cannot keep this carrier fixed.

## Proof scope

The coordinate argument uses the actual terminal polarization and
Serre duality in the linkage sequence. The source tests use purity,
the full global section spaces, and generic Nakayama. The minimum
residual construction lifts an actual binary quadratic and removes
common surface factors in its affine space of lifts. The
[homogeneous controls](../arguments/normal-geometry/penultimate_source_examples.md)
include a type-two candidate of the required length in every bidegree
in scope, whose equations have a common quadric, and a proper pair with
residual degree four on the fixed curve.
For an arbitrary quartic residual, [reverse linkage and its planar exception](../arguments/residuals/residual_liaison.md#recovering-a-pair-from-a-degree-four-link)
explain when the two equations can vary with the predecessor fixed.

## Limitations

Which embedded \(Y\) satisfy both source conditions for any bidegree
on this quartic in characteristic zero remains open. Local Gorenstein
covers and four hyperplane sections can coexist with a common fixed
quadric in every available pair of equations. The lower scheme in
the minimum-degree construction is the genuine predecessor of a
hypothetical endpoint. The [one-layer obstruction above that endpoint](smooth_surface_model_obstruction.md#the-next-layer)
concerns the opposite extension.
A family can change the embedded predecessor. For a proper family over
a discrete valuation ring making the last multiplicity jump, the genuine
generic residual must be a smooth geometrically rational quartic
specializing to \(C\).
[Specialization of the residual and predecessor](../arguments/residuals/residual_liaison.md#specializing-the-last-residual-quartic).

For a family of such primary parts, [the change in the minimum](moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts)
together with the factor condition detects exactly when the
generic ideal extends to a defining pair.
