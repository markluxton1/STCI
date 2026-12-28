# A common second-order zero is necessary

Provisional extension for independent review. Work under the hypotheses of [vertical_rank.md](../../exceptional/vertical_rank.md), with \(e\ge2\), equal degree \(a\le4e\), full generic ordinary initial binary CI \((e,e+n)\) and reduced horizontal divisor \(D\). Drop the two conditions on the common multiplier and on the fibers of \(D\) over its zeros. Keep the actual homogeneous pair, sole support, fixed quartic and characteristic zero throughout.

**Claim.** Some common vertical fiber \(V\) of multiplier multiplicity \(\alpha\ge1\) and some point \(p\in D\cap V\) have both properties below.

* Either \(\alpha>1\) or the intersection multiplicity \(m=I_p(D,V;E)\) is greater than one.
* Both next normal coefficients at \(V\) vanish to order at least two at \(p\), including the possibility of identically zero coefficients.

Here \(m\) is the length in the exceptional surface. It allows branching, singularities and collisions on the reduced horizontal divisor. In local coordinates \(E=(t), V=(t,y)\), write each common-order transform as
\[
 y^\alpha f(x,y)P_i(y)+tA_i(x,y,t),\qquad D=(f,t)
\]
with at least one \(P_i(0)\ne0\), and use the coefficients \(A_i(x,0,0)\) on \(V\). At the indicated points the first-jet tests modulo \(x^2\) are intrinsic. A change of lifted coordinates adds a multiple of a derivative tangent to \(E\), which restricts on \(V\) to zero for \(\alpha>1\), and to a multiple of \(f(x,0)\) for \(\alpha=1\). In the latter case the test only uses \(m\ge2\). Changes of local frames act by units.

## Reduction

Suppose no such point exists. A general member \(S_0\) of the common-order pencil then has next coefficient nonzero or simply vanishing at every such point. There are only finitely many. At \(\alpha>1\) this is the nonzero normal derivative section \(T_V\) of degree \(e+1\) in [repeated_vertical_rank.md](../../exceptional/repeated_vertical_rank.md). In particular \(S_0\) is generically smooth along that fiber. The same normality and integrality argument applies since \(D\) is reduced. On an ordinary transverse simple fiber the original proof is unchanged. Moving fibers are chosen away from the branch and singular values.

Write \(w\) for the coefficient of \(V\) in the cycle of the base scheme. For \(\alpha>1\) at most \(e\) zeros of \(T_V\), counted with multiplicity, are attachments. At every zero off \(D\), the proof of [repeated_vertical_rank.md](../../exceptional/repeated_vertical_rank.md) gives local index \(\alpha\) and at least \(\alpha-1\) negative squares per unit of vanishing. Hence \(w'=w/\alpha\) is integral. This integrality is automatic for \(\alpha=1\). Put \(N=n-w'\). Near \(V\) we have
\[
 E|_{S_0}=D+\alpha V,\qquad
 W-w'E=ND,\qquad
 \sum_{p\in V\cap D} k_p=e+w',\qquad k_p=\operatorname{ord}_p((ND)|_V).
\]
In particular \(N>0\) by positivity of this sum. Also \(\sum m_p=e\).

## Local computation with a collision

At a point in the claim's first bullet divide by the general member's unit multiplier and use the equation
\[
 y^\alpha f(x,y)+tA(x,y,t)=0,\qquad \operatorname{ord}_x f(x,0)=m.
\]
If \(A(0)\ne0\) the surface is smooth and \(k=Nm\). If \(A(x,0,0)\) has a simple zero, put \(X=A\). This is a coordinate since \(A_x(0)\ne0\). Splitting the nondegenerate pair \(tX\) over \(y\) as in the repeated-fiber proof gives
\[
 X'T'=u(y)y^j,\qquad u(0)\ne0,\qquad V=(y,T').
\]
Indeed the critical section has \(X,t=O(y^\alpha)\), so the critical value has order \(j\ge\alpha+1\). It cannot vanish identically by normality. At \(y=0\) the plane section is \(tX=0\) and we choose the label \(T'\) to vanish on \(V\). Thus \(X'\) is a uniformizer on \(V\) at the point.

There is no need to parameterize \(D\). At the generic point of \(V\) the local equations give
\[
 \operatorname{ord}_p\left((t/y^\alpha)|_V\right)=m-1,\qquad
 \operatorname{ord}_p\left((T'/y^j)|_V\right)=-1 .
\]
The first ratio is \(-f/A\), the second is \(u/X'\). Since \(\operatorname{div}(T')=jV\), the function \(t^j/(T')^\alpha\) cuts \(jD\). Restricting to \(V\) now has order \(j(m-1)+\alpha\). Comparing with the Cartier divisor \(ND\) gives
\[
 k=N(m-1)+l,\qquad l=N\alpha/j\in\mathbf Z_{>0}.
\]
This also holds with \(j=\alpha,l=N\) at smooth points. For \(m=\alpha=1\) use the original transverse computation \(k=N/j\). If \(N=1\), integrality excludes \(j>\alpha\) and all attachments have \(k=m\), contradicting \(\sum k=e+w'\) for a common fiber. Thus \(N\ge2\).

## Recovering the rank estimate

Set \(B(m,k)=m(N-1)-N(k-m)/2\). At a smooth point \(B(m,Nm)\le0\). At a simple-zero singularity,
\[
 B(m,k)=N-1-\tfrac N2(l-1)+(m-1)(N-1)(1-N/2)
 \le N/l-1
\]
by the positive-integer reciprocal inequality. Consequently \(j-1\ge\alpha B(m,k)+(\alpha-1)\). The same bound for a transverse \(\alpha=1\) attachment is the original calculation. On a repeated fiber each attachment zero of \(T_V\) thus contributes at least \(\alpha-1\) extra. Its other zeros supply the rest of \((e+1)(\alpha-1)\). The total lower bound per fiber becomes
\[
 \alpha\big(N(e-w'/2)-e\big)+(e+1)(\alpha-1).
\]
If \(e=2\) and a simple common fiber has \(w'=1\), then \(N=5\) and all \(l\mid5\) are odd, so \(k-m=4(m-1)+(l-1)\) is even at every attachment. This contradicts \(\sum(k-m)=1\). All remaining numerical steps including the repeated-fiber correction are unchanged from the two companion notes. This proves the claim.

At simple common fibers one can also allow the Du Val and primitive cases in [attachments.md](attachments.md) with the same numerical proof. For those cases the separate parity proof there remains applicable. This argument leaves common second-order zeros, unequal degrees and nonuniform horizontal contact open.

## Allowing a nonreduced horizontal divisor

Keep the other hypotheses, and interpret \(D\) with its full multiplicities. Then either the common second-order zero in the claim occurs, or the entire common-order pencil is singular generically on some repeated horizontal component. The latter says that the direction polynomial has a repeated factor there and both next coefficients vanish along its reduced component. The derivative in the exceptional normal direction restricts intrinsically there since the tangent derivatives on \(E\) vanish.

Indeed suppose the latter alternative fails and the common second-order zero does not occur. Choose a fixed pencil member \(F'\) with nonzero multiplier and smooth at the generic point of every horizontal component. These are finitely many nonempty open conditions on the pencil. The general member \(S_0\) is likewise generically regular on every horizontal component, hence still normal by the vertical argument and Bertini. At a common fiber all fixed-fiber calculations above use \(D\) as a divisor, with \(m\) computed by its complete local equation in \(E\). They apply unchanged, including when \(D\) is nonreduced. The only further issue is the moving fibers.

At a general moving fiber, avoid the singular and branch values of the reduced horizontal components, their pairwise intersections, the zeros of the fixed multiplier and the singularities of \(F'\) on those reduced components. These are finitely many base values. Let \(H_0\) be one reduced horizontal component of multiplicity \(m\) in \(D\), and take an attachment on it. For \(m=1\) use the transverse proof. If \(m>1\), lift a parameter \(z\) cutting \(H_0\) on \(E\). Since \(F'|_E\) is a unit times \(z^m\) and \(F'\) is smooth there, its derivative normal to \(E\) is nonzero. Hence \((F',z)\) also cuts \(H_0\) locally. On the smooth surface \(F'=0\) the mate cuts exactly \(mnH_0\) by the horizontal cycle and absence of other base components through this point. Thus
\[
 S_0=F' w+z^{mn}v,\qquad v\text{ a unit}.
\]
Restrict to \(E\), divide by \(z^m\), and then restrict to \(H_0\). Since \(mn>m\), \(w|_{H_0}\) is the ratio of the moving and fixed multipliers. This ratio has a simple zero by separability and choice of the moving fiber. Consequently \(F',w,zv^{1/(mn)}\) are analytic coordinates and the singularity is \(A_{mn-1}\). Its negative rank \(mn-1\) is at least \(m(n-1)\), so the total per moving fiber is still at least \(e(n-1)\). The original numerical contradiction follows.

The proof only needs uniform horizontal cycle \(n[D]\), common-order restrictions of the indicated form, and the same degree and sole-support hypotheses. The generic binary CI supplies this cycle. A repeated factor alone need not make the actual transforms singular there.
