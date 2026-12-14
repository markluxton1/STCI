# Tangent interpolation under the cubic ruling

Over an algebraically closed field of characteristic zero on \(Q'=\mathbf P^1_x\times\mathbf P^1_y\) let
\(C\) be the graph \(y=x^3\). Take reduced marks \(U\) on \(C\) and a transverse
length-two jet at each mark, with union \(Y_2\). These are the tests of
[one-step continuation](../equations/quadric_continuation.md). Failure
of a sufficient test does not imply failure of continuation.

## Exact test in the diagonal family

Let \(e=d=3v+2\), \(v\ge2\), \(i=v+1\), \(m=e+i\), \(N=2e\), \(b=2m-1\), and \(k=2N-b-2=4v+1\). Assume \(U\) consists of exactly \(2e\) reduced points with distinct \(y\)-coordinates. In the one-step test at auxiliary degree \(4e-1\), the two evaluations on \(Y_2\) have bidegrees \((1,b)\) and \((2,b-1)\). Their simultaneous surjectivity is equivalent to

\[
H^0(Q',\mathcal I_{Y_2}(1,k))=0.
\]

Thus failure of this sufficient continuation test is exactly containment of the marked tangent vectors in a curve linear in \(x\) of \(y\)-degree at most \(k\), allowing vertical components.

**Proof.** For the projection \(p\) to \(y\), evaluate the two linear \(x\)-coordinates:

\[
0\to V\to\mathcal O_{\mathbf P^1_y}^{2}\to p_*\mathcal O_{Y_2}(1,0)\to0.
\]

The map is onto stalkwise. At a mark either \(y\) is a parameter on the double point or a linear \(x\)-coordinate supplies its nilpotent direction. Distinct ruling images separate the stalks. The bundle splits as \(\mathcal O(-\alpha)\oplus\mathcal O(-\beta)\) with \(\alpha\le\beta\) and \(\alpha+\beta=2N\). The first evaluation fails precisely when \(H^1(V(b))\ne0\), equivalently \(\beta\ge b+2\), or \(\alpha\le k\). The last condition is exactly the displayed incidence.

If the first evaluation succeeds then the cokernel for \((1,b-1)\) has dimension at most one, since \(\beta\le b+1\) and \(\alpha\le N<b\). Work in affine frames containing all marks. A functional annihilating \((2,b-1)\) would, together with its multiple by \(x\), annihilate \((1,b-1)\). A nonzero such functional must therefore be an eigenvector for multiplication by \(x\) on the dual. Since the \(x\)-coordinates are distinct, it is supported on one double point. Already \((1,b-1)\) interpolates an individual double point, a contradiction. This proves the second evaluation automatically succeeds.

## Quantifying the exceptional tangent configurations

Fix the marks. The transverse tangent data have dimension \(N\). The locus failing the test has dimension at most \(k\), hence codimension at least \(N-k=2v+3\).

Indeed write a witness of type \((1,k)\) as a graph times a vertical factor of degree \(r\), after removing the entire common factor of the two coefficients. Suppose the vertical part covers \(s\le r\) marks. The remaining graph has degree \(k-r\) as a map from \(y\) to \(x\) and passes through \(N-s\) specified points. As \(N-s>k-r\), these impose at least \(k-r+1\) independent linear conditions by interpolation in one coefficient. The family of graphs has dimension at most \(k-r\). At the uncovered marks their tangents are forced. Allow the \(s\) covered tangents arbitrary. The union in tangent space has dimension at most \(k-r+s\le k\). Locations of unmarked vertical components add no tangent choices.

Every transverse first trace is attainable for a fixed smooth direction
curve of type \((e,e)\) by [marked lifting](marked_tower_traces.md).
The codimension bound need not survive further lift conditions.

## Complementary trace under a terminal hypothesis

Suppose \(Z\) is a proper complete intersection of two \((e,3e)\)
divisors on \(Q=Q'\), supported at these marks with transverse
curvilinear length \(n=3e\) at each. Set \(Y_a=Z\cap aC\).
Let \(L=(e,3e)\), \(T=(1,b)\), \(b=2(e+v+1)-1\), \(M=K_Q+2L-T=(2e-3,6e-2-b)\). For any such terminal intersection the residual of \(Y_2\) in \(Z\) is \(Y_{n-2}\), by the local ring \(K[t]/t^n\) with \(t\) an equation of \(C\). There is an equality

\[
h^1(\mathcal I_{Y_2}(T))=
h^0(\mathcal I_{Y_{n-2}}(M))-h^0(\mathcal I_Z(M)).
\]

Indeed the quotient of the two ideals on the right, twisted by \(M\), identifies by adjunction with \(\omega_{Y_2}(-T)\). The Koszul resolution of \(Z\) gives \(H^1(\mathcal I_Z(M))=H^2(K_Q-T)=H^0(T)^*\) since \(M-L=(e-3,e-2v-3)\) has vanishing higher cohomology. By naturality of the trace pairing the connecting map is dual to evaluation on \(Y_2\). Equivalently, residues on \(Z\) pair sections supported on \(Y_2\) against the restrictions to \(Y_2\). Thus duality translates the failure into an extra equation through the complementary trace. It does not decide its existence.

See [Ein–Lazarsfeld, Lemma 1.3 and Appendix A](https://arxiv.org/abs/1909.08493)
for the trace identification. Here the Koszul vanishings give equality.
This does not decide whether the complementary trace gains an equation.
