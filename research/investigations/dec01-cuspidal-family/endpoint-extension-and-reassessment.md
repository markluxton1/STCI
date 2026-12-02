# Endpoint extension, residual support, and stopping decision

Companion to [realization and periods](realization-and-periods.md) and
[conductor and common quotient](conductor-and-common-quotient.md).
This note preserves the final part of the December 1 discussion and
cross-references the parallel chat. Not independently reviewed.

## 1. Endpoint extension and the parallel chat

The research lead proposed studying which functions on the arrangement
extend to the endpoints, using their restrictions from the two actual
surfaces. Globally this is a question about sections of line bundles.
The tensor product description \(O_Z=O_{V(F)}\otimes_{O_{\mathbf P^3}}O_{V(G)}\)
and finite modifications provide two accounts of the same actual
scheme. The aim was to understand their interaction, not to posit
an independent local CI obstruction.

The parallel December 1 conversation, **Branch · Cuspidal Cubic Family**,
was retrieved in part when preparing this note. Its reported results:
- Endpoint extension, framed line bundles and multiplication by \(q=A/B\)
  give related but different information; the framed norm
  \(h_D(\epsilon)^4=1-4M_1\epsilon\) for \(\epsilon^2=0\) is not
  triviality of the underlying unframed line.
- With \(B_Z=V_Z(zw)\) a Cartier divisor, the branch reported a
  unified cohomology class \(\gamma_q\in H^1(Z,O_Z(-B_Z))\)
  represented in the two-chart cover by \(xy/(z^2w^2)\).
  Here the fraction has homogeneous degree -2, as required under
  \(O_Z(-B_Z)\simeq O_Z(-2)\). Its trace is represented by
  \(4M_1/(zw)\) in \(H^1(\mathbf P^1,O(-2))\).
  The branch reported a Koszul/local-duality comparison using
  \(xyJ_{12}=2zwJ_{03}\) modulo \((F,G)\), yielding the class
  \(2[J_{03}/(zwFG)]\) in the ambient cohomology description.
  This is a reported synthesis pending independent review;
  check the orientation and connecting maps before using it.
- On a carrier curve, variation of a mate gives the boundary
  reciprocity formula
  \(\operatorname{Tr}_{D_s}(q)-\operatorname{Tr}_{D'_s}(q)
   =-\sum_{B_s}\operatorname{Res}(q\,d\log(G/G'))\).
  On \(w=sz\) the spectral function is \(q=xy/(sz^2)\);
  its poles lie over the center \(L=V(z,w)\). The boundary jets
  determine trace differences and can be expressed by moduli.
  This does not supply a vanishing reference class.

Only these summaries of the branched conversation were recovered when
this note was originally prepared. The later companion
[endpoint framing and crossed carrier](endpoint-framing-and-crossed-carrier.md)
now reconstructs the mathematical progression of that branch through its
final crossed-intersection and independent parity-pencil calculations,
including the framed connecting map, reciprocity, and branch allocation
under parity coprimality. The
[crossed-pencil proof](../../arguments/torus/sign_source_controls.md#4-fixed-and-moving-components-of-the-crossed-pencil)
gives the generic drop for a hypothetical sole-support source.
Compare the existing
[boundary modulus](../../arguments/torus/spectral_boundary_modulus.md),
[marked cusp modules](../../arguments/torus/marked_cusp_trace_modules.md),
and [first-jet Serre class](../../arguments/torus/spectral_jacobian_first_jet_bridge.md#serre-duality-makes-the-pairing-intrinsic-to-the-disjoint-line).

## 2. Two-surface extension criterion and marked lattices

For the actual proper homogeneous CI, Koszul and vanishing of
intermediate cohomology on \(\mathbf P^3\) give surjectivity
\(H^0(\mathbf P^3,O(d))\to H^0(Z,O_Z(d))\).
Since \(B=zw\) is a nonzerodivisor on entire translated support,
a homogeneous rational section \(H/B^r\) of degree \(d\) extends
globally iff
\[
 H=B^rP+FU+GV
\]
with homogeneous degrees as required. This is an exact consequence
of saturation/ACM, not new constraints on the source.
Taking \(q=A/B\) to extend globally is too strong:
\(H^0(O_Z)=k\) would give \(A-cB\in(F,G)\), impossible when both
degrees exceed two. Even balanced sources fail this condition.

For \(\pi:Z\to\mathbf P^1_{[z:w]}\), finite flat of rank \(4m\),
let \(\Lambda\) be the endpoint lattice over the DVR with parameter
\(t=w/z\) at \(w=0\), in chart \(z=1\).
Multiplication by \(q\) is \(\Phi=t^{-1}X_1X_2\).
Its first extension defect is
\[
 (\Lambda+\Phi\Lambda)/\Lambda
 \simeq\operatorname{im}(X_1X_2:\Lambda/t\Lambda\to\Lambda/t\Lambda).
\]
Multiply by \(t\) to identify the quotient with its image.
This is a plane CI multiplication map on the actual algebra, not
an abstract order. But replacing \(\Phi\) by \(\Phi+cI\) leaves
that quotient unchanged while changing its trace by \(4mc\).
Unframed cohomology similarly forgets a globally regular constant.
The distinguished origin and the factorization \(A=xy\) are essential.

On the doubled endpoint plane, the exact full-support trace
identity is \(\operatorname{Tr}(X_1X_2)=4M_1t\bmod t^2\).
The ordinary endpoint lattice measures the extension defect; the
doubled lattice retains its first-order marked trace.
This is a detector, not a new necessary constraint.

## 3. Simultaneous endpoint restrictions and their limitation

The two doubled planes \(D_0=V(z^2),D_\infty=V(w^2)\) meet on
\(L^{(2,2)}=V(z^2,w^2)\), disjoint from \(Z\). The standard exact
sequence for a union of closed subschemes gives gluing of restrictions:
\[
0\to O_{D_0\cup D_\infty}\to O_{D_0}\oplus O_{D_\infty}
 \to O_{L^{(2,2)}}\to0.
\]
The structure sheaf of \(Z\) restricts to zero on the overlap.
Any nontrivial condition must use the marked equations rather
than just the endpoint structure sheaves.

Expand \(F=f+zp+wq'+zwf_{11}+\cdots\),
\(G=g+zr+ws+zwg_{11}+\cdots\).
The known first-jet theorem on entire translated support gives
\(2M_1=\operatorname{Res}_{f,g}(ps-q'r)\). Thus the restrictions
of the two actual equations to the ordinary planes already determine
the scalar on that locus; the doubled planes are not required to
recover it there. The six-layer formula for a general center-avoiding
pair is different, and includes second base-degree layers.

The existing control from [first-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
is
\[
Q_0=zw-xy,\quad
 F=x^4-z^3w+zxQ_0,\quad G=y^4-zw^3+wyQ_0 .
\]
The pair contains the fixed quartic, avoids the center,
and intersects each endpoint plane only at the distinguished
endpoint. Nevertheless \(ps-q'r=x^3y^3\) has residue 1.
It has residual curves, so the entire-support first-jet
interpretation must not be applied to it as if it were an
actual translated-only cycle. This rules out gluing,
the two endpoint supports, and the distinguished factorizations
alone as a proof of isotropy. The genuine issue is extending
the equations without introducing residual support.
See [two-sided toric boundary jet controls](../../arguments/torus/spectral_toric_boundary_jet_control.md)
for the stronger finite-depth limitations.

## 4. Moving a cut detects residual variation, not the absolute period

Let a proper pair have cycle
\([Y]=\sum_i n_i[C_i]+\mathcal R\), with no component of \(Y\)
contained in \(V(zw)\). On each reduced normalized component
let \(q\) be the pullback of \(xy/(zw)\), a rational function;
retain generic cycle multiplicities. For sufficiently general
degree-\(d\) cuts \(H_d\) avoiding the finitely many poles and
singularities of the reduced curve, push the finite Cartier
zero-cycle to the spectral line, subtract its total degree
times the reference \(O\), and take its additive class:
\[
\mathcal P(H_d)=4dM_1+\mathcal P_{\mathcal R}(H_d).
\]
Here \(M_1\) refers to the specified translated subcycle,
not the total residual-containing pair. The residual term
may vary, and may also contain constant spectral components.

For general sections \(H,H'\) of the same degree, weighted residue
reciprocity on the normalized components gives
\[
 \mathcal P(H)-\mathcal P(H')
 =-\sum_{p\in\mathrm{Poles}(q)}
    \operatorname{Res}_p(q\,d\log(H/H')).
\]
The weights in this formula and below are understood. The zeros
and poles of \(H/H'\) occur off the poles of \(q\), giving the
difference of weighted evaluations of \(q\). For
\(H_\epsilon=H+\epsilon K\), differentiating and using
\(\operatorname{Res}(d(qK/H))=0\) yields
\[
 \delta_K\mathcal P(H)
 =\sum_{p\in\mathrm{Poles}(q)}\operatorname{Res}_p((K/H)dq).
\]
Translated components give zero since \(dq=0\).
The equality uses a first-order deformation of the cut on the
normalizations, not a claim of scheme-theoretic splitting of \(Y\).

For sufficiently large \(d\), Serre vanishing gives simultaneous
interpolation of the finite jets of functions on \(Y_{\rm red}\)
needed to test this sum. Fix a cut nonvanishing at the poles,
then vary \(K\) in the ambient linear system. By Rosenlicht's
regular differential criterion, stationarity for all \(K\) at
such a cut is equivalent to the tuple of differentials
\((n_j\,dq_j)_j\) being a section of the dualizing sheaf on
\(Y_{\rm red}\), viewed inside meromorphic differentials of the
normalization. Conversely, regularity implies stationarity on
the open of general cuts; characteristic zero makes the rational
function \(\mathcal P\) constant there. This is a provisional
application of classical theory; the interpolation and residue
conventions require independent review.

At a smooth residual pole of nonconstant \(q\), this condition
fails in characteristic zero. At a singular pole it can hold:
on a cuspidal cubic with \(q=1/t\), \(dq=-dt/t^2\) is a regular
Rosenlicht differential, because its completed local ring lacks
the linear \(t\)-term. This is a model of concealment by singular
gluing, not an assertion that every such cuspidal residual component
occurs in an actual pair. Constant spectral residual components
are also invisible to the variation.
Thus stationary period does not characterize entire translated
support, and even entire support gives only constancy, not zero.
The value of the period and its variation are distinct.

## 5. Decision at the end of the first pass: park the speculative reference-cut route

The lead asked whether looking for a distinguished reference cut
was a good path or guesswork. The assistant explicitly acknowledged
that this was guesswork: no independent construction shows that
the actual pair supplies such a cut or a vanishing framed class.
The moving-cut diagnostic has no known bridge from CI to absolute
vanishing. Do not turn that speculation into an active task.

The broader results worth preserving are the common partial
normalization of invariant carrier curves, the actual realization
branching independent of root collision, and the conductor
specialization with ambient frames (including its loss of
information in the nonreduced case). The negative results matter:
ordinary duality gives equal traces, global reciprocity cancels
opposite ends, extension obstructions forget constants, the
ordinary norm forgets framing, and gluing two equations does
not control residual support.

The active objective remains the necessary implication UM1,
not classification of realizations. No class of potential
counterexamples has been excluded beyond the existing theorems.
Further work on singular curves/relative Picard groups/simultaneous
partial normalization should only reopen this approach if the
literature supplies a genuinely new link between global embedded
realization and conductor descent, with a specific use of the
actual two-equation hypothesis and a plausible stronger consequence.
This is a selection criterion, not a claim that such a theorem
exists. The [second-pass audit](relative-conductor-realization-audit.md)
found a concrete new relationship within the actual invariant carrier
family: a relative Picard-zero description of the mate realization
chart. It keeps the broader direction open without reviving the
unsupported reference-cut suggestion. Do not pursue more degree examples, Gorenstein identities,
or reference cuts merely to keep this investigation running.

## Preservation and review scope

These three original files preserve the mathematical substance and chronology,
including superseded or unproductive suggestions and explicit
limitations. They are not a verbatim transcript. They use known
repository proofs as owners, and do not change established theorem
statements or the main research agenda. Corrections made during
consolidation include the proper length-two group degeneration
versus the whole stabilizer, the regular-\(b\) restriction on
the boundary contraction, marked versus unmarked traces, and
normalization versus a chosen finite modification. Consult the linked
proof owners for independently reviewed claims.
