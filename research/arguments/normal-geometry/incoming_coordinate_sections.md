# Coordinate sections on the incoming layer

Let \(C=[s^4:s^3t:st^3:t^4]\subset P=\mathbf P^3\) over an algebraically
closed field of characteristic zero. Take a proper complete intersection
\(X=V(F_a,G_b)\) containing \(C\), with \(a,b\ge4\). Write \(n=a+b-4\),
\(H=\mathcal O_P(1)\), and \(Y=X:C\) for the curve defined by
\(\mathcal I_X:\mathcal I_C\). Write \(H_C^j=\mathcal O_{\mathbf P^1}(4j)\).

## The boundary in every twist

The [once-link exact sequence](../residuals/residual_liaison.md#21-the-once-linked-curve-is-flat-through-multiplicity-jumps)
has kernel \(M=\omega_C\otimes H_C^{-n}\) in \(\mathcal O_X\to\mathcal O_Y\).
For every integer \(d\), the boundary
\[
 \delta_d:H^0(Y,H^d)\longrightarrow H^1(C,M\otimes H_C^d)
                 =H^0(C,H_C^{n-d})^*
\]
has image the annihilator of the restrictions of ambient forms of degree
\(n-d\). Indeed, duality on \(C\) and on the Gorenstein curve \(X\) identifies
the dual of the next map in cohomology with restriction
\(H^0(X,H^{n-d})\to H^0(C,H_C^{n-d})\). This is the evaluation map of
linkage duality, and all sections on \(X\) come from \(P\) by Koszul.
[Linked Rao calculation](../residuals/residual_global_models.md#4-the-residual-also-remembers-a-global-cohomological-defect).

At degree one the image on \(C\) is
\(W=\langle s^4,s^3t,st^3,t^4\rangle\). At every degree at least two the
coordinate products span all binary forms of the requisite degree. The
pairwise sums of the exponents \(0,1,3,4\) give every integer from zero to
eight, and further sums fill the longer intervals. In degrees zero and below
restriction is also onto. Thus \(\delta_d=0\) except at \(d=n-1\), where
its image is the line extracting the coefficient of \(s^2t^2\). Since
\(H^0(C,M)=H^0(C,M\otimes H_C)=0\), restriction from \(X\) to \(Y\) is an
isomorphism in degrees zero and one. In particular \(H^0(Y,\mathcal O_Y)=k\)
and the four ambient linear forms give all of \(H^0(Y,H)\). These boundary
statements hold for the once-link even in the presence of other components.

## Which polarizations preserve the four sections?

Suppose the multiplicity of \(X\) along \(C\) is at least two.
The kernel \(M\) is annihilated by \(\mathcal I_C\), and its image in
\(\mathcal O_C\) is zero. This holds generically because the socle of
the transverse algebra lies in its maximal ideal and hence everywhere
because \(C\) is integral. Thus \(M^2=0\), \(C\subset Y\), and
\(H^0(Y,H)\) identifies with \(W\)
by restriction. The units sequence for \(1+M\), together with the lifting
of constant units, identifies the line bundles on \(X\) extending \(H|_Y\)
with \(H|_X\) twisted by classes
\[
  \alpha\in H^1(C,M)=H^0(C,H_C^n)^*.
\]
This square-zero description requires the nilpotent inclusion. A general
once-link can remove a reduced component generically.

For the lift \(H_\alpha\), its sections inject into \(W\) with image
\[
 U_\alpha=\{w\in W:\ \alpha(wh)=0\text{ for all }h\in H^0(C,H_C^{n-1})\}.
\]
Indeed \(w\) lifts for \(\alpha=0\). Multiplying the transition functions
by \(1+\alpha_{ij}\) adds the cocycle \(w|_C\,\alpha_{ij}\) to its boundary,
up to Čech sign. Serre duality evaluates this class on \(h\) as \(\alpha(wh)\).

Write \(V_j=H^0(\mathbf P^1,\mathcal O(j))\), \(N=4n\). If \(U_\alpha\ne0\),
let \(g\) be the greatest common divisor of its binary quartics, of degree
\(r\). Then
\[
 U_\alpha=W\cap gV_{4-r}.
\]
Indeed \(U_\alpha/g\) is basepoint-free. If \(r<4\), two general members
are coprime of degree \(4-r\). Their Koszul sequence gives
\((U_\alpha/g)V_{N-4}=V_{N-r}\), since \(N-r\ge2(4-r)-1\).
For \(r=4\) the same equality is multiplication by constants. Thus
\(\alpha\) annihilates \(gV_{N-r}\), which proves the formula. In particular
a basepoint-free subsystem forces \(r=0\) and \(\alpha=0\). The ambient
hyperplane bundle is the unique globally generated lift of \(H|_Y\).

Conversely, each effective divisor \(D\subset C\) of degree \(1\le r\le4\)
gives a lift with \(U_\alpha=W\cap H^0(C,H_C(-D))\). Take a functional on
\(H^0(D,\mathcal O_D(N))\) nonzero on the socle at each support point
and pull it back to \(V_N\). Multiplication followed by that functional
gives a perfect pairing on each truncated local parameter ring, after
trivializing the line bundles. Since \(V_{N-4}\to H^0(D,\mathcal O_D(N-4))\)
is onto, \(w\) survives exactly when \(w|_D=0\). The fixed divisor of
a nonzero such subsystem can exceed \(D\). For one point \(p\), evaluation
gives exactly the three-dimensional space of hyperplanes through \(p\).
This calculation applies to the [actual pair of two squared equations](penultimate_source_examples.md#an-actual-length-three-to-length-four-step-with-residual-support).
Both surfaces are singular all along \(C\), the once-link is generically
of type two there, and an additional line occurs in the support.
At a sole-support endpoint the two lengths would be \(ab/4-1,ab/4\).
Existence of that endpoint in characteristic zero remains open.


For earlier intermediate pure curves, the
[complementary section criterion](first_loss_rank_jump.md#setting-and-exact-tests)
uses the same exceptional twist and missing coordinate line on the
appropriate residual. The [uniform stage bound](first_loss_rank_jump.md#uniform-bound-by-residual-interpolation)
is a separate residual interpolation argument, not a consequence of
the once-link computation alone.
