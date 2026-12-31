# 2. The simultaneous geometry of two surfaces

Let \(C=C_0=[s^4:s^3t:st^3:t^4]\) and let \(Y=V(F_a,G_b)\) be an
**actual proper** homogeneous intersection containing \(C\), over an
algebraically closed field. Write its fundamental cycle as
\[
[Y]=m[C]+R,\qquad \deg R=ab-4m.
\]
The effective residual cycle \(R\) has no \(C\)-component. The STCI question
asks whether \(R=0\) is possible in characteristic zero. Neither residual
support nor its absence is a premise for the general geometry below.

For degrees admitting a proper pair, one can equivalently ask for the attainable
generic lengths and define \(\rho(a,b)=\min\deg R=ab-4\max m\), over actual
pairs of those degrees. This is a way to organize constructions and residual
bounds, not a newly computed invariant. No monotonicity in a or b is assumed.
A new attainable multiplicity or an actual residual transfer can be useful even
when \(\rho\) is not determined or the residual remains positive.

Further comparisons use the [actual complete-intersection blowup](../../arguments/residuals/blowup_residual_geometry.md),
the [Cox special fiber and ordinary-power section defects](../../arguments/torus/cox_fiber_and_power_defects.md),
and [genus and threshold limits](../../arguments/carriers/genus_and_threshold_limits.md). Each distinguishes
invariants of the full thickening from those of its reduced curve. The
[pencil Milnor identity](../../arguments/carriers/pencil_milnor_budget.md) supplies a general comparison;
its quartic inequality follows from stronger local bounds and adds no independent
quartic obstruction.

## 2.1 Generic length and common normal directions

At \(\eta_C\) the ambient local ring is regular of dimension two, with
residue field \(K=k(C)\). Complete it as \(K[[u,v]]\), retaining the choice
of coefficient field. The local ideal \(J=(F,G)\) is primary to \((u,v)\)
and
\[
m=\ell(K[[u,v]]/J).
\]
If \(r,s\) are the exact generic normal orders of the chosen equations,
then \(m\ge rs\), with equality precisely when their initial binary forms
have no common projective zero over \(\overline K\). This is about the
normal cone, not a common global surface factor. When the initial forms
share a factor, actual cancellation and successive transforms determine the
remaining length. For example \((u,u+v^N)=(u,v^N)\) has length \(N\)
although its displayed first symbols are unchanged as \(N\) varies.

The full initial **ideal** includes cancellation-generated equations. The
orders \(r,s\) here refer to the displayed pair. In the
[complete-intersection bridge](../formal-normal-geometry/from_symbols_to_equations.md#35-the-actual-complete-intersection-bridge)
the same letters denote the degrees of the minimal generators of the full
initial ideal. The [filtration account](../formal-normal-geometry/normal_filtration_boundaries.md)
separates generic cancellation from failure of relations to extend at a
special point of \(C\).

The [normalized branch dictionary](../../arguments/carriers/numerical_surface_pullback.md#branch-valuations-and-the-actual-first-blowup) makes the generic length formula compatible with the actual first graph on a specified integral carrier. If \((e_i,f_i,n_i)\) are the branch ideal valuation, mapping degree and mate valuation, then \(p=\sum_i e_if_i\), \(m=\sum_i n_if_i\), and the coefficient of each horizontal first-normal root on the strict intersection is the pushforward of \(n_i-qe_i\). Special exceptional coefficients record the normalized principalization corrections, not the Rees valuations of the full CI ideal. The exact marked-ideal Hodge gap and [ruling-cluster matrix test](../../arguments/carriers/numerical_surface_pullback.md#cartier-test-divisors-and-the-degree-three-per-order-boundary) constrain these same vectors. These comparisons were independently reconstructed on November 23, 2026, at the scope recorded in the linked numerical-pullback owner.

## 2.2 The common graph and its two contractions

In characteristic zero, set
\[
B=\operatorname{Bl}_C\mathbf P^3,\quad H=\pi^*\mathcal O(1),\quad
E=\pi^{-1}(C),\quad L=3H-E,\quad Q'=2H-E.
\]
The balanced normal bundle makes \(E\cong\mathbf P^1\times\mathbf P^1\).
The cubics through \(C\) give the other contraction
\(\phi:B=\operatorname{Bl}_\Gamma V_5\to V_5\), with exceptional \(Q'\)
over a smooth conic. The [two-blowup proof](../../arguments/residuals/blowup_residual_geometry.md)
contains the actual section dictionary, the anticanonical image
\(\Sigma=\phi(E)\), its normalization and conductor, and both projection
maps. In particular, for \(a\ge3r\),
\[
H^0(\mathbf P^3,I_C^r(a))
=H^0(V_5,I_\Gamma^{a-3r}(a-2r)).
\]
These are sheaf-power section spaces with actual constant coefficients,
not arbitrary function-field symbols.

The strict surfaces have classes \(aH-rE,bH-sE\) and intersect properly
in a curve \(W\). Its actual cycle satisfies
\[
\pi_*[W]=(m-rs)[C]+R.
\]
The coefficient \(m-rs\) follows from the local plane-germ blowup formula,
including residue degrees; equality of Chow classes alone would not prove
this cycle assertion. Horizontal curves in \(E\) record generic remaining
contact. Vertical curves map to points. Curves outside \(E\) are the actual
residual transforms, so
\[
R=0\quad\Longleftrightarrow\quad\operatorname{Supp}W\subset E.
\]
The weaker condition \(\phi(W)\subset\Sigma\) is insufficient:
\(\phi^{-1}(\Sigma)=E\cup Q'\), and trisecant residual lines in \(Q'\)
contract to points under \(\phi\). An exceptional curve is not automatically
an additional component downstairs.

The [ample strict-carrier compression](../../arguments/residuals/strict_carrier_picard_compression.md#lefschetz-compression-on-ample-strict-carriers) transfers the actual-index method to a smooth sole-support strict intersection on the first blowup. If its multiplicity is \(c\) and the ample strict carrier is generically regular along it, then its index lcm \(R\) satisfies \(c/R\mid\gcd(a,p)\). Under the stated section-lifting inequalities, a nontrivial quotient gives a lower-degree ambient mate. On the \((3p,4q)\) edge with \(p\le q\) those inequalities hold. In particular the entirely-thick \((6,8;2,2)\) case has a generically curvilinear first strict intersection, a normal general strict octic and an actual index-eight point (LC4). This uses R-0077 and the characteristic-zero low-degree exclusion; it neither proves normality of the original octic nor excludes the pair. The scoped correctness reconstruction of November 23, 2026 is recorded in the linked proof owner.

The [pointwise graph resultant and finite modification formulas](../../arguments/residuals/first_graph_finite_transfer.md#socle-defects-on-the-two-presentations-of-the-first-graph) identify the divided exceptional resultant with \((c-1)\Theta+D_{\rm top}\) for a generically curvilinear sole-support strict CI, where \(\Theta\) is tangency of its normal line to the exceptional surface. This is the specialization of [CF1--CF4](../../arguments/normal-geometry/curvilinear_genus_and_defects.md#cartier-cuts-and-finite-modifications-of-the-saturated-filtration), valid for actual Cartier cuts and finite modifications of curvilinear thickenings in arbitrary smooth ambient threefolds. On the \((3p,4q)\) edge, the finite map to the image quintic CI in \(V_5\) has length defect \(pq(q-1)\) at the marked point, with pointwise top-defect change \((c-1)\xi-(q-1)\), \(\xi=0,1\) from the actual conormal modification. The [marked-line obstruction ML9](../../arguments/residuals/marked_line_local_geometry.md#all-orders-the-marked-line-comparison-by-interpolation) eliminates primitivity at the prescribed marked point for every mixed \((3p,4q)\) edge pair with \(2\le p\le q\), without ADE or normality assumptions. Thus the globally primitive mixed \((6,8)\) row is excluded, not merely conditionally: only the mixed slope-four and endpoint slope-five rows remain there, with positive marked defect in the mixed row. Of the five necessary global primitive order pairs on the full edge, mixed directions survive this test only at \((10,4),(21,3)\); endpoint directions remain subject to their separate splitting and line contact. The [full marked finite-modification lattice](../../arguments/residuals/marked_line_local_geometry.md#full-marked-finite-modification-lattice-in-the-primitive-at-the-point-stratum) identifies the completed image ideal for \(q=2\) in the primitive graph stratum as \((y^2-x^2t,t^{2p})\), with multiplication defects \(D_j=2\lfloor j/2\rfloor\); for a generically regular image carrier the local index is two (marked \(D_{2p+1}\)) or \(4p\) (multiplicity at least three). The opposite [smooth marked image-carrier lane](../../arguments/residuals/smooth_marked_image_geometry.md#the-opposite-marked-stratum-a-smooth-image-carrier-and-a-forced-graph-defect) gives strict equations \(xv=t^{2p},v^q=0\), defects \(D_j=\lfloor j/(2p)\rfloor\) and marked index \(2p\) on the strict carrier. A degree-two image mate there would descend to an original degree-four mate by exact conic trace cancellation, so is excluded. For \(q=2\) and an integral smaller image carrier its minimal image mate degree is therefore four; for \(p=2\) an actual index-eight point away from the smooth marked point is forced. These deductions were independently reconstructed on November 23, 2026, at the scopes recorded in the linked proof owners.

The [edge recovery theorem SC6](../../arguments/residuals/first_graph_finite_transfer.md#recovering-generic-curvilinearity-in-all-orders-on-a-subset-of-the-edge) shows that on the mixed \((6,4q;2,q)\) edge the strict sextic always has order one, and for \(q\ge2\) a general strict carrier of the other equation is normal with at least \(9q-10\) distinct moving index-\(4q\) points. The first strict CI must be nonprimitive somewhere for \(q>2\). Across the full \((3p,4q)\) edge, global primitivity on the graph has only the five necessary order pairs \((2,2),(5,19),(6,8),(10,4),(21,3)\), by the [primitive edge arithmetic](../../arguments/residuals/first_graph_finite_transfer.md#primitive-graph-structures-on-the-full-degree-threefour-slope-edge). This is not the classical primitive list on \(C_0\); it applies to the first strict intersection. The [normal K3 torsion theorem](../../arguments/carriers/normal_carrier_symbolic_torsion.md#a-uniform-torsion-bound-on-normal-k3-carriers) also gives an all-mate-degree bound \(R\le16\) on globally ADE degree-two image carriers in \(V_5\), with a mate there in degree at most eight; conic vanishing for an actual lift to the original problem is separate. These results were independently reconstructed on November 23, 2026, at the scopes recorded in the linked proof owners.

For the fixed image of \(E\) in \(V_5\) the
[doubled conductor comparison](../../arguments/residuals/blowup_residual_geometry.md#descent-of-symbols-through-the-doubled-conductor)
tests first symbols against the entire first neighborhood of the
conic, including ramification. A different projection, to the
[two endpoint pencils](../../arguments/torus/joint_endpoint_projection.md#two-blowups-and-the-residual-degree-that-survives-projection),
bounds \(2(T_0+T_\infty)\le d\le ab-4m\). Here \(d\) is the
off-quadric residual degree and \(T_0,T_\infty\) count only the weighted
longitudinal orders on attached branches with distinct leading
directions. This provisional comparison does not count the full
primary attachment. Axis, diagonal and contracted joining-line
contributions require separate accounting.

## 2.3 Numerical capacity and its precise meaning

Put \(\delta=\deg R\) and
\[
K=16(as+br)-7ab-28rs.
\]
The effective exceptional cycle and nef \(L\) give \(5\delta\ge K\).
If no residual component lies on the containing quadric, the stronger
\(\delta\ge K\) holds. [Exact slack and equality proofs](../../arguments/residuals/blowup_residual_geometry.md#supporting-nef-bounds-exact-slack-and-equality-controls)
identify the role of trisecant rulings, the complete nef cone of this graph,
and the improvement obtainable only after supplying an actual lower bound
on horizontal root slope. No normality or integral-carrier assumption is
needed for these graph inequalities.

At a hypothetical supported endpoint, \(m=ab/4\), so \(4\mid ab\) and
\(K\le0\). Neither equation may contain the smooth quadric: restricting
its mate there would require a divisor of type \((b,b)\) supported on the
unbalanced \((1,3)\) curve. Restricting each equation with exact normal
order to that quadric therefore gives \(a\ge3r,b\ge3s\). These are
necessary conditions, not exhaustion of higher-degree pairs.

There is a uniform geometric consequence of \(K\le0\):
\[
\frac{m-rs}{m}\ge\frac{16\sqrt{15}-30}{49}>0.6524.
\]
The [derivation](../../arguments/residuals/blowup_residual_geometry.md#uniform-remaining-contact-after-the-first-blowup)
uses AM–GM and the local length inequality. Thus any supported pair must
retain over 65.2 percent of its generic length after the first blowup.
This is remaining generic contact, not residual degree or a contradiction.
The [generic contact-depth theorem](../../arguments/residuals/generic_contact_depth.md) gives a
different, power-invariant necessary condition with a quantitative tail;
its local examples explain why depth alone cannot prove nonexistence.

## 2.4 Three residual operations and three attachment quantities

Remove the **full** \(C\)-primary component \(T\) to obtain a linked
residual \(Z\) with cycle \(R\). By contrast the once-link \(Y:C\) has
cycle \((m-1)[C]+R\) and fixed degree \(ab-4\). It is flat through proper
CI multiplicity jumps; full-primary extraction need not be flat. The
[reverse-linkage proof](../../arguments/residuals/residual_liaison.md) recovers the defining equations
from the once-linked embedded curve and identifies the correct deformation
space.

The [full-primary equation module](../../arguments/residuals/residual_capacity_and_constructions.md)
gives the exact marked attachment divisor
\[
C\cap Z=\operatorname{div}(\operatorname{tors}E_T)+
\operatorname{div}(\det\bar\rho).
\]
The non-lci example there has a unit determinant but marked attachment
length two, all in torsion; full thick attachment has length six. Neither
may be substituted for the valuative branch-contact cycle. The general
scheme-theoretic estimate is
\(\ell(C\cap Z)\le3\deg R\), improved to coefficient two when the
quadric avoids residual components. Its sharp actual quadric family shows
why full attachment cannot replace marked attachment.

On an integral carrier, the [normalization capacity proof](../../arguments/carriers/normalization_residual_capacity.md)
uses the nef bundle from principalizing \(I_C\) to bound the actual valuation
vector. It includes normal, nonnormal singleton and multibranch cases,
positive-denominator checks and integer improvements. A zero Hodge gap is
left open, rather than treated as a construction. [Prescribed A-type
carriers](../../arguments/carriers/prescribed_singular_carriers.md) realize arbitrary local indices
and smooth class-cancelling residuals, demonstrating the separate local
class and global divisor-relation requirements.

## 2.5 Actual sources, finite jets, and formal visibility

A [general pair in every degree \(a,b\ge4\)](../../arguments/residuals/residual_global_models.md)
has a smooth integral residual of degree \(ab-4\), genus
\((a+b-4)(ab-8)/2\), and \(4(a+b)-14\) transverse marked attachments.
The attachment morphism is dominant. In the sufficient range \(a,b\ge7\),
**every** effective attachment divisor of that degree, including all contact
at one point, is realized by smooth integral residual geometry. These
constructions keep generic multiplicity one and do not absorb the residual.
The full proofs retain the actual homogeneous source and compatible-jet
lifting thresholds.

At fixed degrees there is an exact [finite normal-jet certificate](../../arguments/residuals/finite_normal_jets.md),
valid even for singular integral curves and with a weighted reducible
extension. It does not supply a bound on possible witness degrees.
[R-0025](../../results/ci_fixed_sextic_jet_rigidity.md) replaces its finite
rank dependence by normalization and three boundary valuations for one
fixed sextic. Every degree-\(b\) proper mate has branch order at most
\(\lfloor b/2\rfloor\); at degree sixteen this gives sharp bounds
\(m_C\le16\), \(\deg R\ge32\). In characteristic zero the even-degree
maximizers define the same ideal as the corresponding quadric power.
The record keeps the older rank-683 kernel certificate as independent
evidence and states the precise positive-characteristic limitations.
No theorem about other sextics follows.

The [full formal criterion](../../arguments/residuals/formal_residual_visibility.md) distinguishes a
generic normal algebra from the completed embedded ideal and from two
fixed-twist formal equations. Globally glued all-order sections with uniform
power containment already algebraize by projective-space G3/Lefschetz;
arbitrary local formal generators or finite jets do not provide those data.
The point-multiplicity detector recognizes actual residual support, but
there is no theorem forcing its positivity for every characteristic-zero
pair.

The [explicit quartic laboratories](residual_geometry.md)
illustrate the mechanisms without purporting to classify containing pairs.
Next: [jets and root schemes](../formal-normal-geometry/from_symbols_to_equations.md).
