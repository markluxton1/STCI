# From branch conditions to marked planes

For the fixed quartic \(C=[s^4:s^3t:st^3:t^4]\) in characteristic
zero, the two [December investigations](../../investigations/proof-audit/dec24-independent-branches.md)
give complementary descriptions of one extension problem. An ordinary
neighborhood records all normal directions. The valuation conditions
on a surface select a quotient of that neighborhood. Which sections
of the quotient extend to the whole neighborhood?

## Recognition and the common factor

Write \(S=k[z,x,y,w]\), \(W_j=V(\mathcal I_C^{j+1})\), so \(j\)
is the order of the jet. For \(a\le b,\ 4m=ab\), set
\(\sigma=a+b-4\). The starting object in all three tests is a nonzero
\(\theta\in H^0(W_{m-1},\omega_{W_{m-1}}(-\sigma))\), up to scalar.
Its degree-\(l\) annihilators are the forms \(P\in S_l\) with \(P\theta=0\).

* The [binary apolar test](../../results/marked_apolar_realization.md)
  uses the central multiplication pairing of rank \(a\) and an upper
  bound \(m\) on the length of the cyclic quotient at the generic point.
  Nilpotence alone need not bound that length by \(m\) in two normal directions.
* The [homogeneous test](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/rank.tex)
  asks that the degree-\(b\) annihilator have dimension **exactly**
  \(\binom{b-a+3}{3}+1\).
* The [marked-plane construction](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/projection/hyperplane-potential.md)
  represents the same section by a function \(U\). Its annihilator
  consists of the \(P\) for which \(P(\partial_h)U=0\). A coprime pair
  of degrees \(a,b\) in that ideal suffices.

These tests recognize the same geometric points for sole support.
For example, to decide existence in **some** degrees one can raise both
equations to a common degree \(l\), changing the scheme. For two
independent degree-\(l\) annihilators, divide out their gcd \(P\) of
degree \(e\). The coprime remainders cut a complete intersection \(V\).
If \(P\theta\ne0\), its annihilator defines a pure curve in
\(V\cap W_{m-1}\), since the cyclic module embeds in a twisted
dualizing sheaf. By [closed-immersion duality](https://stacks.math.columbia.edu/tag/0AU3)
the section comes from this pure curve and so embeds after twisting in
\[
 H^0(V,\omega_V(4-2l+e))=H^0(V,\mathcal O_V(-e)).
\]
Here \(m=l^2/4\). If \(e>0\), the group vanishes by the Koszul
resolution. Thus \(P\) itself annihilates \(\theta\), giving at least
four degree-\(l\) annihilators. If \(e=0\), the class is a nonzero
constant, so \(V\subset W_{m-1}\) and the annihilator is its ideal,
of dimension two in degree \(l\). Conversely a supported CI lies in
that neighborhood by generic length and purity and contributes its
adjunction line. This explains why closed minors alone lose the
essential distinction. [Boundary examples](../../investigations/proof-audit/dec28-source-reconciliation/equations/STCI-kernel-graph-and-boundary.md)

## A common order on the space of planes

Write \(P=(\mathbf P^3)^\vee\). A plane with coefficients \(h\)
cuts out the binary quartic
\(q_h=h_0s^4+h_1s^3t+h_2st^3+h_3t^4\).
The cover \(Z\to P\) marks one root of \(q_h\). For a section of
\(\omega_{W_j}(-d)\), \(d\ge0\), the marked function \(U\) has weight
\(d\), sums to zero over the four roots and is regular wherever the
marked root is simple. At a general collision with local double cover
\(u^2=v\), the difference of the values on the two sheets has order
at least \(2(d-j)+1\) in \(u\). This allows poles for \(j>d\).
Differentiation is in the plane coefficients **with the root moving**.

The rank-three bundle in the
[compatible-jet proof](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/jets.tex)
has a direct meaning on this cover. Let \(p:\mathbf P^1\times P\to P\).
For \(s\ge0\) define
\[
 \mathcal A_s=\ker\big[p_*\mathcal O_{(s+1)Z}
       \xrightarrow{d_t}p_*(\Omega^1_{\mathbf P^1}|_{sZ})\big].
\]
Here \(t\) is a local parameter along the first factor.
Let \(V_k=H^0(\mathbf P^1,\mathcal O(k))\) and \(E_s\) be the kernel of
\(V_{4s+2}^*\otimes\mathcal O_P(-1)\to V_{4s}^*\otimes\mathcal O_P\)
whose transpose acts by \(g\mapsto qg'-s q'g\). Then
\[
                 \mathcal A_s/\mathcal O_P\simeq E_s(-s).       \tag{1}
\]
Indeed the divisor sequences for the two multiples of \(Z\) identify
the left side with the kernel on relative first cohomology of the
map on ideal terms. After removing \(q^{s+1}\) and \(q^s\), this
map is \(f\mapsto(qf'+(s+1)q'f)\,dt\). Its Serre adjoint by parts
is \(g\mapsto-qg'+s q'g\), with the indicated twists. The derivative
on the finite thickenings is onto even at a root of multiplicity \(e\),
by integration modulo \(t^{es}\) in a centered coordinate.
This proves (1) across the discriminant. The trace divided by four splits
constants, including at collisions. The inclusion of the order
into \(p_*\mathcal O_Z\) need not remain injective on a collision fiber.

In particular for \(s=d-j\ge0\), the regular functions with the stated
odd order and trace are \(H^0(P,E_s(j))\). At a simple double root
the order in the ramified factor is generated over the local base by
\(1,v^s u\), by integrating \((u^2-v)^s\). These height-one tests
suffice for the locally free order. For the multiplication maps below
we use the normalized residue correspondence of the marked-plane proof.
The bundle identification alone would give no such maps.

## The valuation quotient and its extension problem

Use the [positive branch weights of R-0200](../../results/branch_leading_coefficients.md#scope)
on an integral \(X=V(F_a)\) normal off \(C\) over an algebraically
closed field of characteristic zero. Include every branch and scale
so that \(b,D^\#\) are integral. Exclude the containing quadric
\(Q=V(zw-xy)\), on which \(C\) has unequal ruling degrees and no
mate. Put \(p_0=\operatorname{ord}_C F\),
\(e_i=v_{\Gamma_i}(\mathcal I_C)\). Then
\(p_0=\sum e_i f_i\) by cutting the generic transverse plane curve
with a general parameter and computing length on its normalization.
Restriction of \(F\) to \(Q\) gives \(a\ge3p_0\). Indeed powers
of the smooth curve ideal have pure quotient by their conormal
filtration, so generic vanishing holds everywhere, and the remaining
class on \(Q\) is \((a-p_0,a-3p_0)\) up to exchange.

For sufficiently large \(r\), let \(B_r\) be the valuation thickening of
R-0200. Set \(d=rb\) and \(j=\lceil\max_i rn_i/e_i\rceil\). Then
\[
 B_r\subset W_j,\qquad
 j\ge\frac{\sum_i rn_i f_i}{\sum_i e_i f_i}
   =\frac{ad}{4p_0}\ge\frac{3d}{4}.                              \tag{2}
\]
Containment follows by the valuations, already for \(\mathcal I_C^j\).
The extra order ensures the [sharp compatible-jet isomorphism](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/jets.tex)
\(S_d\simeq H^0(W_j,\mathcal O(d))\). That theorem concerns compatible
sections of the entire neighborhood. An individual symbol can fail
to extend, and \(H^1(W_j,\mathcal O(d))\) can still grow.

Put \(\mathcal K=\mathcal I_{B_r/W_j}\).
The dual of the missing-section space in R-0200 is therefore
\[
 \operatorname{coker}\big[
 H^0(W_j,\omega_{W_j}(-d))\longrightarrow
 \operatorname{Hom}_{W_j}(\mathcal K,\omega_{W_j}(-d))\big].       \tag{3}
\]
Indeed the original cokernel is the kernel of the map on \(H^1\)
from \(\mathcal K(d)\) to \(\mathcal O_{W_j}(d)\), so (3) follows
by curve duality.

A homogeneous presentation makes (3) concrete. Choose generators
\(g_\alpha\) of degrees \(l_\alpha\) for the quotient of the saturated
ideals \(I_{B_r}/I_{W_j}\) over \(S/I_{W_j}\). Assign to each a marked
function of weight \(d-l_\alpha\) in the allowed space for depth \(j\). Impose **all** its relations modulo
\(I_{W_j}\), acting by coefficient differentiation. Exact sheafification
of the presentation identifies the assignments with the Hom group in
(3). For negative weight \(-k\), \(k\ge1\), use the image of the
individual residue
\[
 \zeta\longmapsto (-1)^{k-1}(k-1)!\operatorname{res}_p(\zeta/H_h^k)
\]
where \(H_h\) is the moving plane equation and \(p\) its marked root.
The normalization follows from differentiation of the denominator
and equations (3)–(4) of the marked-plane proof. At nonnegative
weight those equations and uniqueness intertwine multiplication
with differentiation as well.

Quotient by the assignments \((g_\alpha(\partial_h)U)_\alpha\)
coming from **one** allowed weight-\(d\) function at depth \(j\). By R-0200 the dimension
left over has quadratic coefficient \(n^{\mathsf T}Ln/2\).
This compares the same prescribed branches in both investigations.
A direct proof of growth on marked planes would need assignments that survive
this quotient. Pole depth, dimensions of independent symbols and the
existence of a single differential annihilator do not supply them.
