# Full translated support and the actual first-jet class

Work over an algebraically closed field of characteristic zero. This account
compresses exact support recognition, identifies the finite compatibility
problem in each bidegree, and proves why a quotient by reduced-support Tor
classes can discard the required marked determinant at higher multiplicity.
It does not prove unrestricted UM1.

Put
\[
 S=k[z,w,x,y],\quad B=k[z,w],\quad \mathfrak m=(z,w),\quad
 I=(F_a,G_b),\quad R=S/I.
\]
Assume an actual proper homogeneous CI disjoint from \(V(z,w)\).
Then \(R\) is finite graded free over \(B\), of rank \(ab\). Its
central algebra is \(\bar R=k[x,y]/(f,g)\), with top degree
\(d=a+b-2\). Write the actual first normal expansions
\[
 F=f+zp+wq+O(\mathfrak m^2),\qquad
 G=g+zr+ws+O(\mathfrak m^2),\qquad P=ps-qr.
\]
The [first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
says \(\Theta:=\operatorname{Res}_{f,g}(P)=2M_1\) under entire
translated support. Since \(P\) has top degree,
\(P\in(f,g)\) is equivalent to \(\Theta=0\).

## Exact support recognition without multiplicity powers

Let \([u_j:v_j]\), \(1\le j\le s\), be distinct spectral marks with
\(u_jv_j\ne0\), and put
\[
 K_s(A,B)=\prod_{j=1}^s(v_jA-u_jB),\qquad
 D=F_xG_y-F_yG_x,\quad M=F_zG_w-F_wG_z,
 \quad\Delta=xyD-2zwM.
\]
Every reduced component is a translated quartic with spectral mark among
these marks if and only if
\[
 \boxed{\begin{gathered}
 K_s(xy,zw)D\in I,\\ \Delta\in I.
 \end{gathered}}                                             \tag{FS1}
\]
This does not prescribe occurrence of every listed mark or any generic
multiplicity. It is an exact test of the entire allowed support of an
actual CI, not a description of one fixed weighted Chow fiber.

**Proof.** The reviewed
[relative-Jacobian colon identity](../equations/jacobian_radical_support.md#radical-recovery-for-any-proper-pair-missing-the-projection-center)
gives \(I:D=\sqrt I\). Thus the first membership is exactly
\(K_s(xy,zw)\in\sqrt I\). Every reduced component lies on an allowed
quadric \(v_jxy=u_jzw\). A component in a coordinate hyperplane would
be a coordinate line meeting the projection center, and is excluded.
On each component's dense torus, its spectral ratio is therefore constant.

The generic Artinian-CI socle calculation in the
[support-recognition proof](spectral_jacobian_first_jet_bridge.md#3-a-direct-algebraic-recognition-criterion-for-translated-support)
uses only this constancy on the reduction. Applying it to the second
membership makes the remaining cubic quotient character constant on the
component. Characteristic zero and algebraic closure then identify that
component as a translated quartic. Conversely the reduced-support condition
gives the first membership by the colon identity, and the established
spectral--Jacobian theorem gives the second. \(\square\)

The classical input to the colon identity is the Artinian-CI Jacobian
socle theorem; see Eisenbud--Ulrich,
[*Duality and socle generators for residual intersections*, Appendix A](https://www.math.purdue.edu/~bulrich/papers/published%20version%20of%20Duality%20for%20Residual%20Intersections.pdf).
The new comparison here combines that accepted identity with the existing
generic tangent calculation. It does not assume ideal invariance.

For prescribed occurrences and generic multiplicities, the
[degree-socle Jacobian decomposition](marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span)
refines this allowed-support test: each marked component has a weighted
trace representative with two joint eigenvalues, whose central scalar
reads its multiplicity. Existence of those representatives is an exact
test for a *given proper pair*, not existence of a pair for a free
weighted configuration.

## All orders are finite in a fixed bidegree

The two tests in (FS1) have total degrees
\[
 N_1=a+b+2s-2=d+2s,\qquad N_2=a+b=d+2.
\]
Choose a homogeneous \(B\)-basis \(e_j\) of \(R\), with
\(0\le\deg e_j\le d\). A homogeneous test \(h\in R_N\) has the
unique expansion
\[
 h=\sum_j c_j(z,w)e_j,\qquad \deg c_j=N-\deg e_j.
\]
Thus the two classes lie automatically in \(\mathfrak m^{2s}R\)
and \(\mathfrak m^2R\), respectively. These are lower bounds on their
first potentially nonzero orders, not sufficient tests of membership.
Nonnegative grading gives the exact finite criterion
\[
 h=0\text{ in }R\quad\iff\quad
 h=0\text{ in }R/\mathfrak m^{N+1}R.                         \tag{FS2}
\]
Consequently (FS1) is determined through base order
\(a+b+2s-2\). This is shorter than the degree \(2m=ab/2\)
of the canonical multiplicity-power test \(H(xy,zw)\in I\) when
\(a+b+2s-2<ab/2\), which can help on heavily repeated few-mark
strata. In other degrees it can be equal or larger. No degree-independent
truncation is asserted.

More explicitly, expand \(F=\sum F_i,G=\sum G_i\) and prospective
cofactors \(U=\sum U_i,V=\sum V_i\) by base degree. For
\(h=UF+VG\), the equation at order \(k\) is
\[
 fU_k+gV_k
 =h_k-\sum_{i\ge1}(F_iU_{k-i}+G_iV_{k-i}).                  \tag{FS3}
\]
Its obstruction is in \(\bar R_{N-k}\otimes_k B_k\).
Cofactor choices in earlier equations affect later equations and must
remain part of the same solution. The
[existing spectral-power obstruction](sole_support_first_jet_gate.md#the-first-power-obstruction-is-another-serre-duality-class)
first occurs at \(2m-d\); sharing its socle line with \(P\) does not
identify the two classes. The explicit control in that owner satisfies
both leading scalar tests while later full memberships fail.

## Removing cofactors without discarding compatibility

Let \(X\) be an ordered equation-and-mark coefficient chart with the
central resultant and the nonzero/distinct-mark conditions inverted.
Write \(S_j\) for the vector space of degree-\(j\) forms in the four
ambient coordinates, with \(S_j=0\) for \(j<0\). The universal graded
Koszul sequence is
\[
 0\to S_{N-a-b}\otimes O_X
 \xrightarrow{H\mapsto(HG,-HF)}
 (S_{N-a}\oplus S_{N-b})\otimes O_X
 \xrightarrow{\mu_N}S_N\otimes O_X\to\mathscr R_N\to0.       \tag{RM1}
\]
All geometric fibers are proper CIs with the fixed Hilbert function.
Consequently the images and quotients are vector bundles, and this
sequence remains exact under arbitrary coefficient-base change.
The two full support tests define the section
\[
 \sigma=([K_s(xy,zw)D],[\Delta])
 \in\mathscr R_{a+b+2s-2}\oplus\mathscr R_{a+b}.
\]
On \(Z(\sigma)\), their cofactor choices form a torsor for
\[
 (S_{2s-2}\oplus S_0)\otimes O_{Z(\sigma)},
 \qquad\operatorname{rank}=\binom{2s+1}{3}+1.                 \tag{RM2}
\]
This follows directly from the two kernels in (RM1). Local splittings
make the projection a Zariski locally trivial affine bundle, including
over nonreduced parameter bases. Thus complete remainder equations on
covering basis charts eliminate the auxiliary cofactors without losing
any full-membership condition. The radical target for \(\Theta\)
descends faithfully flat to \(Z(\sigma)\).

Chardin's [*Multivariate Subresultants*, §III, Theorem 1 and its corollary](https://webusers.imj-prg.fr/~marc.chardin/publications/textes/07.MultSub.pdf#page=5)
provide exact normal-form formulas on charts where a chosen subresultant
is invertible. An augmented-rank presentation using
\([\mu_N\mid h]\) gives the same local condition, after inverting a
maximal-rank minor of \(\mu_N\). The full Hilbert-function-sized
remainder vector and a covering set of charts are necessary. Keeping
one generic chart or only leading normal coefficients does not implement
this elimination. The affine-bundle statement is the elementary Koszul
deduction above, not a vanishing theorem attributed to Chardin.

## One spectral mark exposes the missing existence argument

For one allowed mark write \(q_0=u/v\ne0\). The full identities give
in \(R\)
\[
 (xy-q_0zw)D=0,\qquad xyD=2zwM.
\]
As \(zw\) is a nonzerodivisor, these imply
\[
 M=\frac{q_0}{2}D,
 \qquad [P]=\frac{q_0}{2}[J_{f,g}]\ne0,
 \qquad\Theta=\frac{q_0ab}{2}.                              \tag{FS4}
\]
This agrees with the actual cycle formula \(M_1=mq_0\), \(ab=4m\).
It does not construct a source satisfying the identities. An affirmative
UM1 proof on this stratum must show that this proper homogeneous source
incidence is empty. Residue normalization alone instead gives the
nonzero value that such a hypothetical source would have. One mark may
contain several distinct full Chow factors; this is not restricted to
sole support on one fixed quartic.

The [ruling intersection argument](../carriers/quadric_rulings_and_nodal_carriers.md)
uses different data and excludes this stratum whenever an integral actual
carrier is smooth or nodal on the support. It controls the weighted
Cartier sum even when its distinct underlying curves have different
local classes.

## Why reduced-support Tor classes lose the marked determinant

Let \(Y\) be the entire reduced support of an actual translated-cycle
CI, and set
\[
 \mathcal N=I_Y/I=\operatorname{Nil}(R),\quad
 C=R/\mathcal N,\quad
 K=\mathcal N\cap\mathfrak mR.
\]
Flatness of \(R\) over \(B\) gives
\[
 T=\operatorname{Tor}_1^B(C,k)=K/\mathfrak m\mathcal N.
\]
The canonical first-layer map \(j:K\to\bar R^2\) writes an element
modulo \(\mathfrak m^2R\) as \(z\alpha+w\beta\).
If \(j(\epsilon)=(r,s)\), replacing a representative by
\(\delta+zn_1+wn_2\), \(n_i\in\mathcal N\), changes its determinant by
\[
 \det(j(\delta+zn_1+wn_2),j\epsilon)
 -\det(j\delta,j\epsilon)=\bar n_1s-\bar n_2r.              \tag{FS5}
\]
When \(\mathcal N^2=0\), the products \(n_i\epsilon\) vanish,
so their first layers make this error zero. For arbitrary multiplicity
these products need not vanish. If \(H=\operatorname{im}(\mathcal N\to
\bar R)\) and \(V\) is the ideal generated by the coefficients of
\(j(K)\), the ideal generated by all these errors is exactly \(HV\).
The determinant descends to \(\bar R/HV\), but when \(HV\ne0\)
that quotient kills the top socle: every nonzero homogeneous ideal in
a graded Artin Gorenstein algebra contains its socle. Taking residue
therefore does not generally fix the descent problem.

**A full-support example, including the marked degrees and signs.** Put
\[
 U=x^4-z^3w,\qquad V_0=y^4-zw^3,\qquad
 R=S/(U^2,V_0^2).
\]
The reduced CI \(Y=V(U,V_0)\) consists of four translated quartics
with the four fourth roots of unity as spectral marks. They exhaust its
degree sixteen and are generically reduced. Squaring both equations gives
generic length four on each component, so the entire cycle is translated.
Here
\[
 \mathcal N=(U,V_0)/(U^2,V_0^2),\quad \mathcal N^3=0,
 \quad C=S/(U,V_0)\text{ is }B\text{-free},\quad T=0,
 \quad\bar R=k[x,y]/(x^8,y^8).
\]
Nevertheless the representatives
\[
 \delta=zUy^3,\qquad\epsilon=wV_0x^3
\]
both belong to \(\mathfrak m\mathcal N\), have degree eight,
and are negative for \(\tau(x,y)=(-x,-y)\). These match the degrees
and opposite signs of degree-eight equation markings. Their first jets are
\[
 j(\delta)=(x^4y^3,0),\quad j(\epsilon)=(0,x^3y^4),\quad
 \operatorname{Res}_{x^8,y^8}\det(j\delta,j\epsilon)=1.       \tag{FS6}
\]
Thus even zero Tor classes with the prescribed degrees and signs do not
determine the residue. The **actual** markings of \(U^2,V_0^2\) are
zero: both equations are sign invariant and have zero first normal layers.
Their moment is zero. The example disproves representative-independent
descent at higher multiplicity, not the conjecture about actual equation
markings.

## Which residual-intersection complex applies

The natural enlarged ideal is \(J'=(F,G,D)\), with
\((F,G):J'=\sqrt I\). Suppose some component is generically nonreduced,
and put \(e=\deg Y\). The generic Artinian socle calculation gives
\[
 \operatorname{rank}_B(S/J')=ab-e,
 \qquad\dim_k S/(J',z,w)=ab-1.                              \tag{RC1}
\]
Indeed multiplication by \(D\) has generic rank \(e\), one residue
field per reduced component with its projection degree, whereas its
central image is the single line generated by \(J_{f,g}\).
A generically nonreduced component makes \(\dim S/J'=2\).
If this quotient were CM, the parameters \(z,w\) would make it a
graded free \(B\)-module, forcing the two numbers in (RC1) to agree.
Hence it is **not CM when \(e>1\)**, in particular for translated
quartics. No purity or torsion-freeness of \(S/J'\) is asserted.

This prevents the natural application of the Strong Hypothesis at
\(t=s-g=0\) in Eisenbud--Ulrich, §1 and Theorem 2.2, which requires
that CM quotient. It does not invalidate the colon identity or every
other result in their paper. In the entirely reduced case the enlarged
ideal instead has height at least three, outside this height-two setup.

There is an exact complex without that missing hypothesis.
Hassanzadeh--Naéliton,
[*Residual Intersections and the Annihilator of Koszul Homologies*, Theorem 4.4](https://arxiv.org/pdf/1405.4586#page=20),
applied to the specified sequence \((D,F,G)\), gives
\[
 H_i({}_0\mathcal Z^+_\bullet)\simeq D H_i(F,G)=0\quad(i>0),
 \qquad H_0({}_0\mathcal Z^+_\bullet)\simeq S/(I:D)=S/I_Y.   \tag{RC2}
\]
The displayed positive homologies vanish because \(F,G\) are a regular
sequence; grading shifts are immaterial to that vanishing and must be
retained in any marked map. The theorem does not require sliding depth
of \(J'\) in this principal-quotient case. Its terms are Koszul-cycle
modules, not automatically free modules or a perfect duality.

The [marked comparison](marked_residual_complex_comparison.md)
now contracts this complex to its colon presentation and locates \(P\)
in the wedge of the actual normal derivatives of its marked differential.
The two full identities give an explicit global boundary for the
spectral-support cycle multiplied by \(M\). Centrally it detects only
\(K_0P\), which vanishes automatically by socle degree. The canonical
map to the original Koszul complex instead multiplies by the socle
generator \(J_{f,g}\), also losing the target class. Its central
base-change defect and actual mixed cofactor correction are explicit;
zero residue of the mixed correction has not been established. The
[existing Koszul--Fitting application](../linkage/supported_linkage_operations.md#classical-residual-operations-on-the-skew-line-link)
concerns a different link and cannot stand in for that comparison.

<a id="the-precise-stopping-point-and-the-needed-advance"></a>

## The exact source incidence and the nonzero residue

The full-support condition is available as the two complete memberships
(FS1), with finite coefficient tests (FS2)--(FS3). The first-jet
residue is exact on their common actual homogeneous source locus.
The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) gives a point of that locus with \(\Theta=2\).

On a coefficient chart, invert the central resultant and the factors
expressing nonzero distinct spectral marks. Introduce homogeneous
cofactors of degrees \((b+2s-2,a+2s-2)\) for the first identity and
\((b,a)\) for the second. Let \(\mathcal J_{a,b,s}\) be the ideal
of coefficients of these two polynomial identities in that localized
parameter ring. The residue \(\Theta\) is regular there. The proposed universal implication was the radical membership
\[
                   \Theta\in\sqrt{\mathcal J_{a,b,s}}
                   \quad\text{for all relevant }a,b,s.       \tag{FS7}
\]
The example refutes (FS7) for \((a,b,s)=(4,5,2)\). For \(s=1\),
(FS4) makes \(\Theta\) a unit on the incidence, so (FS7) on that
stratum is equivalent to its emptiness. The two-mark example
leaves the one-mark existence problem open.

By (RM1)--(RM2), the zero locus of the complete remainder section
\(\sigma\) gives the same incidence without cofactor variables.
The counterexample satisfies both full memberships with an actual
center-avoiding proper pair. Reduced-support Tor classes can still
erase the marked socle information by (FS6). The
[explicit residual-complex comparison](marked_residual_complex_comparison.md#consequence-and-remaining-gap)
keeps this distinction visible.

## Review scope

Independent review on November 30, 2026 reconstructed (FS1), its
characteristic-zero and algebraic-closure hypotheses, the finite cutoff,
the first-possible-order bounds, and the one-mark cancellation. A separate
review reconstructed the representative-change formula and the full-support
degree-eight example, including its degree/sign qualification and the
distinction from actual equation markings. The result is an exact support
system without multiplicity powers and a demonstrated failure of a proposed quotient method;
it adds no unrestricted first-moment vanishing claim.
The subsequent literature review independently checked universal Koszul
base change and the affine-bundle rank in (RM1)--(RM2), and the
rank-versus-central-length proof of (RC1), including mixed reduced and
nonreduced support. The primary statement of Theorem 4.4 was checked
with its actual ordered sequence and its Koszul-cycle, rather than
free-resolution, scope. The [literature review](../../literature/full_support_compatibility_review.md)
records the corresponding geometric comparison and recommended use.

The [generic-slice finite colength test](top_products_and_generic_colength.md#exact-finite-local-colength-test) prescribes actual lengths at distinct marks using truncated local ranks and global degree exhaustion for a proper pair. It is complementary to the support-only Jacobian criteria here.
