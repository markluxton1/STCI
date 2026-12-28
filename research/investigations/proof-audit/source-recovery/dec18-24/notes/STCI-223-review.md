# PR 223 review — when keeping the weights together matters

Reviewed [PR #223](https://github.com/markluxton1/STCI/pull/223) at [b6486a8](https://github.com/markluxton1/STCI/commit/b6486a8a3fa496c1ee6812c52c194d1f663a06e6). The observations below are deductions from the draft. They concern its one-mark inequality. The full interpolation pencil contains more information.

## What the draft establishes

For a proper homogeneous CI in characteristic zero whose entire cycle consists of the orbit quartics, the [interpolation formula (1)–(5)](https://github.com/markluxton1/STCI/blob/b6486a8a3fa496c1ee6812c52c194d1f663a06e6/research/arguments/torus/orbit_endpoint_interpolation.md#the-interpolation-formula) recovers the actual multiplicity at a mark by subtracting consecutive local lengths of interpolation cokernels. The inputs include the two contracted primary schemes at the ends of the orbit parameter and the sum of the weight widths. Merely evaluating the two initial equations or recording the two special fibers loses information. The proof uses the [Noether linkage sequence, Prop. 2.3](https://arxiv.org/pdf/math/0003075#page=4) locally and [duality](https://stacks.math.columbia.edu/tag/0E31) on the proper residual curve.

The [numerical estimate (14)](https://github.com/markluxton1/STCI/blob/b6486a8a3fa496c1ee6812c52c194d1f663a06e6/research/arguments/torus/orbit_resultant_bounds.md#forcing-a-contribution-outside-a-proposed-list) uses less information. In the displayed $(4,5)$ pair it bounds one mark by three copies out of five. In the $(8,10)$ shear it can give zero as a lower bound outside that mark. Neither exact recovery nor the inequality proves that every nonzero-moment CI has a second mark or a balanced subcycle.

## Test all weights together

Use the notation of [equations (6)–(8)](https://github.com/markluxton1/STCI/blob/b6486a8a3fa496c1ee6812c52c194d1f663a06e6/research/arguments/torus/orbit_mark_forcing.md#the-test-at-one-point). Fix an actual mark $p$. Its generic transverse algebra is $A$ over $k(r)$ with maximal ideal $\mathfrak n$. Write $\rho(P)=\min\{i:\mathfrak n^i P A=0\}$, allowing zero when $P$ vanishes in $A$. For degree $c$ with $4(a+b-c)-7>0$ put
$$
h_c=\left\lceil\frac{4(a+b-c)-7}{7}\right\rceil-1.
$$
If $p$ were the only mark, (8) would imply injectivity of the following **$k$-linear** map for $S=k[z,x,y,w]$.
$$
(S/I_Z)_c\longrightarrow A/\operatorname{Ann}_A(\mathfrak n^{h_c}),
\qquad [P]\longmapsto P(1,r,r^3U,r^4V).
$$
Indeed a nonzero class survives somewhere by purity and full support. If it survives only at $p$, (8) requires $7\rho(P)\ge4(a+b-c)-7$, whereas a kernel class has $\rho(P)\le h_c$. For $c<a$ the source is all of $S_c$. The field matters because arbitrary $k(r)$-linear combinations need not come from global forms of degree $c$.

This reformulation allows both equations to be singular. It is a necessary condition, with no assertion that an extra kernel class always exists.

## A limitation of single weights in every degree

Suppose $4\le a\le b$, $A\simeq k(r)[e]/(e^n)$ with $n\ge2$, and the tangent direction in the **fixed $(U,V)$ coordinates** varies nontrivially with $r$. Suppose also that the constant test passes, $7n\ge4(a+b)-7$. Then no nonzero single-weight form of degree $c\le b$ can violate the individual one-mark inequality at $p$.

Indeed, remove its power of $r$ to get a nonzero Laurent polynomial with coefficients in $k$. Its order $m$ at $p$ equals the generic vanishing order of the original form along $C_p$. Factoring out $j$ copies of the unique quadric through $C_p$ gives $c-2j\ge3(m-j)$ by restriction of the remaining surface to the quadric, where $C_p$ has type $(3,1)$. Thus $m\le c/2<n$. Its initial binary form cannot vanish on a nonconstant family of tangent directions. In $A$ the order is therefore exactly $m$, and
$$
7\rho(P)=7(n-m)\ge4(a+b)-7-7c/2\ge4(a+b-c)-7.
$$
The bounds on $\rho(P)$ from valid splitting levels cannot reverse this inequality. This limitation concerns individual tests. It does not exclude joint constraints on which endpoint schemes can occur.

## Check on the sheared pair

Take the [draft's example](https://github.com/markluxton1/STCI/blob/b6486a8a3fa496c1ee6812c52c194d1f663a06e6/research/arguments/torus/orbit_endpoint_examples.md#a-change-of-thickening-with-fixed-cycle) with $A_\eta=F^2+z(Q+\eta z^2)G$, $Z_\eta=V(A_\eta,G^2)$, $\eta\ne0$. At $p_+=(1,1)$ use $h=U-1$, $j=U^3-V^2$, $\tau=r^5$. The linear part of the stripped $G$ is $(1+\tau)(h+\tau j)$. The degree-eight surface is smooth there generically with the same varying tangent. On $G=0$, $h$ and $U-V$ have order one, so identity (11) gives order three for $F$. Consequently
$$
\operatorname{length}(A_\eta,G)=\operatorname{length}(F^2,G)=6
$$
in the generic ambient transverse ring at this one mark. Thus on the smooth degree-eight surface $G$ has order six, and cutting by $G^2$ gives $A\simeq k(r)[e]/(e^{12})$. The constant test passes since $84\ge65$. All single weights through degree ten pass by the preceding argument.

But $G$ itself is a nonzero class of degree five in $S/I_{Z_\eta}$. It gives
$$
7\rho(G)=7\cdot6=42<45=4(8+10-5)-7.
$$
Hence another mark must carry $G$. This deduction uses the local order and the square presentation, without looking up the second mark. The example supplies its own mixed-weight polynomial. A general pair need not supply an evident one. The outstanding question is whether global low-degree equations impose a comparable cancellation for an arbitrary prospective singleton.

The draft’s exact SymPy example script passed at the reviewed commit. The deductions above are separate from that script.
