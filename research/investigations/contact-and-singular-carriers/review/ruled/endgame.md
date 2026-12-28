# Two quartic scrolls and their normal directions

An independent end to the incidence proof for the fixed quartic. Work over an algebraically closed field of characteristic zero. The previous argument in the candidate note has already forced \(r=1\) for each family. The parameter curves are therefore copies of \(\mathbf P^1\), indexed by the common marked point \(U=[s^4:s^3t:st^3:t^4]\). Each ruling meets \(C\) just at its mark, the general ruling is nontangent, and each family has Plücker degree four. Suppose their swept surfaces meet just on \(C\). In particular the families have no common line. We derive a contradiction without using the general quartic-carrier exclusion.

## Direction coordinates

On either family the subline through the mark is \(A=\mathcal O(-4)\). The quotient of the tautological rank-two bundle by \(A\) has degree zero, hence is trivial. Choose a generator of this quotient for each family. Applying
\[
 sX_1-tX_0,\quad sX_3-tX_2,\quad s^2X_2-t^2X_1
\]
to local lifts gives homogeneous forms \(p_i,q_i,d_i\) of degrees \(1,1,2\) for \(i=1,2\). The forms have no common zero on a given family because the three functionals have kernel \(A\). On \(s=1\) choose the lift
\[
 W_i=(0,p_i,d_i+t^2p_i,q_i+t d_i+t^3p_i).
\]
The determinant for incidence of lines from the two families is a section of \(\mathcal O(4,4)\). Its support is exactly the diagonal. Any intersection between two lines is on \(C\), where each has only its mark. Thus the determinant is a nonzero scalar times \((s_1t_2-t_1s_2)^4\).

Set
\[
 A_i=s d_i-2t^2p_i,\qquad C_i=2s^2q_i-t d_i.
\]
On the affine chart,
\[
 W_i=p_i U'+(0,0,A_i,(C_i+3t A_i)/2).
\]
Reversing the ambient coordinates and interchanging \(s,t\) sends \((p_i,q_i,d_i)\) to \((-q_i,-p_i,-d_i)\) and exchanges \(A_i,C_i\). Their simultaneous zeros are exactly the tangencies.

## First and second contact

The linear coefficient of
\(\det(U(t),W_1(t),U(t+\delta),W_2(t+\delta))\)
vanishes. Hence the two normal pairs are proportional. Remove their homogeneous gcds and write
\[
 (A_i,C_i)=f_i(a,c),\qquad
 \deg a=\deg c=e,\qquad \deg f_i=3-e,
\]
where \(a,c\) are sections of \(\mathcal O(e)\) without common zeros. This includes a constant direction with one coordinate zero. The \(f_i\) have no common zero, as a shared tangency gives a shared line. The identities imply
\[
 s^3(q_1f_2-q_2f_1)=t^3(p_1f_2-p_2f_1).
\]
The right side is nonzero, since equality \(p_1f_2=p_2f_1\) would make the two general lines coincide. Therefore \(s^3\) divides a nonzero form of degree \(4-e\), giving \(e\le1\).

On \(s=1\) write \(N=(0,0,a,(c+3ta)/2)\), so \(W_i=p_i U'+f_iN\). The quadratic coefficient, doubled, gives
\[
 0=2f_1f_2\det(U,N,U',N')
     +(p_1f_2+p_2f_1)\det(U,N,U',U''),
 \qquad \det(U,N,U',U'')=3t(c-ta).
\]
At any zero of \(f_i\) on this chart, \(p_i\) is nonzero because \(W_i\) represents a line direction. The other \(f_j\) is nonzero as well. Hence the multiplicity of every zero of \(f_1f_2\) is bounded by that of \(t(c-ta)\). Reversal gives the other chart, so globally
\[
 f_1f_2\mid st(sc-ta).
\]
If \(sc-ta\) were zero identically, \(N\) would be a nonzero multiple of \(U''\) generically, making the first determinant nonzero by \(\det(U,U',U'',U''')=72t^2\). Thus \(6-2e\le e+3\). It follows that \(e=1\) and \(f_1f_2\) is proportional to \(st(sc-ta)\).

## Forced double tangency at zero

Exchange families so that \(f_1(1,0)=0\). Its ruling there is the endpoint tangent \(L_0\). The incidence of \(L_0\) with the second family is, up to scalar, the Plücker coordinate
\[
 U_2(W_2)_3-U_3(W_2)_2=t^3q_2(t)
\]
on \(s=1\), with ambient coordinate indices \(0,1,2,3\). This is a nonzero multiple of \(t^4\). Hence \(q_2(0)=0\), and \(C_2(0)=f_2(0)c(0)\) gives \(c(0)=0\). Therefore \(f_1\) is divisible by \(t^2\).

The first family now has \(W_1=p_1 U'+O(t^2)\) at zero with \(p_1\) a unit. In the ruling coordinate \(T=X_1/X_0\), the point \(U+(T-t)W_1/p_1\) is \((1,T,0,0)\) modulo \(t^2\). The second surface's defining form \(G\) of degree \(b>0\) restricts on every first ruling to a power with sole root \(T=t\), and on \(L_0\) to a nonzero multiple of \(T^b\). Thus for a unit \(u\),
\[
 u(T-t)^b\equiv G(1,T,0,0)=\lambda T^b \pmod{t^2},\qquad \lambda\ne0.
\]
The coefficient of \(T^{b-1}\) is impossible in characteristic zero.

## Scope

This is an alternative final step for the degree-four case. The accepted quartic-carrier theorem is stronger and shorter to invoke. The argument above exhibits the obstruction directly on the two ruling families. It requires the actual common support and the special endpoint behavior of the fixed embedding. The degree-four hypothesis here is a consequence of the moving Plücker estimate for two ruled carriers. The proof gives no exclusion of one ruled carrier with an arbitrary mate of higher degree.
