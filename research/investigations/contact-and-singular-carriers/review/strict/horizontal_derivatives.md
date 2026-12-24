# Counting the derivative along repeated horizontal components

Provisional extension for fresh independent review, 24 December 2026. Use [the vertical rank theorem](../../exceptional/vertical_rank.md), [the local ramified estimate](../../exceptional/ramified_vertical_rank.md) and the local split in [the collision calculation](repeated_attachments.md). In this note \(D\) may be nonreduced and no distinctness is required at any attachment.

**Claim.** Over an algebraically closed field of characteristic zero let an actual proper degree-\((a,a)\) homogeneous pair have sole reduced support the fixed rational quartic. Take the smaller actual normal order \(e\ge2\) and suppose \(a\le4e\). Assume the **full generic ordinary normal initial ideal** is a complete intersection of coprime binary forms of degrees \(e,e+n\), where \(e(e+n)=a^2/4\). After pulling back to the blowup and dividing both equations by order \(e\), their exceptional restrictions define a common horizontal divisor \(D\) of bidegree \((d,e)\) times two binary multipliers. Then one or both of the following assertions hold.

1. Some horizontal component of multiplicity at least two in \(D\) is generically singular on every member of the common-order pencil.
2. Some common multiplier zero of order \(\alpha\ge2\) has a fiber \(V\) and a point \(p\in D\cap V\) where **both** next normal coefficients on \(V\) vanish to order at least two, allowing identically zero coefficients.

Thus any common multiplier divisor with only simple zeros requires the first alternative, even when repeated horizontal components collide or ramify at those zeros. These conditions are necessary within the stated regime. Neither is asserted sufficient. As in the companion notes the proof uses the generic CI to supply the common exceptional factor and the uniform horizontal cycle \(n[D]\).

## Setup

Suppose both alternatives fail. The general member \(S_0\) in class \(S=aH-eE\) is normal and integral by the same Bertini, generic regularity and connectedness argument as in [the vertical proof](../../exceptional/vertical_rank.md). Indeed the finite set of repeated horizontal components is generically regular by the first hypothesis on the pencil. On each repeated common fiber the normal derivative is nonzero and has only simple zeros among its attachments, by the second hypothesis. The other components are generically reduced in the cut by the exceptional surface \(E\), which gives generic regularity. We use the same reduction to complex analytic germs as in [the strict proof](../../exceptional/strict_rank.md).

Write \(D=\sum_i M_i H_i\) with distinct integral horizontal components of bidegree \((d_i,e_i)\). Use \((d_0,e_0)\) for the bidegree of \(D_{\rm red}\) and \((d_1,e_1)\) for the bidegree of \(D-D_{\rm red}\). In these aggregate subscripts 0 and 1 do not index the individual components.

Use the notation
\[
 A=4a-7e,\quad u=7a^2/4+7e^2-8ae,\quad n=a^2/(4e)-e,\quad
 \lambda=u/A .
\]
Include **all** vertical fibers in \(E|_{S_0}\), moving and fixed, and give each its multiplicity \(\alpha\). Along a moving fiber take \(\alpha=1,w=0\). Along a common fiber let \(w\) denote its coefficient in the common-order intersection \(W\). Thus
\[
 E|_{S_0}=D+\sum_V\alpha V,\quad W=nD+\sum_V wV,\quad
 \sum_V\alpha=A-d,\quad\sum_V w=u-nd.
\]
When \(\alpha>1\), \(w' = w/\alpha\) is an integer by the off-attachment index argument of [the repeated-fiber proof](../../exceptional/repeated_vertical_rank.md). There are at most \(e\) distinct attachment points and the derivative has degree \(e+1\) with at most simple zeros there. This leaves at least one zero off \(D\). Use \(w'=w\) when \(\alpha=1\).

Fix a fiber and put \(N=n-w'\). Near it the Cartier divisor \(W-w'E\) equals \(ND\). Its degree \(e+w'\) on \(V\) is positive, forcing \(N>0\). At each attachment put
\[
 m_i=I_p(H_i,V;E),\qquad m_0=\sum_i m_i,\quad m=\sum_i M_i m_i,\qquad
 k=\operatorname{ord}_p((ND)|_V).
\]
In local sums use only components through the point. We have \(\sum_{p}m=e,\ \sum_{p}k=e+w'\).

For a repeated horizontal component \(H_i\) the differential of \(S_0\) is a nonzero section of \(\mathcal O_E(S-E)|_{H_i}\) in the conormal direction of \(E\). This follows because the two derivatives tangent to \(E\) vanish on \(H_i\). Denote by \(q_i\) its order at the attachment, summed over branches on the normalization. The total order on the complete normalized component is
\[
 (A-7)e_i+(e+1)d_i
\]
since \(S-E\) has bidegree \((A-7,e+1)\). In local coordinates \(E=(t),V=(t,y)\) with surface equation \(y^\alpha f(x,y)+tB(x,y,t)=0\) this is the vanishing order of \(B|_{H_i}\).

## Local comparison

For an attachment define the integer
\[
 L_p=m_0-1+\sum_{i:M_i>1}(M_i-1)
       \big(m_i-1+q_i-\alpha m_i\big).
\]
This integer may be negative. Put
\[
 B_N(m,k)=m(N-1)-\tfrac N2(k-m),\qquad C_N=(N-1)(N-2).
\]
For the local negative Milnor index \(\nu_p\), zero at smooth points, we claim
\[
 2\nu_p\ \ge\
 2\alpha B_N(m,k)- nL_p
  -\alpha(m-m_0)\max(0,n-C_N). \tag{H}
\]

**Smooth and simple-derivative cases.** Always \(L_p\ge-\alpha(m-m_0)\). At a smooth point \(k=Nm\), so \(2B_N=-mC_N\). At a simple zero of \(B(x,0,0)\) with either \(\alpha>1\) or \(m>1\), [the collision calculation](repeated_attachments.md) gives
\[
 j>\alpha,\quad l=\alpha N/j\in\mathbf Z_{>0},\quad
 k=N(m-1)+l,\quad \nu_p=j-1 .
\]
The calculation uses only the multiplicity of the horizontal equation on the fiber. In particular it applies to a nonreduced \(D\). The integer inequality \(1/l\ge1-(l-1)/2\) gives
\[
 2\nu_p-2\alpha B_N(m,k)\ge
 2(\alpha-1)+\alpha(m-1)C_N.
\]
In both cases the surplus is at least \(\alpha(m-m_0)C_N\), giving (H). This handles all points with \(\alpha>1\).

**Other points on simple fibers.** Here \(\alpha=1\) and the surface is singular. The [local ramified estimate (6)](../../exceptional/ramified_vertical_rank.md) gives
\(2\nu_p\ge2B_N-N(m-1)\).
That local proof only uses \(\operatorname{div}(t)=D+V\), the intersection length \(m\), normality and the Cartier property of \(ND\). Reducedness of \(D\) was used later for the global discriminant. If every repeated component through the point has \(q_i\ge m_i+1\), then \(L_p\ge m-1\). This includes all points without a repeated component. Since \(n\ge N\), (H) follows.

Otherwise \(q_i\le m_i\) for some repeated component. All \(q_i\) are positive at a singular point, so \(L_p\ge m_0-1\). The preceding simple-derivative case takes care of \(B_x\ne0\). Suppose \(B_x=B_y=0\) at the origin. On each branch of \(H_i\), the terms of \(B(x,y,0)\) containing \(y\) have order strictly larger than the order of \(y\) there. Since \(q_i\le m_i\), at least one branch has derivative order at most its order of \(y\). Hence the order of \(B(x,0,0)\) is finite and at most \(m_i\). It is at least two. The gradient order along \(V\) is therefore
\[
 r=\min(m,\operatorname{ord}_x B(x,0,0))\le m_i\le m/2,\qquad m_0\ge2.
\]
If \(N=1\) then \(V\) is smooth Cartier and the point is smooth, excluded here. Formula (7) of the [ramified proof](../../exceptional/ramified_vertical_rank.md) gives
\[
 B_N\le r(N-1)-(m-r)C_N/2\le r(N-1)(4-N)/2 .
\]
For \(N\ge4\) this is nonpositive and for \(N=2,3\) it is at most \(r\). Thus \(2B_N\le2r\le e\le n(m_0-1)\), which proves (H).

It remains to treat \(B_x=0,\ B_y\ne0\). In the local equation \(yf+tB=0\) we have \(f\in(x,y)^2\) because of the repeated component. The pair \((y,t)\) has nondegenerate quadratic part and the Morse lemma with parameter \(T=x\) gives \(uv=T^j\) with \(j\ge2\) finite by normality. The marked \(V\) projects isomorphically to \(T\).

Here is a direct degree check for this marking. After interchanging the factors and rescaling by units in \(T\), the curve has \(u=T^r,v=T^{j-r}\) with \(1\le r\le j/2\). The divisor of \(u-T^r\) is \(V+rL\), where \(L=(u,T)\) and \(\operatorname{div}(u)=jL\). The Cartier index of \(L\) is \(j\) by the cyclic quotient presentation, as in [the repeated-fiber proof](../../exceptional/repeated_vertical_rank.md). Since \(NV\) is Cartier, \(l=Nr/j\) is integral. The function
\[
 h_j=(u-T^r)^j/u^r
\]
cuts \(jV\). At the generic point of \(V\), the ratio \(t/(u-T^r)\) restricts to a function of order \(m-r\) at the attachment. Indeed \(df_{S_0}\wedge dt\) in the two normal coordinates of the marked curve has order \(m\) by the plane cut \(yf(x,y)\). In coordinates \(u-T^r,v-T^{j-r}\) the gradient has orders \(j-r,r\), so the coefficient of \(t\) in the free quotient with generator \(u-T^r\) has order \(m-r\). Restriction of \(t^j/h_j\), which cuts \(jD\), gives
\[
 k=N(m-r)+rl,\qquad
 B_N=r(N-1)-Nr(l-1)/2-(m-r)C_N/2\le j-r\le j-1.
\]
This proves (H) in the last case.

## Total derivative and discriminant degrees

Put \(L=\sum_{V,p}L_p\). The discriminant of \(D_{\rm red}\) bounds the sum of \(m_0-1\) by \(2d_0(e_0-1)\), as in the [ramified proof](../../exceptional/ramified_vertical_rank.md). Use the same bound \(2d_i(e_i-1)\) separately on \(H_i\) for \(m_i-1\). The sum of \(\alpha m_i\) over all these fibers is \((A-d)e_i\). The derivative orders \(q_i\) over the attachments are bounded above by their full degree. Therefore
\[
 \begin{aligned}
 L&\le 2d_0(e_0-1)+2\sum_i(M_i-1)d_i(e_i-1)
            +(d-7)e_1+(e+1)d_1\\
  &\le 2ed-2d_0-d_1-7e_1. \tag{I}
 \end{aligned}
\]
For the last inequality \(\sum_i (M_i-1)d_ie_i\le\min(d_1e_0,d_0e_1)\). When \(d>0\) put \(s=d_1/d,\ z=e_1/e\). For \(s\le z\) the quadratic terms after division by \(ed\) are bounded by
\[
 2(1-s)(1-z)+2s(1-z)+s+z
   =2-z+s\le2 .
\]
The other order follows by symmetry. For \(d=0\) the bound is immediate.

## Summation and variance

Summing the \(B_N\) terms over a fiber gives \(N(e-w'/2)-e\), and \(\sum_p(m-m_0)=e_1\le e-1\). The rank bound and the cancellation in [the vertical proof, (5)](../../exceptional/vertical_rank.md) give
\[
 2(G(a,e)+ed)\le
 \sum_V\alpha w'(n-w')+nL+
 \sum_V\alpha(e-1)\max(0,n-C_N).
 \tag{J}
\]
Keep the exact squared deviations in the first term. With \(\lambda=u/A\),
\[
 \sum_V\alpha w'(n-w')=
 u(n-\lambda)-nd(n-2\lambda)-d\lambda^2
   -\sum_V\alpha(w'-\lambda)^2 .
\]
The bounds \(n\ge16e/9,\ 0\le\lambda\le n/9\) follow from \(10e/3\le a\le4e\), \(u\ge0\) and
\(An-9u=(a-4e)(28e^2-27ea+2a^2)/(2e)\).

In fact for each fiber
\[
 (w'-\lambda)^2\ge(e-1)\max(0,n-C_N). \tag{K}
\]
To see this minimize \((n-\lambda-N)^2+(e-1)(C_N-n)\) over real \(N\). The minimum is
\[
 \frac{e-1}{4e}\big[(2(n-\lambda)-3)^2-e(4n+1)\big].
\]
The bracket is bounded below by \((16n/9-3)^2-e(4n+1)\), increasing on \(n\ge16e/9\) for \(e\ge2\). At \(n=16e/9\) it is positive for \(e\ge7\). When \(2\le e\le6\), integrality forces \(a=4e\). Indeed \(a\) is even and \(b=(4e-a)/2\) satisfies \(0\le b\le e/3,\ e\mid b^2\), whence \(b=0\) in this range. Now \(n=3e\) gives positivity as well. This proves (K).

Use (I) and (K) in (J) to obtain
\[
 2(G+ed)\le u(n-\lambda)
 +nd\big(2e-(n-2\lambda)\big)-d\lambda^2
 -n(2d_0+d_1+7e_1). \tag{L}
\]

If \(a/e\ge23/6\) then \(n-2\lambda\ge7n/9\ge 7\cdot385e/1296>2e\). For \(e\ge3\) this contradicts \(2G>u(n-\lambda)\) from the [vertical proof](../../exceptional/vertical_rank.md). When \(a/e\le23/6\) and \(e\ge3\), use \(nd\le u\) to bound the right side of (L) by
\[
 u\max(n-\lambda,2e+\lambda)
 \ \le\ (295/144)(385/144)e^3 < (11/2)e^3 .
\]
Here \(u\le295e^2/144,\ n\le385e/144,\ \lambda\le e/3\). This contradicts \(G>11e^3/4\) as in the [ramified proof](../../exceptional/ramified_vertical_rank.md).

When \(e=2\), \(a=8,\ n=6,\ u=12,\ \lambda=2/3,\ G=28\). If \(D\) is nonreduced then \(e_1=1\), so the right side of (L) is at most \(64-42=22\), impossible. For reduced \(D\) with \(d>0\), \(d_0=d\) and the same right side is at most \(64-12=52<56\). For reduced \(D\) with \(d=0\) use the [repeated-fiber proof](../../exceptional/repeated_vertical_rank.md) directly since all directions are distinct. This proves the claim.

[Symbolic checks](horizontal_derivatives.py) and [their log](horizontal_derivatives.txt) verify the comparisons. They do not supply the geometric argument.
