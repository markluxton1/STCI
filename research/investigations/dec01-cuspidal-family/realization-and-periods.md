# Cuspidal family, realization geometry, and endpoint descent (December 1, 2026)

**Status:** retrospective of the Cuspidal Cubic Family conversation, including its
negative results. New calculations are provisional, self-checked in this
consolidation but not independently reviewed. Do not promote this investigation to
an established Result or infer a new unconditional UM1 class. The user requested preservation after questioning the speculative continuation;
the assistant recommended parking the reference-cut route. The subsequent
[second-pass audit](relative-conductor-realization-audit.md) reopens the
relative carrier/realization geometry.
Characteristic zero, algebraically closed ground field.

**Subsequent status.** [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md) gives a whole translated cycle with \(M_1=1\).
The ordinary norm exists on that source and fails cusp descent. The
earlier calculations apply in their stated charts. The older elliptic
full-inverse-support and mate questions and sole-support STCI remain open.

## Objective and outcome

For the fixed quartic \(C=[s^4:s^3t:st^3:t^4]\), write
\(C_{u,v}=[s^4:s^3t:ust^3:vt^4]\), \(uv\ne0\), ambient coordinates
\([z:x:y:w]\), \(A=xy,\ B=zw\). For an actual proper homogeneous CI of
degrees \(a,b\) with entire cycle \(\sum n_i[C_{u_i,v_i}]\), let
\(m=ab/4=\sum n_i\), \(q_i=u_i/v_i\),
\[
H(A,B)=\prod_i(A-q_iB)^{n_i},\quad
h_D(t)=H(1,t),\quad t=B/A,\quad M_1=\sum_i n_iq_i.
\]
The primary condition is the vanishing homogeneous coefficient
\([A^{m-1}B]H\), not a coordinate translation to make it vanish.

The investigation connects the cuspidal period to the opposite endpoint
linear systems, ramification of actual realization maps, degenerations of
embedded quartics, and framed specialization. The first pass set aside the reference-cut
proposal because the actual source had supplied no such cut.

## Existing inputs and navigation

- [Low-degree actual CI fibers](../../arguments/torus/low_degree_ci_chow_fibers.md),
  LC3–LC9a: actual quartic source chart, discriminant and reversal.
- [Marked endpoint incidence](../../arguments/torus/marked_chow_endpoint_incidence.md)
  and [spectral resonance](../../arguments/torus/spectral_resonance_endpoint_interpolation.md):
  the fixed cubic carrier, cusp linear system and collision-compatible
  weighted interpolation.
- [Cuspidal periods and relative classes](../../literature/cuspidal_periods_relative_classes.md):
  Rosenlicht–Serre, relative Koszul classes on a resolved conic pencil,
  del Pezzo period maps and the independent disjoint-divisor requirement.
- [Boundary modulus](../../arguments/torus/spectral_boundary_modulus.md):
  ordinary carrier norms for every actual translated-support pair, and
  its first-jet obstruction, which is nonzero in [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md).
- [Residual quadric Cartier geometry](../../arguments/torus/quadric_residual_cartier_geometry.md):
  spectral representatives on the fixed partial normalization are effective
  Cartier exactly for \(M_1=0\). Transfer from the actual source
  requires further hypotheses.
- [Marked cusp trace modules](../../arguments/torus/marked_cusp_trace_modules.md),
  [opposite endpoint compatibility](../../arguments/torus/opposite_endpoint_moment_compatibility.md),
  [resolved spectral endomorphism](../../arguments/torus/resolved_spectral_endomorphism.md):
  actual finite orders, stable trace and the distinction between cyclicity,
  generic trace and boundary descent.
- [First-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md),
  [Hilbert symplectic form](../../arguments/torus/chow_hilbert_symplectic_form.md),
  [quadric pencil residues](../../arguments/torus/quadric_pencil_endpoint_residues.md):
  already-established alternating source formula and opposite-end cancellation.
- The earlier branch
  [cuspidal descent](https://github.com/markluxton1/STCI/tree/codex/cuspidal-descent)
  contains the rank-two modulus, graph and separated longitudinal
  comparisons, including [multiplication to addition](https://github.com/markluxton1/STCI/blob/codex/cuspidal-descent/research/arguments/torus/spectral_cusp_pole_and_addition.md).
  These branch links are provenance, not claims that the branch is merged.

## 1. Spectral cusp and elliptic comparison

Let \(E:XZ^2=Y^3\) with normalization
\([U:V]\mapsto[U^3:UV^2:V^3]\), \(q=U/V\), origin \(O\) at \(q=0\),
cusp at \(q=\infty\). In local parameter \(t=1/q\),
\(\mathcal O_{E,\mathrm{cusp}}^\wedge=k[[t^2,t^3]]\).
The class of \(D-mO\), \(D=\sum n_i[q_i]\), in
\(J(\mathbf P^1,2\infty)=\operatorname{Pic}^0E\simeq\mathbb G_a\)
is \(M_1\) up to sign. Its normalized rational function is
\(h_D=1-M_1t+\cdots\). Triviality means the first coefficient vanishes.
There is no nonzero additive torsion in characteristic zero.

For \(u=c\) fixed, opposite marks
\(\alpha=v^2/u^3,\ \beta_-=v^3/u^4\) give
\([1:\alpha:\beta_-]=[cq^3:q:1]\). Three smooth points are collinear
iff their additive sum is zero. This is established in the fixed carrier
case, including Cartier weights. On general sources distinguish the
rational spectral map to \(E\), undefined at the shared endpoints, from
the genuine longitudinal projection \([z:w]\). The full spectral graph
has horizontal endpoint sections and vertical components; its Stein
algebra need not remember cycle weights. A cut of the actual finite
projection gives the correct weighted divisor \(4D\), but no independent
reference trivialization.

A chosen smoothing is
\(\eta^2=\xi^3+\lambda\xi\), with \(\xi=t^2,\eta=t^3\) at \(\lambda=0\).
The products \(u\alpha=t^2,\ u\beta_-=v\alpha=t^3,\ v\beta_-=t^4\)
form the rank-one matrix
\[
\begin{pmatrix}\xi&\eta\\\eta&\xi^2+\lambda\end{pmatrix}.
\]
For paired linear endpoint systems \(v=A_0+B_0u\) and
\(\beta_-=C_0+D_0\alpha\), eliminating the factors gives
\(\xi^2-(B_0+D_0)\eta+B_0D_0\xi+\lambda-A_0C_0=0\).
For \(\lambda=0\) this is the missing-first-jet condition; more
general paired polynomial systems use the reciprocal-scaling invariant
resultant. This is a model of invariant endpoint incidence, not an
elliptic deformation of arbitrary actual CIs.
The [fixed Weierstrass line construction](../../arguments/torus/elliptic_line_and_translated_quartics.md)
realizes the comparison on a fixed quartic surface and identifies the
boundary cycle in its homogeneous lift.

The pencil \(t=\eta/\xi\) on the smooth elliptic curve has poles at
the origin and \(\tau=(0,0)\), a nonzero 2-torsion point.
Resolving it yields \(\xi^2-t^2\xi+\lambda=0\); at \(\lambda=0\)
the two rational branches \(\xi=0,t^2\) meet with contact two.
The involution \(\xi\mapsto t^2-\xi\) on the smooth fiber is
\(P\mapsto\tau-P\). It exchanges the limiting branches and acts as
negation on the degree-zero Picard group. The gluing algebra of the
two branches is the length-two intersection; functions must match
value and first derivative. Degree-zero line bundles are glued by
\(1+ct\) modulo \(t^2\) and constants, with addition of \(c\).
Contracting one rational component gives the ordinary cusp.
The resolved pencil has multidegree \((1,1)\), the contracted
polarization \((1,0)\); do not equate them. On the cusp the
pullback of \(O_E(O)\) has two sections upstairs but only one
downstairs. A rank-one torsion-free sheaf, not a line bundle,
can retain the full normalization pencil.

The combined longitudinal/spectral conic model has fibers
\(Vxy=USTr^2\) in the joining plane \([Sr:x:y:Tr]\).
At the two corners where both sides' coefficients vanish the fiber is
a whole plane; the incidence is not everywhere a flat conic bundle.

## 2. Coalescing two fixed points: multiplication and addition

The research lead's projective interpretation: fixing the ordered pair
\(\infty,1/\delta\) gives
\(T_c(q)=(1-\delta c)q+c\),
\(T_cT_d=T_{c+d-\delta cd}\).
For \(\delta\ne0\) the coordinate \(1-\delta c\) is multiplicative;
at \(\delta=0\) this becomes translation. Retain the length-two
subscheme and the limiting family of groups (not the full stabilizer
of the doubled point, which also contains dilations).
The gluing algebra \(k[t]/(t(t-\delta))\) has normalized units
\(1+ct\), with law \(c+d+\delta cd\). The divided difference
\[
\frac{1-h_D(\delta)}{\delta}\ \longrightarrow\ M_1
\]
gives the additive limit. The equation \(h_D(\delta)=1\) must be
divided by \(\delta\) before specialization; it is not automatically
an identity for fixed balanced spectra on nonzero fibers.
This is the established Rosenlicht/Serre and Ferrand pinching
mechanism; see [Ferrand](https://www.numdam.org/articles/10.24033/bsmf.2455/)
and [Sekiguchi–Suwa](https://www.jstage.jst.go.jp/article/math1924/29/2/29_2_221/_article/-char/en).
Two rational components joined in two distinct points have
\(\operatorname{Pic}^0=\mathbb G_m\); a tangential length-two
attachment gives \(\mathbb G_a\). These are analogous to the
node/cusp of one rational normalization. Kodaira-type terminology is
only a description of the compact curve configurations here, not a
claim about a minimal elliptic surface model.

## 3. Actual realization branching, as opposed to spectral collision

The reviewed LC9 chart of invariant quartic pairs has parameters
\((\rho,\beta,\gamma,c_4)\), \(\rho c_4\ne0\):
\[
 F=x^4+\rho\beta z^2xy-\rho z^3w,\quad
 G=y^4+\rho^{-1}\gamma xyw^2+\rho^{-1}c_4zw^3.
\]
The coefficients are \(c_2=-\beta\gamma,\ c_3=\gamma-c_4\beta\).
After removing \(\rho\), set \(r=\beta,\ s=-\gamma/c_4\); then
\((r+s,rs)=(-c_3/c_4,c_2/c_4)\).
This is the symmetric quotient, branched along \(r=s\), or
\(c_3^2-4c_4c_2=0\). Actual reversal sends
\((\rho,\beta)\mapsto(-c_4/\rho,-c_3/c_4-\beta)\).
Spectral negation comes from \(x\mapsto-x\) with \(\rho\) fixed:
\(\beta,\gamma\) change sign. It commutes with reversal modulo the
intrinsic sign action on these invariant ideals. Reversal preserves
\(q\); it is not spectral negation. A negation-invariant divisor
has zero additive period, but most centered divisors need not be
negation-invariant.

For \(c_4=1,c_2=\lambda,c_3=-b\) the cover is
\(\beta^2-b\beta+\lambda=0\).
At fixed nonzero \(\lambda\) it is rational, with \(b=\beta+\lambda/\beta\).
At \(\lambda=0\) the branches meet transversely. The elliptic type
III model above is obtained by the chosen ramified base change
\(b=t^2\), and is not intrinsic to this cover.
Mark a spectral root \(q\) instead, so \(b=q^3+\lambda q+1/q\).
Then \(y=q(2\beta-b)\) satisfies
\[
y^2=(q^4+\lambda q^2+1)^2-4\lambda q^2 .
\]
For generic parameters the double cover is of genus three (eight
simple branch points). The negation quotient \(x=q^2\) is the
genus-one quartic \(y^2=(x^2+\lambda x+1)^2-4\lambda x\).
At \(\lambda=0\) it has two rational components meeting at two nodes.
Sheet reversal changes \(y\) to \(-y\); spectral negation fixes \(y\)
and changes \(q\) to \(-q\). The negation quotient loses odd spectral
information, so its additive degeneration cannot by itself give \(M_1\).

An actual-source slice permitting collision *without collision of
spectral roots* is \(c_2=\lambda,c_4=1-2sx\) in the marked quotient,
now \(y^2=(x^2+(\lambda-2s)x+1)^2-4\lambda x(1-2sx)\).
At \(\lambda=0\), the two rational branches \(y=\pm(x^2-2sx+1)\)
meet at \(s\pm\sqrt{s^2-1}\); at \(s=1\) they meet tangentially at
\(x=1\). There \(c_4=-1,c_3=c_2=0\), \(H=A^4-B^4\), with four
distinct roots and actual binomial CI at \(\rho=1,\beta=0\).
The collision is interior, but other points on the compact slice
have \(c_4=0\) or invalid marks. In scale-normalized marked coordinates
\(a=c_2/q^2,\ d=c_4/q^4,\ z'=\beta q\), the equation is
\(dz'^2-(1+a+d)z'+a=0\). On \(a=0\) the branches
\(z'=0,dz'=1+d\) meet transversely at \(d=-1\). The tangency is
second-order contact of a chosen slice with this intrinsic locus.
There is no canonical genus-one slice yet.

An alternative degeneration at \(\lambda=0\) varies \(c_4=d\)
in the quotient \(y^2=(x^2+d)^2\), coalescing its two nodes at zero
as \(d\to0\). That loses the interior condition. If the leading
homogeneous coefficient instead vanishes, the corresponding marks
approach infinity; the unquotiented four attachments retain
higher jets. These were possibilities, not developed actual-source
theorems. No nonzero homomorphism from a proper elliptic Jacobian
to \(\mathbb G_a\) can explain a smooth-fiber comparison.

### Higher-degree check (not a proposed classification program)

Fix \(\rho=1\) and the weight-four carrier above. A degree-eight
weight-24 mate, normalized at \(y^8\), has spectral polynomial
\[
P_\beta=q^8+(1-\beta q)(a_5q^5+a_4q^4)
 +(1-\beta q)^2(cq^2+dq+e).
\]
The monomials are \(y^8,xy^5w^2,zy^4w^3,x^2y^2w^4,zxyw^5,z^2w^6\).
With \(e\ne0\) the pair misses the boundary vertices, has nonzero
spectral roots and each root satisfies \(1-\beta q\ne0\); the torus
intersection exhausts Bézout by length. For \(P=q^8-1\), compare
constant through degree three: \(e=-1,d=-2\beta,c=-3\beta^2\),
\(4\beta^3=0\). The remaining equations solve
\(a_4=3\beta^4,a_5=3\beta^5\) and impose no stronger condition.
Thus the fixed-scale chart has a triple point, not just a double
point. For the slice \(P_h=q^8-3h^2q^6+4hq^3-1\) the same coefficient
comparison gives \(\beta^3=h\), with the degree-six equation redundant.
Near \(h=0\) the eight spectral roots stay distinct. This is a
chosen three-sheet slice of actual invariant sources, not a global
degree-three map or a classification of (4,8) realizations.
A general \((4,4k)\) study was suggested but the user explicitly
redirected toward structural relationships. No equality between
ramification order and semigroup gap count is asserted.
