# Low-degree equations on the saturated layers

Provisional deduction. Work over an algebraically closed field of characteristic zero with the fixed quartic in coordinates \([z:x:y:w]=[s^4:s^3t:st^3:t^4]\).

## One comparison in arbitrary degrees

Let \(Z=V(F_a,G_b)\) be a proper CI with sole reduced support \(C\). Let \(P_i\subset\mathcal O_Z\) be the saturation of the \(i\)-th power of the nilradical, with \(P_0=\mathcal O_Z\). Equivalently, require this order generically and contract. Put \(E_i=P_i/P_{i+1}\). These are vector bundles on \(C\) since they are killed by the nilradical and torsion free. The filtration terminates by purity. For \(d<\min(a,b)\), every degree-\(d\) form restricts injectively to \(Z\), by the CI Koszul resolution. Filtering sections gives
\[
 \binom{d+3}{3}\le\sum_{i\ge0}h^0(E_i(d))\qquad(d\ge0).
\]
More usefully, an actual degree-\(d\) equation of generic order at least \(i\) defines a section of \(E_i(d)\). If its forced zeros exceed the degree of this line bundle in a rank-one layer, the equation passes to \(P_{i+1}(d)\). If all later layers have no sections, the equation must be zero. This uses the full support hypothesis for purity and the degree cutoff for injectivity. The count requires no assumption on the generic embedding dimension and applies in every characteristic. No surjectivity of an individual layer restriction is asserted.

This is the section-bound idea in Djaljapayan, [quintic preprint, §4.1.2, (4.4)](https://hexagonmath.org/pdf/2612.05475v1#page=13), applied directly on the CI and refined by a particular test equation. Compare the principal-parts gaps in §2.4, Proposition 2.6. Neither the reported computer-assisted quintic theorem nor its Proposition 2.6 is a premise. The layer-count mechanism already appears in STCI-R-0170. The gain here is the use of a low-degree form whose *first available section has prescribed zeros*.

## New sextic consequence

For every hypothetical singleton \((6,6)\) on the fixed quartic with \(L=\mathcal O_{\mathbf P^1}(-7)\), degree two for \(D_2\) is impossible. In degree three for \(D_2\) one necessarily has
\[
 D_3=D_2+B',\qquad \deg B'=5,\qquad
 \operatorname{Supp} B'\cap\operatorname{Supp}D_2=\varnothing,
 \qquad D_4=D_3+D_2 .
\]
Consequently if a pencil member has generic normal order two, the only remaining second defect degree is **four**. This removes the whole mixed-order degree-three row left open in STCI-R-0141. No ADE assumption is involved. The additional [socle calculation](three.md) addresses all pencil orders in degree three. The final subsection gives the separate shorter argument for a member of order two.

Use the established [sextic pair reduction](../../../../arguments/carriers/sextic_pair_reduction.md), sections “Why every pair is generically curvilinear”, “The complete necessary divisor profile”, and “The constant-direction triple and its actual defects”. The generic algebra has length nine and is curvilinear. Write \(A=D_2,B=D_3,T=D_4\) and \(b_3=\deg B\). In the stated \(L\) row,
\[
 E_i=L^i(D_i),\quad (D_i)_{i=0}^8=(0,0,A,B,T,2T-B,2T-A,2T,2T),\quad
 \deg T=11,\quad A\le B,\quad A+2B\le2T.
\]
Twisting by \(d\) adds \(4d\) to the degree. Locally take a parameter \(\pi\), a generator \(v\) of the first layer, and a second normal coordinate \(m\) in the kernel of that quotient. Over the fraction field,
\[
 m=\beta v^2+\gamma v^3\pmod {v^4}.
\]
Write \(a_p=A_p,b_p=B_p\) for the coefficients. The pole order of \(\beta\) equals \(a_p\). Since \(\pi^{a_p}(m-\beta v^2)\) has generic order at least three, its coefficient in units of \(v^3\) has pole order at most \(b_p\). Thus
\[
 \operatorname{ord}_p\gamma\ge-a_p-b_p.
\]
Here \(v^3\) has order \(b_p\) in a regular frame of \(E_3\). This also holds at a nonprimitive point by the definition of the saturated layers.

### The doubled endpoint

By reversal take \(A=2[0]\) and, on \(z=1\), put \(x=t,\ v=y-t^3,\ u=w-t^4-3tv/2\). We have \(m=u,\ \beta=3/(8t^2)\). These are the triple coefficients of the cubic \(J=y^3-xw^2\), as in [the mixed-order proof, §2](../../../../arguments/carriers/sextic_exceptional_order_histories.md). The triple follows from the axis calculation and uniqueness in \(H^0(\mathcal O(2-7))=0\), independently of the orders of the chosen generators.

Indeed
\[
 J=-2t^5u+\tfrac34t^3v^2+v^3-3t^2uv-tu^2.
\]
Its order-three coefficient is \(-1/8-2t^5\gamma\), so its section of \(E_3(3)\) has order at least \(\min(b_0,3)\ge2\) at zero. But \(b_3\le10\) and \(\deg E_3(3)=b_3-9\le1\). It must vanish. All subsequent layers have negative twisted degree (the fourth has degree \(-5\), the fifth \(-1-b_3\), and the remaining ones are negative). This contradicts injectivity in degree three.

### The three simple poles

The same triple classification now gives \(A=[0]+[-2]+[\infty]\) and, after torus normalization, \(m=u+v,\ \beta=3/(8t(t+2))\). Since \(A\) is reduced, \(A+2B\le2T\) implies \(A+B\le T\), so \(3\le b_3\le8\). In twist four the nine layer degrees are
\[
 (16,9,5,b_3-5,-1,3-b_3,-7,-11,-18).
\]
Hence \(35\le33+|b_3-4|\), giving \(b_3\ge6\). All layers from the fourth onwards have negative degree. Every nonzero quartic through this triple gives a nonzero section of \(E_3(4)\).

Use one of the quartics already exhibited in [the quartic-pair proof, §5, constant direction](../../../../arguments/normal-geometry/quartic_pair_obstruction.md). Write \(q=zw-xy,\ H=z^2y-x^3,\ K=zy^2-x^2w\) and
\[
 P=-(y+w)(16H+(16z+8x)q)+(4y+w)K-y^2q .
\]
In weights \(\mathrm{wt}(m)=2,\mathrm{wt}(v)=1\), substitution gives through weight three
\[
 -2t^3(t+2)^3m+\tfrac34t^2(t+2)^2v^2-3t(t+2)(t+4)mv+(t+4)v^3.
\]
So \(P\) contains the triple. Its order-three coefficient on \(Z\) is
\[
 -(t+4)/8-2t^3(t+2)^3\gamma.
\]
At zero and \(-2\) this gives order at least \(\min(b_p,2)\) as a section of \(E_3(4)\). The identical estimate holds at infinity. Indeed the change \([z:x:y:w]\mapsto[w:4y:64x:256z]\) gives \(t\mapsto4/t\) on \(C\), fixes the direction \(u+v=0\) by its first-order action, and permutes \(A\). It therefore preserves the triple by the uniqueness of the correction with this bound, since \(H^0(\mathcal O(3-7))=0\). Direct substitution gives \(P(w,4y,64x,256z)=65536P(z,x,y,w)\). Apply the estimate at zero to the transformed pair. In particular this does not assume invariance of \(Z\).

The nonzero section has
\[
 b_3-5\ge\sum_{p\in A}\min(b_p,2)\ge3.
\]
Thus \(b_3=8\), each \(b_p=1\) on \(A\), and \(T=A+B\) by degree. This proves the asserted pattern.


### Why an order-two member is impossible in this row

Suppose there is an order-two sextic \(G\). Its restriction to the containing quadric \(Q=(q=0)\) is \(v^2R(y)\) on \(z=1\), with \(R\) a nonzero binary quartic on the ruling line. Use [STCI-R-0141](../../../../results/sextic_mixed_triple_quadric_ruling.md), or the following calculation. Write its ordinary quadratic part \(A_2m^2+B_2mv\) and write \(\Gamma\) for its pure \(v^3\) coefficient. The pure quadratic coefficient vanishes by the triple, and \(\Gamma=-\beta B_2\) by the next order. On \(Q\), \(m=(1-t/2)v\), giving
\[
 R(t^3)=(1-t/2)^2A_2+(1-t/2)B_2 .
\]
Thus \(R(8)=0,\ R'(8)=-B_2(2)/24\). At \(t=2\), \(m=0\) on the slice, so \(R'(8)=\Gamma(2)=-3B_2(2)/64\). These force a double zero at 8.

The poles on \(A\) have three *distinct* ruling images \(0,-8,\infty\). At least one is missed by \(R\). Use the above coordinate reversal if it is infinity. There \(B_2\) vanishes by regularity of \(\Gamma\), and \(A_2\) is a unit by the displayed restriction. On substituting the generic graph into \(G\), the fourth-order coefficient gives
\[
 0=B_2\gamma+A_2\beta^2+[mv^2]G\,\beta+[v^4]G .
\]
The last two terms have poles of order at most one. The second has a pole of order two. The first has a pole of order at most one since \(a_p=b_p=1\) and \(B_2\) vanishes. Contradiction.

Finally, [the established mixed-order blowup count, §1](../../../../arguments/carriers/sextic_exceptional_order_histories.md) already forces \(L=\mathcal O(-7)\), \(2\le\deg D_2\le4\) in this setting. Any order-two member admits an independent order-one companion by generic curvilinearity. Thus at this step degree four is the sole remaining mixed row. It is treated by the separate [ruling argument](mixed.md).
