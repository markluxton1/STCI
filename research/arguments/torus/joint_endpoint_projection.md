# What both endpoint pencils must lift

Take \(C=[s^4:s^3t:st^3:t^4]\) over an algebraically closed field of
characteristic zero. The [plane equation bundles](plane_pencil_equation_bundles.md)
keep the full family. The [relative Sylvester presentation](chow_endpoint_spectral_module_and_cores.md)
retains an actual module beyond its determinant. [R-0158](../../results/paired_log_adjoint_compatibility.md)
tests common lifts of log-adjoint jets on an actual translated CI by
orthogonality in a shared Artin quotient. The following **provisional**
comparisons concern the earlier question of whether two generic
prescriptions or two endpoint models can come from one homogeneous pair.

## Matching a rational section and clearing its denominators

In coordinates \([z:x:y:w]\), on an integral \(X=V(F_a)\supset C\) put \(A=V(y,w), B=V(z,x)\),
\(u=x/z,\ v=w/y,\ ab=4m\). The two functions agree on \(C\) but usually
generate different subfields of \(k(X)\). Take degree-\(b\) sections
\(g_u,g_v\) on the actual generic cuts off the respective axes \(B,A\),
units away from the moving point and of colength \(m\) there. A full
prescription also has colength \(3m\) at the respective fixed endpoint
\(p_\infty,p_0\) and no other zeros, retaining any fixed components.
See [two endpoint pencils, §§2–7](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-two-endpoint-pencils-and-homogeneous-lifts.md).

1. The ratio in a common frame must factor as \(\alpha(u)/\beta(v)\).
   For \(X\ne Q=V(zw-xy)\) evaluate on the generic joining line
   \([\lambda:u\lambda:\mu:v\mu]\) off the axes. When neither axis
   lies in \(X\), belonging to \(k(u,v)^\times\) already suffices.
   A mixed base prime has a component upstairs horizontal for both
   pencils, where the ratio has zero order by the prescriptions.
   Hence only one-variable factors remain. With a contained axis this
   argument can lose a whole fiber. On \(Q\) compare directly over
   \(k(u)\).
2. With a matched \(g=M/D(z,x)=N/E(y,w)\bmod F\), the criterion for
   lifting **that section** is
   \[
    (EM-DN)/F\in(D,E).
   \]
   Indeed, writing the quotient as \(EU-DV\) gives the same polynomial
   \(G=(M-FU)/D=(N-FV)/E\) by coprimality. A lift gives this
   decomposition in reverse. If no join of denominator roots is contained
   in \(X\), \(F\) is regular modulo \((D,E)\) and the test is automatic.
   At contained joins keep the full denominator powers. Success gives a
   proper pair of generic colength \(m\), exhausting the degree.
3. With both full prescriptions matched and neither axis contained,
   the remaining divisor coefficients on common joining lines have
   **zero row and column sums** by cutting with the two pencils.
   A forest forces all coefficients zero by successively removing
   leaves. On a normal carrier this suffices for regularity and a lift.
   Data on a normalization still require [conductor descent](../../results/fixed_carrier_conductor_criterion.md).

These are different from the [one-mark quadric pencil](../carriers/branch_conductor_and_pencil.md#one-rational-mark-and-seven-deleted-points).
The normal cubic \(x^2w-zy^2+(zw-xy)(x+y)=0\) contains both axes.
Its full generic quartic sections have the prescribed lengths on each
side, yet the join \(u=\rho,\ v=\rho+1,\ \rho^2+\rho+1=0\) misses
\(C\) and prevents any mate. The separate degree-\(\ge6\) example of §6
tests a degree-zero class, without identifying it with \(bH-mC\).
The [joining-line ratio examples](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-joining-line-ratio.md)
separate a product identity from scalarity even with matching branch
orders: the particular linear prescriptions fail scalarity in every
power for \(n\ge2,\ a=4n\), with both axes contained and nonnormality
along \(C\). This does not exclude other choices. The separate positive
comparison (§4) gives a homogeneous lift on a normal carrier containing
neither axis when the full \(u\)-prescription's axis component divisors
have only whole-member relations modulo \(Q\cdot Z\): in degree \(b\)
if the multiplicities of each member have gcd one, after clearing
denominators otherwise. Both comparisons retain their provisional scope. The [opposite divisor comparison](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-opposite-axis-divisors.md)
claims even one full prescription is impossible on a smooth carrier of
degree at least three containing neither axis. Independent dependencies
in the two vertical lattices need not represent the same marked class.

## Two blowups and the residual degree that survives projection

Take a proper pair of degrees \(a,b\), now with arbitrary generic
length \(m\) on \(C\). At \(z=1\) let \(j=y-u^3,\ k=w-uy\).
The two centers have ideals \((j,k)\) and \((j+u^3,k)\).
The [joint graph](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-joint-base-points-and-endpoint-contraction.md)
has \(r=k/j,\ h=k/(j+u^3)\), hence \(j(r-h)=u^3h\), with an extra
\(\mathbf P^1\times\mathbf P^1\) over the collision. For example the
local pair \(k-r_0j,\ j^m(j-cu^3)\), \(m\ge2,\ r_0\ne0,\ c\ne0,-1\),
gives the same special first base ideal \((r-r_0,j^m)\) but residual
direction \(h=cr_0/(1+c)\). The index \(3m(m-1)/2\) is specific to
the diagonal lattice with entries \(1,u^3,\ldots,u^{3(m-1)}\) here.

For normalized residual branches off \(Q\) at the first end, count only
those with different leading projective directions in the two blowups.
With \(\ell=\operatorname{ord}u\) the two center orders have minimum
\(3\ell\). Reverse the chart for the other end. Let \(T_0,T_\infty\)
sum these longitudinal orders with the residual multiplicities.
For the **entire off-quadric** residual of degree \(d\), let \(d_u,d_v\)
be projection degrees and \(b_A,b_B\) the total orders of the axis
ideals. Then \(d=d_u+b_B=d_v+b_A\),
\(d_u\ge T_0,\ d_v\ge T_\infty,\ b_A\ge3T_0,\ b_B\ge3T_\infty\). Thus
the [joint contact budget](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-joint-endpoint-contact-budget.md)
gives
\[
 3T_0+T_\infty,\ T_0+3T_\infty\le d\le ab-4m,\qquad
 2(T_0+T_\infty)\le d .
\]
The sums need not capture all attachment lengths or even be positive.

For the strict pair on the [joining-line bundle](transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces)
of fiber degrees \(f,g\) with \(f+g>0\), the
[relative base-point comparison](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-relative-base-point-survival.md)
gives resultant order \(g\alpha+f\beta+b_\nu\) on a DVR trait generically
outside its divisor. Here \(\alpha,\beta\) are coefficient orders and
\(b_\nu\) is the full primitive intersection length, including infinitely
near contributions. Subtract the marked diagonal, the projected residual
on \(Q\) and the exceptional section contributions before claiming an
extra projected divisor. An original axis can disappear on passage to
strict transforms. A whole joining fiber maps to a point and requires
the simultaneous vanishing of the binary coefficients. For \(f=g=0\)
this fiber test remains necessary without a resultant divisor.

## Descent of jets and gluing on the broken quadric

The [contraction calculation, §§11.3–11.4](../../investigations/proof-audit/dec31-source-reconciliation/pages/valuations-and-adjunction.md)
compares \(\mathcal O(6)\oplus\mathcal O(2)\to\mathcal O(7)^2\)
with length three lost at each endpoint. In the chart above \(k=(u^3+j)h\).
A jet \(\sum_{\ell<N}c_\ell(u,j)h^\ell\) descends precisely when
\(c_\ell\in (u^3+j)^\ell\bmod j^{N-\ell}\), with the reversed test
at infinity. At \(N=3\), \(u^3h\) fails where \((u^3+j)h\) succeeds.
These ambient tests persist with Artin parameters. Regularity everywhere
and the connecting class in \(H^1(\mathcal I_C^N(d))\) for degree \(d\)
still matter. For the truncated inclusion \(A_N\subset B_N\) and ideal
\(J\) upstairs the discrepancy after quotient is \(B_N/(A_N+J)\),
with conductor its annihilator in the image. Flatness and base change of
the contracted family require separate checks.

Vary the axes on \(Q\). The [ordered Hilbert square](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-moving-axes-universal-base-scheme.md)
\(\operatorname{Bl}_{\Delta_Q}(Q\times Q)\) carries the span bundle with
flat evaluation. Locally the pulled-back normal coordinate is
\(q=xy\theta\) in attachment parameters. The singleton resultant
budgets are restrictions of one divisor \(m(C_1+C_2+3R_a+R_u)\)
for the two point conditions and the two ruling loci in §5. Already
the local CI \((q,h_C^m)\), where \(h_C\) defines \(C\) on \(Q\),
pulls back compatibly in every multiplicity. Its bidegree \((m,3m)\)
prevents a second homogeneous equation with the quadric.

The [degree filtration](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-degree-filtration-on-broken-quadric.md)
costs two homogeneous degrees per normal step. Even ruling bundles
extending separately can fail common gluing. In the
[split local model](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-filtered-ideal-gluing-and-cancellation.md)
monomial strings under multiplication by \(q\) split the gluing complex
over the original parameter ring. This retains nonfree modules, their
images and induced filtrations, for pullbacks of the single ambient module
and its actual column maps, not arbitrary sheaves on the broken union. The
component cutoff acts on the next actual layer; the free-module boundary
length cannot simply be subtracted. For \(B=S/(q^n)\), \(J\) the image of the
actual ideal \(I\), and \(1\le l<n\), cancellation still gives
\[
 (J\cap q^lB)/q^lJ=\operatorname{Tor}_1^B(B/J,B/(q^l)).
\]
The successive extra equations reflect jumps of
\(((I:q^l)+(q))/(q)\), whose sizes vary. Compare the
[occupied-quadric layers](occupied_quadric_residual_layers.md).
Local exactness does not eliminate connecting maps or produce two
global generators of the prescribed degrees.
