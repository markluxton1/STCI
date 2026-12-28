# Complementary-trace duality and terminal quadric intersections

Date: 2026-12-16.

Source: [STCI PR #222](https://github.com/markluxton1/STCI/pull/222), pinned at commit **4f8ca79f9230d3b265a48b00faa50eae8c0f06c6**. This note develops the pinned argument, without asserting anything about a later repository version.

## Conclusions and scope

The baseline generator-multiple space has dimension exactly \(2(e-2)v=6v^2\). Under the terminal hypothesis, complementary-trace duality identifies the quotient by that space with the dual first-jet evaluation cokernel.

A genuine terminal complete intersection on the quadric exists at \(e=8\), \(v=2\), with balanced first-jet splitting and no extra equation through the complementary trace. Terminality on the quadric therefore does not force a positive first-jet defect.

There are also an exact terminal-mate criterion on a smooth pencil member, a lower bound on its associated torsion order, an infinite family of actual terminal quadric intersections with zero first-jet defect, and a higher-trace version of the criterion. Positive first-jet defect in the original \(v\ge2\) range is not established here. A positive example at \(v=1\) is given separately.

None of these quadric constructions supplies a complete exceptional tower on \(\operatorname{Bl}_C\mathbf P^3\), or a singleton STCI in \(\mathbf P^3\).

## 1. Existing theory and the concrete gap

The applicable established result is the residual-pair form of Cayley–Bacharach duality. Ein–Lazarsfeld, *Cayley–Bacharach theorems with excess vanishing*, Theorem 1.2, Lemma 1.3, Remark 1.4, and Appendix A, treats the trace pairing, including nonreduced residual schemes. Its general conclusion is an injection from the extra-equation quotient to the dual evaluation cokernel. Additional Koszul cohomology vanishings give equality here.

This theorem does not assert positivity. The question left by the pinned argument is whether actual terminal intersections force special first jets, and which finite tangent configurations extend to terminal pairs.

The pinned argument and the following linked proof homes were checked:

- [ruling_tangent_tests.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/arguments/spectral/ruling_tangent_tests.md).
- [quadric_continuation.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/arguments/equations/quadric_continuation.md).
- [marked_tower_traces.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/arguments/spectral/marked_tower_traces.md).
- [marked_tower_interpolation.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/results/marked_tower_interpolation.md).
- [exceptional_tower_degree.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/arguments/equations/exceptional_tower_degree.md).
- The first-symbol theorem in [diagonal_and_transverse_contact.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/arguments/normal-geometry/diagonal_and_transverse_contact.md), and the exact quadric-flag cohomology in [global_equation_jets.md](https://github.com/markluxton1/STCI/blob/4f8ca79f9230d3b265a48b00faa50eae8c0f06c6/research/arguments/equations/global_equation_jets.md#exact-global-freedom).

The finite construction realizes traces through \(J=1+\lfloor e/7\rfloor\), with ambient surfaces. Its two splitting types do not establish either terminal splitting. Section 5 below independently verifies an entire terminal quadric intersection.

## 2. Setup and the exact baseline

Work over an algebraically closed field of characteristic zero. On
\[
Q=\mathbf P^1_x\times\mathbf P^1_y
\]
use the convention that \(C:y=x^3\) has class \((3,1)\). Thus
\[
(a,b)\cdot(c,d)=ad+bc,\qquad K_Q=(-2,-2).
\]

Let
\[
e=3v+2,\quad v\ge2,\quad N=2e,\quad n=3e.
\]
Let \(U\subset C\) consist of \(N\) reduced marks with distinct \(y\)-coordinates. Assume
\[
Z=V(F,G),\qquad F,G\in H^0(Q,\mathcal O_Q(L)),\qquad L=(e,3e)
\]
is a proper complete intersection, supported at \(U\), curvilinear of length \(n\) at each mark and transverse to \(C\). An equation \(t\) of \(C\) therefore identifies the local algebra of \(Z\) with \(k[t]/(t^n)\).

Put
\[
Y_a=Z\cap aC,\quad b=2(e+v+1)-1=8v+5,\quad T=(1,b),
\]
\[
M=K_Q+2L-T=(6v+1,10v+5),\qquad B=M-L=(3v-1,v-1).
\]

The twisted Koszul resolution is
\[
0\to\mathcal O_Q(-3,-8v-7)
\to\mathcal O_Q(B)^{\oplus2}
\to\mathcal I_Z(M)\to0.
\]
The left bundle has \(H^0=H^1=0\), because both coordinates are negative. The middle bundle has no higher cohomology. Hence
\[
H^0(\mathcal I_Z(M))
=F\,H^0(B)\oplus G\,H^0(B),
\]
\[
\boxed{h^0(\mathcal I_Z(M))=2(3v)v=6v^2=2(e-2)v.}
\]
This checks both independence of the two multiple spaces and their exhaustion of all equations through \(Z\) in this twist.

## 3. Residual duality with the nonreduced schemes retained

In \(k[t]/(t^n)\), the annihilator of \((t^a)\) is \((t^{n-a})\). Thus
\[
\operatorname{Res}_Z(Y_a)=Y_{n-a}.
\]
For \(R=Y_{n-2}\), Gorenstein residual duality gives
\[
(\mathcal I_R/\mathcal I_Z)(M)\simeq\omega_{Y_2}(-T).
\]
Koszul and Serre duality identify
\[
H^1(\mathcal I_Z(M))\simeq H^2(K_Q-T)\simeq H^0(T)^*.
\]
The connecting map from \(H^0(\omega_{Y_2}(-T))\) is the dual evaluation map. Therefore
\[
\boxed{
\frac{H^0(\mathcal I_{Y_{n-2}}(M))}
{H^0(\mathcal I_Z(M))}
\simeq
\operatorname{coker}
\left[H^0(T)\to H^0(Y_2,\mathcal O_{Y_2}(T))\right]^*.
}
\]
Since \(H^1(\mathcal O_Q(T))=0\), its dimension is
\[
\delta=h^1(\mathcal I_{Y_2}(T)).
\]
The residual is defined by annihilators; it is not a disjoint set-theoretic complement.

## 4. The ruling counts the extra equations

For \(p:Q\to\mathbf P^1_y\), form
\[
0\to V\to\mathcal O_{\mathbf P^1_y}^{\,2}
\to p_*\mathcal O_{Y_2}(1,0)\to0.
\]
The map is onto stalkwise. Either \(y\) supplies the nilpotent direction of a double point, or a linear \(x\)-coordinate does. Distinct ruling images separate the marks.

Write
\[
V=\mathcal O(-\alpha)\oplus\mathcal O(-\beta),\quad
\alpha\le\beta,\quad \alpha+\beta=4e.
\]
Set \(k=4e-b-2=4v+1\). Since \(\alpha\le2e<b\) and \(k<2e\le\beta\),
\[
\boxed{
\delta=\max(0,\beta-b-1)
=\max(0,k+1-\alpha)
=h^0(\mathcal I_{Y_2}(1,k)).
}
\]
Thus the low-bidegree witness counts the extra dimension, rather than merely testing its positivity.

A \((1,\alpha)\) witness cannot contain \(C\), but contains all \(2e\) marks. Bézout gives
\[
1+3\alpha\ge2e,\qquad \alpha\ge2v+1,\qquad
\boxed{0\le\delta\le2v+1.}
\]
Vertical components of the witness are allowed in this argument.

## 5. A terminal example with no extra equation

Take \(e=8\), \(v=2\), so
\[
L=(8,24),\quad n=24,\quad T=(1,21),\quad k=9,\quad M=(13,25).
\]
Let \(\zeta\) be a primitive tenth root of unity.

### 5.1 The two graphs

Set
\[
\Gamma_\lambda:\ x=\lambda y^3,\qquad \lambda\in\{1,\zeta\},
\]
and let \(h\) define \(H=\Gamma_1\cup\Gamma_\zeta\), of class \((2,6)\).

The components meet only at zero and infinity, with length three at each. At zero their intersection ideal is \((x,y^3)\); the analogous ideal holds in inverse coordinates at infinity.

Their nonendpoint intersections with \(C\) are
\[
U_\lambda:\quad y^8=\lambda^{-3}.
\]
Each has eight points. The two sets have distinct \(y\)-values, so \(U=U_1\sqcup U_\zeta\) has sixteen marks. They are transverse intersections with \(C\): restricting \(y-x^3\) to \(\Gamma_\lambda\) gives \(y-\lambda^3y^9\), with derivative \(-8\) at these roots.

### 5.2 Full endpoint gluing

Parametrize \(\Gamma_\lambda\) by
\[
[X_0:X_1]=[S^3:\lambda T^3],\qquad [Y_0:Y_1]=[S:T].
\]
The bundle \(\mathcal O_Q(8,24)\) pulls back to \(\mathcal O(48)\). Prescribe
\[
s_\lambda=c_\lambda(T^8-\lambda^{-3}S^8)^6,
\qquad c_1=1,\quad c_\zeta=\zeta^8.
\]

At zero, in the ambient frame \(X_0^8Y_0^{24}\), the section modulo \(y^3\) is \(c_\lambda\lambda^{-18}=1\). At infinity, with \(u=1/y\) and frame \(X_1^8Y_1^{24}\), it is
\[
c_\lambda\lambda^{-8}(1-\lambda^{-3}u^8)^6,
\]
whose reduction modulo \(u^3\) is also one. All nonconstant terms begin in order eight.

Thus the sections agree on the full length-three intersection at both endpoints. The standard exact sequence for a scheme-theoretic union glues them into a section of \(\mathcal O_H(8,24)\).

### 5.3 Lifting to a smooth carrier and the terminal pair

The restriction kernel is \(\mathcal O_Q(6,18)\), with zero \(H^1\), so the glued section lifts to \(a\in H^0(Q,\mathcal O_Q(8,24))\).

Vary \(a\) by \(h\,H^0(\mathcal O_Q(6,18))\). At each point of \(U\), this varies the normal derivative to the graph freely, giving a smooth carrier \(A=V(a)\) tangent to that graph. The prescribed section is nonzero on \(H\setminus U\). On \(Q\setminus H\), the correction system gives an immersion and Bertini applies. A general lift is consequently smooth everywhere. Its positive bidegrees imply connectedness, and hence integrality.

On \(A\),
\[
\operatorname{div}_A(h)=6U.
\]
Therefore
\[
\boxed{Z=V(a,h^4),\qquad Z|_A=24U.}
\]
Both generators have class \((8,24)\) and no common component. At the marks \(A\) is transverse to \(C\); its local parameter can be taken to be an equation of \(C\). The local terminal algebra is exactly \(k[t]/(t^{24})\).

### 5.4 No \((1,9)\) witness

A divisor through \(Y_2\) meets each graph in length at least sixteen, because it contains eight double marks on that graph. But
\[
(1,9)\cdot(1,3)=12.
\]
A \((1,9)\) witness would therefore contain both graphs, impossible with first bidegree one. Hence \(\delta=0\), and
\[
\boxed{
H^0(\mathcal I_{Y_{22}}(13,25))
=a\,H^0(\mathcal O_Q(5,1))
\oplus h^4H^0(\mathcal O_Q(5,1)),\qquad h^0=24.
}
\]
This is a genuine terminal counterexample to mandatory extra equations on the quadric.

### 5.5 The splitting is actually balanced

The intersection argument excludes a \((1,l)\) witness for \(l\le12\). For \(13\le l\le15\), its restriction to \(\Gamma_\lambda\) must be
\[
(T^8-\lambda^{-3}S^8)^2q_\lambda,\qquad \deg q_\lambda=l-13\le2.
\]
At zero, full endpoint gluing requires \(q_\zeta=\zeta^6q_1\); at infinity it requires \(q_\zeta=\zeta q_1\). Because their degree is at most two, the length-three conditions see every coefficient. Since \(\zeta^5=-1\), both polynomials vanish. The restriction kernel has first bidegree \(-1\), so the original witness vanishes.

Thus \(\alpha\ge16\), and \(\alpha+\beta=32\) forces \((\alpha,\beta)=(16,16)\).

## 6. The exact terminal criterion on a smooth carrier

For any terminal pair, a general pencil member \(A\) is smooth away from the base by Bertini in characteristic zero. At a base point, the ideal \((u,t^n)\) has a nonzero linear part, so a general member is smooth there and transverse to \(C\). Positive bidegrees give connectedness and thus integrality.

The mate cuts the divisor \(nU\) on \(A\), so
\[
\boxed{\mathcal O_A(L)\simeq\mathcal O_A(nU).}
\]
Conversely, for a fixed smooth \(A\in|L|\) and reduced \(U\subset A\cap C\) with transverse intersection, this identity is sufficient. Lift the section with divisor \(nU\) using
\[
0\to\mathcal O_Q\to\mathcal O_Q(L)\to\mathcal O_A(L)\to0,
\qquad H^1(\mathcal O_Q)=0.
\]
Its nonzero restriction provides a proper mate with precisely the required terminal scheme.

Writing \(C|_A=U+W\), one has \(\deg W=8e\) and \(W\cap U=\varnothing\). The criterion is equivalent to
\[
\mathcal O_A(3eW)\simeq\mathcal O_A(8e,0).
\]
Equivalently,
\[
\eta=\mathcal O_A(1,3)(-3U)
=\mathcal O_A(3W)\otimes\mathcal O_A(-8,0)
\]
is \(e\)-torsion. This is a global condition absent from finite early realizations.

Restriction to \(A\) identifies the extra space with
\[
\boxed{
H^0(A,\mathcal O_A(B)(2U))/
H^0(A,\mathcal O_A(B)).
}
\]
Use \(H^1_Q(B)=0\) and \(H^0,H^1\) of \(B-L=K_Q-T\) equal to zero. The extras are sections after allowing double poles at \(U\), modulo regular sections.

The principal-parts boundary map has source dimension \(4e=12v+8\) and target
\[
h^1(A,\mathcal O_A(B))
=h^0(A,\mathcal O_A(T))=16v+12.
\]
It can be injective. Liaison identifies the obstruction but does not force a positive kernel.

## 7. A bound on the torsion order and on multiple pencil members

Let \(r\) be the exact order of \(\eta\), so \(r\mid e\). The relation \(\eta^r\simeq\mathcal O_A\) gives a section of \(\mathcal O_A(r,3r)\) with divisor \(3rU\).

Restriction from \(Q\) is onto: \(H^1(\mathcal O_Q(r-e,3r-3e))=0\), because the coordinates are both negative for \(r<e\), or both zero for \(r=e\). Lift to \(h_r\) of bidegree \((r,3r)\).

The divisor of \(h_r\) cannot contain \(C\), since then its restriction to \(A\) would also vanish on the nonempty residual \(W\). It contains all \(2e\) marks, so
\[
2e\le(r,3r)\cdot(3,1)=10r,\qquad
\boxed{r\ge e/5.}
\]

The restrictions of \(h_r^{e/r}\) and the original mate have the same divisor \(3eU\), and therefore differ by a scalar. Their difference on \(Q\) is a scalar multiple of the equation of \(A\). Thus the pencil contains \(h_r^{e/r}\), with exponent at most five.

Exponent one is allowed and is tautological. This does not assert that every terminal pencil has a nontrivial multiple member. In the original congruence class, the possible exponents are \(1,2,4,5\), subject to dividing \(e\). The \(e=8\) construction has torsion order exactly two.

## 8. An infinite family of terminal intersections

Take \(e=5d\), \(d\equiv1\pmod3\), \(d\ge4\). Then \(e=3v+2\) with \(v\ge2\). Choose a general degree-three morphism \(R=P/Q:\mathbf P^1_y\to\mathbf P^1_x\), and let
\[
H:\quad X_1^d Q(Y)^d-X_0^d P(Y)^d=0.
\]
It is the union of \(d\) graphs \(x=\lambda R(y)\), \(\lambda^d=1\), of total class \((d,3d)\).

The morphisms \(x^d\) and \(R(y)^d\) agree on the whole scheme \(H\); hence
\[
\mathcal O_H(d,-3d)\simeq\mathcal O_H.
\]
For general \(R\), \(U=C\cap H\) consists of \(10d=2e\) transverse marks away from the graph intersections. Their \(y\)-values are distinct: equality of \(y=x^3\) for two multipliers forces their ratio to have both cube and \(d\)-th power one, hence to be one.

The line-bundle identity yields
\[
\mathcal O_H(5d,15d)
\simeq\mathcal O_H(9d,3d)
=\mathcal O_H(3dC).
\]
Transport the section with divisor \(3dU\). It lifts to \(a\) of bidegree \((5d,15d)\), since the restriction kernel \(\mathcal O_Q(4d,12d)\) has zero \(H^1\).

As in Section 5, a general lift gives a smooth integral \(A\), tangent to \(H\) and transverse to \(C\) at \(U\). If \(h\) defines \(H\),
\[
\operatorname{div}_A(h)=3dU,\qquad
\boxed{Z=V(a,h^5),\quad Z|_A=15dU=3eU.}
\]
This is a proper terminal intersection of two \((e,3e)\) divisors. The torsion order is exactly \(d\), because it divides \(d\) and is at least \(e/5=d\).

### The infinite family also has zero first-jet defect

Write \(d=3s+1\), where \(s\ge1\), and put
\[
z=\frac{y}{R(y)^3}.
\]
For general \(R\), this map has degree ten and is unramified over \(z^d=1\). On a graph \(x=\lambda R(y)\), put \(\lambda=x/R(y)\). At a mark one has \(z=\lambda^3\), hence \(\lambda=z^{-s}\), and along its first jet \(\lambda\) is constant.

On the \(z\)-line consider the \(d\) double marks \(z^d=1\), with their respective constant values \(\lambda=z^{-s}\). Their rank-two evaluation kernel \(W_z\) is
\[
W_z\simeq\mathcal O(-d)^2.
\]
Here is a direct verification. A witness \(a(z)\lambda+b(z)\) with both coefficient degrees less than \(d\) must satisfy \(b=-z^{-s}a\) modulo \(z^d-1\). For a coefficient \(a_i z^i\), the derivative equation at these marks has coefficient \(s\) if \(i\ge s\), and \(s-d\) if \(i<s\), after reducing exponents modulo \(d\). Both are nonzero in characteristic zero. Thus every \(a_i\), and then \(b\), vanishes. The kernel has degree \(-2d\) and has no section after twisting by \(d-1\), proving the balanced splitting.

Pull this bundle back along \(z\). For an original witness \(a(y)x+b(y)\), multiplication by \(Q\) gives \(P\,a(y)\lambda+Q\,b(y)\). Since \(P,Q\) are sections of \(\mathcal O(3)\), this defines an injection of the original ruling kernel
\[
V_y\hookrightarrow z^*W_z\otimes\mathcal O(3)
=\mathcal O(3-10d)^2.
\]
At the marks \(P,Q\) are units, so this indeed maps into the pulled-back kernel on the entire double schemes. The map is injective as a map of sheaves even at zeros or poles of \(R\).

It follows that the minimum splitting index satisfies
\[
\alpha\ge10d-3>\frac{20d-5}{3}=4v+1=k.
\]
Therefore \(\delta=0\) for this entire family. This argument only claims the displayed lower bound on \(\alpha\); exact balance on the \(y\)-line is not needed.

## 9. Higher traces: one, two, and three deleted layers

The same \(T,M\) and Koszul vanishings give, for every \(1\le a\le n\),
\[
\boxed{
E_a:=
H^0(\mathcal I_{Y_{n-a}}(M))/H^0(\mathcal I_Z(M))
\simeq H^1(\mathcal I_{Y_a}(T))^*.
}
\]
Since \(h^0(T)=16v+12\):

| Deleted layers | Complementary trace | Extra dimension |
|---|---|---|
| \(1\) | \(Y_{n-1}\) | \(0\): polynomials in \(y\) interpolate the distinct marks. |
| \(2\) | \(Y_{n-2}\) | \(\max(0,4v+2-\alpha)\), between \(0\) and \(2v+1\). |
| \(3\) | \(Y_{n-3}\) | At least \(3N-h^0(T)=2v\). |

The \(e=8\) example shows that positivity after deleting three layers does not propagate back to two.

## 10. Generalizations with their cohomology hypotheses

### Arbitrary interpolation twist

Keep a terminal pair of type \(L=(e,3e)\), \(N=2e\), \(n=3e\), with \(e\ge3\). For
\[
2e-1\le b\le3e-1,\quad T=(1,b),\quad k=4e-b-2,
\]
one has \(M-L=(e-3,3e-2-b)\) with no higher cohomology. Then
\[
h^0(\mathcal I_Z(M))=2(e-2)(3e-1-b),
\qquad
\dim E_2=\max(0,k+1-\alpha)=h^0(\mathcal I_{Y_2}(1,k)).
\]
The cubic bound is \(\alpha\ge\lceil(2e-1)/3\rceil\).

### Unequal divisors and general residual schemes

Let \(S\) be a smooth projective surface, \(Z=D_1\cap D_2\) a proper complete intersection, \(Y\subset Z\), and \(R=\operatorname{Res}_Z(Y)\). Put
\[
M=K_S+D_1+D_2-T.
\]
There is an injection
\[
H^0(\mathcal I_R(M))/H^0(\mathcal I_Z(M))
\hookrightarrow
\operatorname{coker}[H^0(T)\to H^0(Y,T)]^*.
\]
It is an isomorphism if
\[
H^1(K_S+D_1-T)=H^1(K_S+D_2-T)=0.
\]
The reason is that the Koszul map \(H^1(\mathcal I_Z(M))\to H^2(K_S-T)\) is then injective. Its trace composite has the same kernel as the residual connecting map. Middle \(H^2\)-vanishing is unnecessary for this equality.

To identify the cokernel with \(H^1(\mathcal I_Y(T))\), also require \(H^1(\mathcal O_S(T))=0\). To make the denominator a direct sum of generator multiples, separately check \(H^0,H^1\) of \(K_S-T\). Both vanish on the quadric when \(T\) has nonnegative coordinates.

Curvilinearity is not needed for residual duality itself. It is needed to identify the residual with the opposite trace. With varying transverse lengths \(n_p\), the residual of \(Z\cap aC\) has local lengths \(\max(n_p-a,0)\). If an equation of \(C\) is not a parameter, use the colon ideal instead of this formula.

### A positive example outside the original continuation range

For \(e=5\), \(v=1\), take \(\Gamma:x=y^3\), of class \((1,3)\), and \(U=C\cap\Gamma\), its ten transverse points, including the endpoints. Lift a section of \(\mathcal O_Q(5,15)\) restricting to \(3U\) on \(\Gamma\), using \(H^1(\mathcal O_Q(4,12))=0\). A general lift defines a smooth \(A\), and \(Z=A\cap\Gamma^5\) is terminal of length fifteen at all marks.

Its first jets lie on \(\Gamma\), and \(\alpha=3\). Here \(k=5\), so \(\delta=3\). If \(c,h\) define \(C,\Gamma\), the three-dimensional extra space is represented explicitly by
\[
c\,h^4\,q(y),\qquad q\in H^0(\mathcal O_Q(0,2)).
\]
These have bidegree \(M=(7,15)\). On \(A\), their vanishing order is at least \(1+4\cdot3=13=n-2\). No nonzero such \(q\) makes the section vanish on all of \(Z\), since that would require double zeros at ten distinct ruling images. They are therefore independent modulo generator multiples and exhaust the defect.

This establishes positive terminal defects in the broader duality setup. It lies outside the pinned \(v\ge2\) continuation range.

## 11. What remains open

1. Does a terminal quadric intersection with \(\delta>0\) exist in the original \(v\ge2\) range? This note establishes zero-defect examples in unbounded degrees and a positive boundary example at \(v=1\).
2. Which terminal quadric traces arise from one globally embedded Cartier tower on the exceptional divisor of \(\operatorname{Bl}_C\mathbf P^3\)? The carrier line-bundle identity does not impose that ambient compatibility.
3. Failure of the sufficient first-jet interpolation test does not prove failure of continuation. Success at one step does not establish all later lifts.

The precise positive-defect problem is now the intersection of two loci of smooth carrier-and-mark pairs \((A,U)\): the terminal locus \(\eta^e\simeq\mathcal O_A\), and the locus where the first jets \(2U\subset A\) lie on a \((1,4v+1)\) divisor. These are respectively exact mate existence and exact positive defect on the quadric. Neither can be replaced by finite early realizability.

## References

- Lawrence Ein and Robert Lazarsfeld, *Cayley–Bacharach theorems with excess vanishing*, [arXiv:1909.08493v2](https://arxiv.org/pdf/1909.08493). Theorem 1.2, Lemma 1.3, Remark 1.4, Appendix A.
- E. D. Davis, A. V. Geramita, F. Orecchia, *Gorenstein algebras and the Cayley–Bacharach theorem*, Proc. AMS 93 (1985), 593–597, [DOI](https://doi.org/10.1090/S0002-9939-1985-0776185-6). Classical antecedent; the directly applicable surface formulation is Ein–Lazarsfeld.
- J. William Hoffman and Hao Hao Wang, *Curvilinear base points, local complete intersection and Koszul syzygies in biprojective spaces*, Trans. AMS 358 (2006), 3385–3398, [author preprint](https://www.math.lsu.edu/~hoffman/tex/wang/curvi/preprint.pdf). Relevant caution about bidegree-dependent cohomology.
- [Stacks Project, Lemma 29.4.6, tag 0C4J](https://stacks.math.columbia.edu/tag/0C4J): gluing across the full scheme-theoretic intersection.
- [Stacks Project, Section 33.47, Lemma 33.47.3](https://stacks.math.columbia.edu/tag/0FD4): Bertini for the correction systems away from their fixed divisor.
- Michela Artebani, Antonio Laface, Gian Pietro Pirola, *About the semiample cone of the symmetric product of a curve*, [arXiv:1502.00298](https://arxiv.org/pdf/1502.00298), Proposition 2.4. The pinned finite construction uses its grid/ruling torsion framework.
- Lucia Marino, *Conductor and separating degrees for sets of points in \(\mathbf P^r\) and in \(\mathbf P^1\times\mathbf P^1\)*, Boll. UMI (8) 9-B (2006), 397–421, [paper](https://www.bdim.eu/item?fmt=pdf&id=BUMI_2006_8_9B_2_397_0#page=21). Theorem 7.2 concerns reduced grid intersections of type \(((a,0),(0,b))\); its separator formulas do not replace nonreduced residual duality here.

The constructions and refinements above are derived applications of the checked theory. The literature search did not locate the exact \(e=8\) construction; no originality claim is made.
