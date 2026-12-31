# A joint endpoint contact budget from the actual homogeneous pair

30 December 2026 · Research note · characteristic zero

## Conclusions

For any proper intersection of surfaces of degrees \(a,b\) with generic multiplicity \(m\) on the distinguished rational quartic \(C\), put \(R=[V(F,G)]-m[C]\), an effective weighted cycle of degree \(ab-4m\). Retain the residual components not contained in the distinguished quadric \(Q\), with their original multiplicities, and let their total degree be \(d\le ab-4m\).

Let \(T_0,T_\infty\) be the sums of longitudinal orders at the two endpoints over exactly the residual branches whose two directions in the previous comparison graph are different, weighted by their cycle multiplicities. The joint degree budget is

$$
 3T_0+T_\infty\le d,\qquad T_0+3T_\infty\le d.
$$

In particular \(2(T_0+T_\infty)\le d\). There are more informative identities retaining the separate degrees of the residual projections, the contact surplus on each axis, and the higher contact with the quartic. All apply in arbitrary degrees and multiplicities without smooth-carrier assumptions, even when the axes themselves are components of the intersection.

The actual two equations determine a single projected intersection divisor on the base of the joining-line bundle. Its exceptional components along the two sections give the exact remaining projection degrees of the residual cycle. We give the budget in terms of those actual components, not the two independently chosen plane-pencil presentations. These are cycle/contact constraints, not a proof that off-diagonal attachments occur or that the residual cycle is nonzero.

## 1. Established inputs and scope

Use the previous note *STCI-joint-base-points-and-endpoint-contraction.md*, especially its local equation \(j(r-h)=u^3h\) and the off-diagonal comparison of leading directions. The project already has the valuative residual contact cycle and degree bound in [residual_contact_cycles.md, §§3–4](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/residual_contact_cycles.md), the joining-line bundle, full inverse-image cycles when centers are not components, and complementary projections in [transverse_chow_product_models.md, §4](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/transverse_chow_product_models.md), and the actual-cycle strict-transform formula for the blowup of a curve in [blowup_residual_geometry.md, §4](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/blowup_residual_geometry.md).

The general theory used here is the local intersection formula after blowing up a smooth point of a regular surface (applied at the generic point of an axis), the Cartier intersection/associativity formula ([Stacks 0B01](https://stacks.math.columbia.edu/tag/0B01), [02QG](https://stacks.math.columbia.edu/tag/02QG)), and the projective-bundle intersection formula ([Stacks 02TZ](https://stacks.math.columbia.edu/tag/02TZ)); see also Fulton, *Intersection Theory*, Chapter 9. The new combination here is with the order-three off-diagonal endpoint condition and its surplus on the transformed quadric. No literature priority is claimed. We work with actual intersection cycles, not scheme-theoretic attachment lengths, which need not equal their valuative contact sums.

## 2. Geometric coordinates and the two degrees

Write \(C=[s^4:s^3t:st^3:t^4]\), \(A=V(x_2,x_3)\), \(B=V(x_0,x_1)\), and \(Q=V(q)\), \(q=x_0x_3-x_1x_2\). Both axes lie in \(Q\). Blow them up simultaneously,

$$
 \pi:X=\operatorname{Bl}_{A\sqcup B}\mathbf P^3\longrightarrow\mathbf P^3.
$$

There is a projective line bundle \(p:X\to S=\mathbf P^1_u\times\mathbf P^1_v\). It is the bundle of joining lines of the two axes, with coordinates \(u=x_1/x_0,\ v=x_3/x_2\). Write \(E_A,E_B\) for the exceptional sections, \(H\) for the hyperplane pullback, and \(L_u,L_v\) for the two pullback fiber divisors of the base. Then

$$
 H=L_u+E_B=L_v+E_A,\qquad
 \widetilde Q=p^{-1}(\Delta)\sim L_u+L_v.
$$

The first equalities follow from the two plane pencils with their fixed axes removed. The last follows because on the joining-line bundle \(q\) factors into the two endpoint factors and the determinant of the two base points; in particular, \(\widetilde Q\) is the inverse image of the diagonal \(\Delta\). The lift \(\widetilde C\) maps isomorphically to \(\Delta\), and \(E_A\cdot\widetilde C=E_B\cdot\widetilde C=3\).

Let \(R^\circ\) be the subcycle of \(R\) of components not lying in \(Q\), and \(d=H\cdot\widetilde R^\circ=\deg R^\circ\). Define

$$
 d_u=L_u\cdot\widetilde R^\circ,\quad d_v=L_v\cdot\widetilde R^\circ,
 \qquad b_A=E_A\cdot\widetilde R^\circ,\quad b_B=E_B\cdot\widetilde R^\circ.
$$

All four are nonnegative; \(d_u,d_v\) are the degrees on the normalized residual branches of the two maps to the parameter lines, with cycle weights, with degree zero for a constant map. The other two are precisely the sums of the valuations of the axis ideals at all residual contacts. There are exact identities

$$
 \boxed{d=d_u+b_B=d_v+b_A},\qquad
 \widetilde Q\cdot\widetilde R^\circ=d_u+d_v.
 \tag{1}
$$

They apply even if a coordinate hyperplane contains an entire residual component; no improper intersection with that hyperplane is being used.

## 3. The local surplus has a global meaning

Near \(p_0\), put \(u=x_1/x_0,\ j=x_2/x_0-u^3,\ k=(x_0x_3-x_1x_2)/x_0^2\). The C-center and A-center in the relative plane have vectors \((j,k)\) and \((j+u^3,k)\). On a normalized residual branch through \(p_0\) write

$$
 \ell=\operatorname{ord}u,\quad
 c=\operatorname{ord}(j,k),\quad
 b=\operatorname{ord}(j+u^3,k).
$$

We count a branch only if its two leading projective directions differ. If \(u\) is identically zero on a branch not contained in the center, the directions coincide; hence every counted branch has finite positive \(\ell\).

The preceding note showed \(\min(c,b)=3\ell\). There is a stronger identity:

$$
 \boxed{\operatorname{ord}k=c+b-3\ell.}\tag{2}
$$

Indeed the vectors differ by a horizontal vector. If their orders are equal and the directions differ, their common second coordinate must have that order; otherwise both directions are horizontal. If their orders differ, the lower-order vector is horizontal, and the higher-order vector must be nonhorizontal, since the directions differ. The second coordinate thus has the larger order. In both situations \(\operatorname{ord}k=\max(c,b)\). This argument uses the two projective directions, so it includes infinite affine slopes without further cases.

A branch contained in \(Q\) has \(k=0\) and both directions horizontal when neither center contains it. Thus no such residual branch is counted. Axis components themselves do not have both directions defined and are not counted either.

The pullback of \(Q\) is \(\widetilde Q+E_A+E_B\). At \(p_0\) the second exceptional divisor is absent; therefore, on a counted branch,

$$
 e=b-3\ell\ge0,\quad s=c-3\ell\ge0,\quad es=0,
 \qquad
 \boxed{\operatorname{ord}\widetilde Q=s.}\tag{3}
$$

If the lift does not meet the strict quadric, the last order is zero. If it does meet \(\widetilde Q\), then it meets \(\widetilde C\) at the lifted endpoint and its contact with the strict quartic equals \(s\). To see the latter, on the \(h=k/(j+u^3)\) chart \(\widetilde C=(j,h)\). Positive \(s\) implies \(b=3\ell\), \(k\) has order \(c\), and \(h\) has order \(c-3\ell=s\); \(j\) has order at least \(c\). The remaining case \(s=0\) has \(h\ne0\) in the projective direction, so the lift misses \(\widetilde C\). Analogously the axis surplus \(e\) is the contact with the strict quadric on the C-center blowup (there the defining direction is the exceptional ratio \(r\)).

At \(p_\infty\) exchange \(x_0,x_1,x_2,x_3\) with \(x_3,x_2,x_1,x_0\). The same identities hold with \(\ell=\operatorname{ord}(x_2/x_3)\) and \(B\) in place of \(A\).

Thus an off-diagonal branch pays the fixed contact \(3\ell\) to each center; it can have a positive surplus on one side or the other, but not both. Its surplus on the quartic side is exactly its contact with the strict diagonal divisor in the axis-resolution model.

## 4. The joint contact budget

Let \(T_0,T_\infty\) denote the sums of \(\ell\) at counted branches over the respective endpoints, weighting every branch by its residual component's generic multiplicity. Similarly denote the sums of \(e\) by \(U_0,U_\infty\), and of \(s\) by \(V_0,V_\infty\). All are nonnegative.

The divisor \(u=0\) on the parameter line contains every counted branch over \(p_0\) with multiplicity \(\ell\); the divisor \(v=\infty\) contains every counted branch over \(p_\infty\) with multiplicity \(\ell\). For a constant map no counted branch can occur at that endpoint. Using (1) and (3),

$$
 \begin{aligned}
 T_0&\le d_u,&T_\infty&\le d_v,\\
 3T_0+U_0&\le b_A=d-d_v,&3T_\infty+U_\infty&\le b_B=d-d_u,\\
 V_0+V_\infty&\le d_u+d_v.
 \end{aligned}\tag{4}
$$

The third line follows by intersecting the strict quadric, which contains none of \(\widetilde R^\circ\). Everything counted is an actual order on a normalized residual branch.

The exact decomposition with nonnegative slack is

$$
 \begin{aligned}
 d&=3T_0+U_0+T_\infty+(b_A-3T_0-U_0)+(d_v-T_\infty),\\
 d&=T_0+3T_\infty+U_\infty+(d_u-T_0)+(b_B-3T_\infty-U_\infty).
 \end{aligned}\tag{5}
$$

The two slacks in each row record other axis contacts and the unused projection degree. In particular,

$$
 \boxed{3T_0+T_\infty+U_0\le d,\quad
 T_0+3T_\infty+U_\infty\le d\le ab-4m.}\tag{6}
$$

There is also the symmetric version, retaining both surpluses:

$$
 3(T_0+T_\infty)+(U_0+U_\infty)
 +\max\{T_0+T_\infty,V_0+V_\infty\}\le2d.
 \tag{7}
$$

For (7), sum the axis bounds and use (1); the remaining \(d_u+d_v\) dominates both terms in the maximum. We recover \(T_0+T_\infty\le d/2\). If attachments occur at both ends then \(d\ge4\); a single counted branch costs at least three residual degrees. These bounds concern the off-quadric cycle, not just the residual degree as a whole. The attachment need not be off-diagonal in the *base* \(S\): when \(h=0\) the off-diagonal comparison point lies over the marked point of \(\Delta\).

## 5. What the same homogeneous equations specify

The preceding geometric bounds apply to any effective residual cycle. To express their capacities in terms of one actual pair, keep the strict intersection on \(X\).

Let \(F,G\) have degrees \(a,b\), with generic axis orders \(r_A,r_B\) and \(s_A,s_B\), respectively. Their strict transforms have divisor classes

$$
 D_F=aH-r_AE_A-r_BE_B,\qquad
 D_G=bH-s_AE_A-s_BE_B.
$$

Their intersection is proper: a common component of dimension two would be a common surface downstairs, since neither strict transform contains an exceptional surface. The actual cycle decomposes as

$$
 [D_F\cap D_G]=m[\widetilde C]+\widetilde R^\circ+
 \widetilde R_Q+\Xi_A+\Xi_B.
 \tag{8}
$$

Here \(\widetilde R_Q\) is the strict transform of the residual cycle contained in \(Q\) excluding \(A,B\); \(\Xi_A,\Xi_B\) are all curve components of the strict intersection lying in the exceptional sections, with their multiplicities. Let \(\mu_A,\mu_B\) be the coefficients of the original residual axes, and write

$$
 \begin{array}{c|cc}
 &L_u&L_v\\\hline
 \Xi_A&\beta_A&\alpha_A\\
 \Xi_B&\alpha_B&\beta_B
 \end{array}
$$

for their nonnegative projection degrees. Since \(H=L_u\) on \(E_A\) and \(H=L_v\) on \(E_B\), the \(\beta\)'s are the degrees of these cycles over the original axes. The local blowup intersection formula at the generic points of those axes gives

$$
 \beta_A=\mu_A-r_As_A,\qquad \beta_B=\mu_B-r_Bs_B.
 \tag{9}
$$

For clarity, the formula applies to the two germs in the regular local surface at the generic point of the line. Blowing up its closed point removes the product of the two orders from the intersection multiplicity; all remaining intersections on its exceptional \(\mathbf P^1\), weighted by residue degrees, are precisely the components of \(\Xi\) dominating the line. If one or both orders vanish, the equality holds with zero generic axis intersection. Thus it does not require the axes to be absent from the original pair.

Set \(z=L_u\cdot\widetilde R_Q=L_v\cdot\widetilde R_Q\), as both projections agree over \(\Delta\). Expand the strict divisor classes using \(L_u^2=L_v^2=0\), \(H^3=H^2L_u=H^2L_v=HL_uL_v=1\). Equivalently expand the classes as \((a-r_A-r_B)H+r_B L_u+r_A L_v\) and its analogue for \(G\). This yields

$$
 \begin{split}
 N_u&=L_uD_FD_G=(a-r_B)(b-s_B)-r_As_A,\\
 N_v&=L_vD_FD_G=(a-r_A)(b-s_A)-r_Bs_B.
 \end{split}
$$

The actual degrees available to the off-quadric residual cycle are therefore

$$
 \boxed{\begin{aligned}
 d_u&=N_u-m-z-\beta_A-\alpha_B,\\
 d_v&=N_v-m-z-\alpha_A-\beta_B.
 \end{aligned}}\tag{10}
$$

The residual degree itself is

$$
 d=ab-4m-\mu_A-\mu_B-H\cdot\widetilde R_Q.
$$

These identities are valid uniformly for the proper strict intersection. In particular each attachment bound in (4) uses the *same* two equations, via the same pair of \(\Xi\)'s; the capacities are not adjustable independently for the two endpoint pencil models.

There is a useful second form of the axis identities. Let \(b_{A,Q}=E_A\cdot\widetilde R_Q\) and analogously \(b_{B,Q}\). Use \(E_A=H-L_v\), \(E_B=H-L_u\), their disjointness, and \(E_A\cdot\widetilde C=E_B\cdot\widetilde C=3\). Then

$$
 \begin{aligned}
 b_A+b_{A,Q}+3m+\beta_A-\alpha_A
 &=a s_A+b r_A-2r_As_A,\\
 b_B+b_{B,Q}+3m+\beta_B-\alpha_B
 &=a s_B+b r_B-2r_Bs_B.
 \end{aligned}\tag{11}
$$

These equations exhibit the marked contribution \(3m\) separately from all residual axis contacts. They also explain why the full inverse-image geometry may have large exceptional multiplicity even when there is no residual curve.

### The common projected divisor and actual equation data

Push (8) to \(S\). Both exceptional sections map isomorphically to \(S\), and the proper pushforward of a joining-line fiber to a point is zero as a one-cycle. The single effective projected divisor has decomposition

$$
 p_*[D_F\cap D_G]=(m+z)\Delta+
 p_*\widetilde R^\circ+p_*\Xi_A+p_*\Xi_B.
 \tag{12}
$$

The off-quadric term contains no diagonal component. For positive relative degrees of the two strict equations, this same divisor is the fiberwise binary resultant divisor: over the generic point of a curve of \(S\), the determinant resultant has valuation the length of the proper intersection over that DVR. The identity of cycles (12) requires no positive-relative-degree convention for a resultant and includes all fiber-degree-zero cases.

The exceptional terms are not simply the gcd divisors of the two leading axis forms. For example on \(E_A\simeq S\) the restrictions are sections of \(\mathcal O(a-r_A,r_A)\) and \(\mathcal O(b-s_A,s_A)\). Their common divisorial factor gives a lower bound coefficient by coefficient for \(\Xi_A\): at a generic point of a common curve, write the local regular surface parameters \(e,t\) with \(e=0\) defining \(E_A\). The length of the two-generator quotient is at least the length after setting \(e=0\), which is the minimum of the two \(t\)-orders. Equality depends on higher normal coefficients. Equivalently, the discrepancy is the sum of the lengths of the higher \(e\)-adic layers. The same holds on \(E_B\).

This identifies which actual equation information the budget requires. The projected divisor and its exceptional contributions can be obtained from the actual relative pencil on the joining-line bundle; the special base-point cycle or the leading axis coefficients alone cannot specify them.

## 6. A local check of the fixed attachment contribution

When neither axis is a component of \(V(F,G)\), the exceptional cycles over that axis are fibers over points. For a generic plane through \(A\), this plane intersects \(V(F,G)\) properly; its local intersection length at \(p\in A\) is

$$
 3m\,\mathbf1_{\{p=p_0\}}+\sum_{\Gamma\mapsto p}\mathrm{mult}(\Gamma)\operatorname{ord}_\Gamma I_A.
$$

Here a generic plane avoids all nonconstant direction limits on the normalized branches, and the cycle intersection formula computes the length. In the blowup it is the multiplicity of the corresponding exceptional fiber of the full pullback intersection, since the strict curves avoid that point of the fiber in a generic plane. If one equation contains \(A\) to order \(r_A>0\) but the other does not, taking strict transforms subtracts \(r_A\operatorname{ord}_p(G|_A)\), by the additivity of intersection with the fixed line in that plane. The formula is symmetric if the roles are reversed. For a common axis component the plane cut downstairs is not proper; use (8)–(11), not this pointwise length argument.

## 7. Remaining question

The local collision forces the charges in (4); the intersection geometry of a single pair supplies the actual capacities (10). In particular there is no way to charge the same residual degree independently at both endpoints. The axis and quartic surpluses distinguish which information survives each contraction.

This does not show that off-diagonal branches must occur, nor that all residual curves attach at the endpoints. A scheme supported solely on \(C\) has no such residual branches, so the inequalities alone cannot rule it out. The remaining substantive question is whether the *full* relative base ideal of the two homogeneous equations imposes an unavoidable positive excess in (11), or a necessary projected residual component after the exceptional cycles and diagonal have been removed in (12). That would yield a lower bound on residual degree rather than merely an upper bound on the attachments it can support. The present result retains the actual capacities for that comparison; it does not identify a cycle contact with a conductor or a nonreduced attachment length.
