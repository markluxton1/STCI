# Recovering actual forms from marked neighborhoods

Let \(C=[s^4:s^3t:st^3:t^4]\subset M=\mathbf P^3_k\), with \(k\)
algebraically closed of characteristic zero. The two forms in a defining
pair must descend with their **given twists in the same embedding**.

## Complete sections along the curve

[Hironaka–Matsumura, Theorem 3.3](https://doi.org/10.2969/jmsj/02010052)
gives G3 for a connected positive-dimensional closed subvariety of
projective space here. The direction of [Speiser, Theorem 3.1](https://doi.org/10.1017/S0027763000018717)
used here goes from G3 and meeting every divisor to bijectivity of
formal restriction for locally free coherent sheaves, on a projective
Gorenstein variety smooth along the mark. Each hypersurface meets \(C\),
so in particular
\[
 H^0(M,\mathcal O_M(d))\simeq
 H^0(\widehat M_C,\widehat{\mathcal O_M(d)}).
\]
See also the [direct proof by rational sections](../residuals/formal_residual_visibility.md#5-full-formal-geometry-can-carry-global-information-the-g3-qualification).
This recovers every globally compatible section at all orders. For two
such sections the [formal support criterion](../residuals/formal_residual_visibility.md#6-an-exact-construction-oriented-reformulation)
also requires their ideal to contain some power of the completed mark
ideal and to lie in that ideal. A residual germ alone omits disjoint
components.

Inside an **integral** hypersurface a proper mate cutting an ample
Cartier divisor supported on \(C\) gives G3 conditionally. The
hypersurface is \(S_2\) and the ample support meets every curve.
[Bădescu, Corollary 9.26 and Theorem 10.7](https://cjhb.site/Files.php/Books/Geometry/badescu_l_projective_geometry_and_formal_geometry.pdf)
then give the Lefschetz condition even on such a singular carrier.
This use already assumes the mate.

The ruling of \(Q=V(x_0x_3-x_1x_2)\) retracts onto its graph \(C\).
An ambient first-neighborhood retraction would instead split the tangent
sequence. Composing with the Euler surjection would give a surjection
\(\mathcal O_{\mathbf P^1}(4)^4\to\mathcal O_{\mathbf P^1}(2)\),
which is impossible. With \(a=x_1/x_0,\ b=x_2/x_0,\ c=x_3/x_0\),
\(u=b-a^3,\ v=c-ab\), the [actual transition](../../investigations/proof-audit/dec31-source-reconciliation/earlier/Symmetry-of-Geometry-Roadmap.md#follow-the-same-intersection-through-its-representations)
is \(x_2/x_3=a^{-1}-a^{-5}v\bmod (u,v)^2\).

## Whole surfaces and whole cuts

For forms \(F,G\) of degrees \(a,b>0\) defining a proper intersection,
fix \(r,s\ge1\). On **all** of \(V(F^r)\) restriction of degree \(d\)
sections is onto, and bijective if \(ra>d\), by the hypersurface
sequence and intermediate cohomology vanishing on \(M\).
For \(V(F^r,G^s)\) the Koszul resolution gives surjectivity and
bijectivity if \(\min(ra,sb)>d\). For the same rectangular system see
[the fixed-predecessor colon](../linkage/rectangular_powers.md).
Faltings' effective Lefschetz theorem as in
[Bădescu, Theorem 10.3](https://cjhb.site/Files.php/Books/Geometry/badescu_l_projective_geometry_and_formal_geometry.pdf)
algebraizes a formal vector bundle along an integral surface in \(M\)
on a neighborhood. The complement is finite, with
[reflexive extension](https://stacks.math.columbia.edu/tag/0AVT)
across it. Local freeness over this complement, algebraization of
arbitrary formal ideals and existence of prescribed presentations do
not follow.

## Finite tests with different inputs

* On a split smooth quadric a Cartier curve of type
  \((\alpha,\beta)\), \(\alpha,\beta\ge1\), has
  [unique degree-\(d\) recovery](global_equation_jets.md#an-explicit-family-bound-from-a-quadric-flag)
  modulo \(\mathcal I_C^N\) if \(N\min(2,\alpha,\beta)>d\ge0\).
  For \(C\), [sextic recovery](global_equation_jets.md#the-exact-minimum-sextic-cutoff-is-order-five)
  already holds at order five, modulo \(\mathcal I_C^6\). In contrast
  the order-two projection on the 23-dimensional double-sextic source
  has kernel \(kq^3\) for \(q\) defining \(Q\) and image of dimension
  22 inside 33. The [partial collision](../residuals/primary_specialization.md#the-sextic-comparison)
  changes contact in this kernel.
* For **given** nonzero homogeneous forms through \(C\) of positive
  degrees \(a,b\), let \(m=ab/4\) be integral. Length \(m\) modulo
  the \((m+1)\)-st maximal ideal power at \(\eta_C\) is
  [necessary and sufficient](../residuals/finite_normal_jets.md#2-integral-curve-certificate).
  Nakayama forces finite length. Removing a common factor of degree
  \(c\) away from the generic mark would give
  \(ab\le(a-c)(b-c)\), forcing \(c=0\). A known proper pair needs
  only the \(m\)-th power. The [relative Jacobian test](jacobian_radical_support.md)
  \(J:D=\sqrt J\) assumes properness and avoidance of \(x_0=x_3=0\)
  in characteristic zero.
* Partial tests of fixed depth can fail as degrees grow.
  [R-0080](../../results/fixed_depth_determinant_incidence.md) gives
  reduced proper CIs of length one on \(C\) with residual degree \(ab-4\)
  for every \(L\ge1\), even \(a\ge L+4,\ b\ge L+4\). Both carriers
  can be normal integral and smooth along \(C\) with every
  \(\eta_j(H)=0\) for homogeneous \(H\in I_C,\ j\deg H\le L\).
  [R-0168](../../results/fixed_quadric_symbolic_growth.md) over
  \(\mathbf C\) gives normal integral lifts of degree \(a\ge n+4\)
  with the same quadric section, derivative and first \(n\) residual
  schemes and different symbolic slopes.

## Lower terms and a common homogeneous source

Over \(K=k(C)\) a simultaneous marked coordinate change retains
information lost by separate changes. For \(f,g\in K[[u,v]]\) through
the origin let \(D'\) be continuous \(K\)-derivations preserving the
maximal ideal and \(d_f\) differentiation of \(f\) modulo \(f\).
The [relative first-order difference](../../investigations/proof-audit/dec31-source-reconciliation/pages/explorations.md)
is \(D'/(\ker d_f+\ker d_g)\), by subtracting diagonal variations.
For \(u,u-v^m,\ m\ge2\) it is \((v)/(v^m)\), of which the first
determinant sees only the linear coefficient.

[R-0226](../../results/rescaling_and_descent_of_normal_forms.md)
starts with a finite flat rank-\(ef\) formal one-parameter pair
through the origin with special coprime leading forms \(U,V\) of
degrees \(e,f\) and generic support still the origin. A drop in order
yields polynomials over \(K\) with those top forms, some nonzero
positive-degree lower terms, and only the origin as common geometric
zero. Conversely such a pair deforms the **homogeneous** pair. For
equal orders \(e=f\ge2\) and general polynomial coefficients of positive
degree bounds, one lower degree is possible over \(\overline K\) only
at \(e-1\) and never suffices over \(K\).

The [ruled-surface model](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-pencils-on-the-ruled-surface.md)
and [cubic double cover](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-normalization-and-the-cubic-double-cover.md)
are provisional. At depth \(n\) in consecutive degrees on \(\mathbb F_1\)
the pencil has class \(nS+ef_{\rm rul}\) for negative section \(S\)
and ruling fiber \(f_{\rm rul}\). Its base scheme must be supported
on \(S\), with square sum \(n(2e-n)\) over successive centers.
The trace on \(S\) omits infinitely near contributions. For general
\((e,n)=(3,2)\) the proposed projective completion locus has genus-one
normalization. Failure of exact depth-two descent over \(k(t)\)
is claimed for **very general** polynomial cubic top pairs of positive
coefficient degree bounds, outside a countable union of proper closed
sets.

Even rational lower terms must be in the common image of the two
original \(k\)-spaces of forms. [Scalar extension](global_equation_jets.md#1-scalar-extension-can-manufacture-a-false-global-witness)
can enlarge the image. Compare a [single pointed cut](../carriers/branch_conductor_and_pencil.md#one-rational-mark-and-seven-deleted-points)
and [joint endpoint projection](../torus/joint_endpoint_projection.md).
The [marked-plane potential](../../investigations/contact-and-singular-carriers/projection/hyperplane-potential.md#result)
is a separate investigation-level reformulation for \(4\mid ab\)
and \(\sigma=a+b-4\ge0\). A nonzero trace-free degree-\(\sigma\)
function on the marked plane incidence, regular off the marked
tangencies, must be annihilated by **two coprime** homogeneous
operators of degrees \(a,b\), differentiating as the root moves.
A large space with a common factor does not supply that pair.

In the provisional [boundary and moving sections comparison](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-boundary-and-moving-sections.md)
on \(\mathbb F_1\), descent from depth \(n\) to \(n-1\) gives the
specified cycle law \([Z_*]=[Z_-]+\operatorname{div}_S(\Theta)\):
poles can remove boundary contributions. Recentering a successful
geometric pencil by \(z=\ell(t)\) gives special rational completions
at every displayed depth, not a statement of minimal depth or general
rational descent. This is distinct from very-general cubic nonexistence.
