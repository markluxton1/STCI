# The two-target quartic ancestor problem

## Quartic common ancestors in local cohomology

For the fixed \(C_0\) over an algebraically closed characteristic-zero field,
can actual quartics \(F,G\in I_4\) and a homogeneous \(\alpha\in M_{-7}\)
satisfy \(F\alpha=u\), \(G\alpha=v\), where \(M=H_I^2(S)\), \(I=I_{C_0}\),
\(S=k[x,y,z,w]\), \(u=xz/(qB)\), and \(v=yw/(qB)\), with \(q=xw-yz\)
and \(B=xz^2-y^2w\)? The [finite order-four reduction](../../arguments/local-cohomology/direction_and_apolarity.md#uniform-finite-reduction-for-the-remaining-degree-four-locus)
puts \(\alpha\) in the 30-dimensional space \((0:_M I^4)_{-7}\), with
principal-part order exactly four. Each quartic source is 18-dimensional.
The [finite moment and tensor proof](../../results/quartic_ancestor_direction_reduction.md)
now excludes all primitive directions of degrees zero and two, and every
degree-one direction with a component zero at either toric endpoint.
It includes every admissible top coefficient and lower correction in
those strata. Its necessary quadratic moment is
\(\mu_2((rU-pV)^2)=0\).

The remaining normal-dual directions normalize to
\[
p=1+t,\qquad r=b+ct,\qquad bc(b-c)\ne0,
\]
on the line \(b=2\) or the degree-twelve curve
\(P_{12}(b,c)=0\). The [exact determinant and remaining interface](../../results/quartic_ancestor_direction_reduction.md#remaining-interface)
define \(P_{12}\) without a coefficient dump.
Retain the full top-and-quadratic kernel in
\((h_0,\ldots,h_4,\ell)\), both actual lower multiplication equations
in the full 74-row tensor, and ambient coprimality.
The existing canonical-triple reductions leave \(d_2=2,3,4\) and
\(d_3=4\) in this degree-one lane.

The [ruling-ratio slices](../../arguments/local-cohomology/direction_and_apolarity.md#new-all-stage-exclusion-both-ruling-ratio-slices),
[explicit all-stage family](../../arguments/local-cohomology/local_cohomology_ancestor_obstructions.md#3-an-integral-coefficient-functional-excludes-the-whole-explicit-family),
[normalized parity certificate](../../arguments/local-cohomology/contact_parity_and_mf6.md#a-corrected-polynomial-dual-exclusion-for-the-normalized-parity-family)
and [complete rational endpoint certificates](../../arguments/local-cohomology/degree_fifteen_obstruction.md#complete-rational-endpoint-ancestor-exclusions)
retain their separate exact proofs and provide controls.
Any such pair has a degree-four residual cycle and its pencil contains
no intrinsic-torus eigenquartic. A translated residual would force a
weight-four generator. Non-quasi-cyclicity of the full module still
requires an argument across multiplier degrees.
[Residual degree and the endpoint test](../../arguments/local-cohomology/direction_and_apolarity.md#why-a-translated-quartic-cannot-be-the-ancestor-residual)

Do not substitute the [embedded-triple interpolation rank strata](../../results/triple_quartic_interpolation.md)
for the remaining common-ancestor equations: the former classify containing
quartics under different numerical hypotheses.

## The provisional two-chart exclusion

The line and degree-twelve curve above are the remainder **of R-0071**.
A later [two-chart calculation](../../investigations/mathematical-simplification/checks/ancestor/proof.md)
proposes to exclude both. This is an investigation claim for precisely
the ordered degree \(-3\) targets above, quartic multipliers and one
ancestor of degree \(-7\). The accepted direction reduction is an input.

For \(W=V(\mathcal I_C^4)\), duality gives a functional on
\(H^1(W,\mathcal O_W(3))\). On \(x=1\), take \(t=y,\ V=z-t^3,
U=w-t^4-3tV/2\). Pair the functional with \(t^{-n-1}U^iV^j\) for
\(i+j\le3,\ 0\le n\le7\). Regularity on the reversed chart gives a
rational \(70\times80\) matrix of rank 50. Its kernel has dimension 30,
with top projection of rank 29. The remaining lower correction matters.
For the pure cubic top \(h p^i r^{3-i}\), the three top relations and
six quadratic coefficients give nine rows \(N\) on the five coefficients
of \(h\) and this correction.

Use six compatible first-symbol lifts and \(q^2\). Pair a product with
\(t^{-i-1}\) and \(t^{-j-1}U\) to obtain \(A_i,B_j\), respectively.
The ten rows \(P=(A_1,B_0,\ldots,B_8)\) must vanish for either target.
The two rows \(T=(A_0,A_2)\) detect the required independent values.
These are necessary tests, so a contradiction would suffice without
reconstructing every row of the full tensor.

The [module calculation](../../investigations/mathematical-simplification/checks/README.md#two-fixed-targets)
treats four endpoint charts and \(b=2\) (including \(c=8\)) separately.
On \(s=bc(b-c)(b-2)\ne0\), solve rows \(0,1,3\) of \(N\), clearing
the pivot \(-384b\), to obtain a \(6\times3\) matrix \(Q\). Divide
\(NQ\) by \(b-2\) and saturate its row module by **\(b(b-c)\)**.
Tensor that module with \(1_7\) and add the rows of \(P(Q\otimes1_7)\).
The proposed certificate over \(\mathbf Q[b,c]\) places **both** rows
of \(s^2 T(Q\otimes1_7)\) in the sum. This would force both target
coordinates to vanish. The reproduction group is `python3 -B run.py ancestor`
in the checks directory with Macaulay2 available.

The [degree-fifteen endpoint certificate](../../arguments/local-cohomology/degree_fifteen_obstruction.md)
annihilates 18 actual columns and evaluates to one on its target over
the whole specified factor. A change from degree and contact \((4,1)\)
to \((6,2)\) adds five products from \(H^0(Q,\mathcal O(4,0))\) on
the smooth quadric and may introduce a common quadric factor. The
[extended image](../../arguments/local-cohomology/endpoint_and_two_target_lifts.md)
needs a separate test. Higher multipliers, quasi-cyclicity and
[the ordered coregularity test](../../arguments/local-cohomology/actual_pair_coregularity.md)
remain separate questions.
