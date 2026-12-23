# Marked pole restrictions and simultaneous common-quadric graph lifts

Use the [signed cut and two-slice comparison](common_quadric_higher_cancellation.md)
for the entire setup and equations (1)–(8): a generically proper formal arc
through the fixed smooth quartic \(C\sim(1,3)\) on \(Q\), over an algebraically
closed field of characteristic zero, with coprime homogeneous cofactors
\(A,B\) and nonzero restrictions \(h\alpha',h\beta'\). Write
\(Y=V(A,B)\), \(Z'=V_Q(\alpha',\beta')\), \(d=a+b-2\), \(ab=4m\),
\(w=s_Cc\), \(P\) for the pole divisor of \(w/h\), \(n\) for the first
nonzero separation order, \(N=n-1\) and \(J_0=\lfloor N/2\rfloor\).
In the total intersection the determinant is
\(\mathcal D=B(F-QA)/t-A(G-QB)/t\). The notation \(X_0\) refers to
the parameter-saturated special scheme, not the naive initial equations.
The statements below retain actual section and jet information beyond
the cycle; the numbering continues from the companion.

## Full poles: pointwise restriction beyond a bidegree count

Suppose \(P=h\) and \([X_0]=m[C]\). Then \(C\) is absent from
\(h\); (3) gives \([Y]=N[h]\), \((Nh_1,Nh_2)=(m-d,3m-d)\).
The regular section \(E=h^N\kappa_n\) has divisor \(mC\) and
equals \(\lambda  s_C^m\) for \(\lambda \ne0\). Choose homogeneous
\(U,V'\) with \(Q^N=BU-AV'\) and write
\((U,V')|_Q=(\alpha',\beta')u_0\). The independent class
\(u_0\bmod h\) has twist \(h+(2N-a-b+4)H\).
At generic points of \(h\) the horizontal is absent.
The identity \(E q^N=(-w)^N\mathcal D\) holds there by the
generic graph computation; both sides are killed by \((q,t)\).
Set \(t=0\), divide by \(q\), and use the annihilator isomorphism
above. This gives \(u_0E=(-1)^Nw^n\) on \(h\), including its
nonreduced structure, by purity. In particular \(u_0\) is a
nonzerodivisor on \(h\).

The zero-cycle of \(u_0|_h\) equals \([Z']\). At a point, choose a
general parameter along the cofactor curve and complete so that its
local algebra \(M'\) is finite free over a DVR. Multiplication
\(T=Q\) on \(M'\) has all generic blocks of size \(N\) by equalities
in \(y\le Nk\) and \(Q^N=0\).
Consequently
\[
  \ell(\ker T/T^{N-1}M')=\ell((M'/TM')_{\rm tors}).
\]
In bases adapted to saturated kernels of powers, both lengths are
the sum of determinant valuations of the consecutive maps between
successive quotients (both zero when \(N=1\)). The left module
identifies locally with \(\mathcal O_h/(u_0)\) by the annihilator
isomorphism; the right length is that of \(Z'\), since
\(\mathcal O_Q/(h\alpha',h\beta')\twoheadrightarrow\mathcal O_h\)
has finite-length kernel locally isomorphic to \(\mathcal O_{Z'}\).
Taking zero-cycles in \(u_0E=(-1)^Nw^n\) proves
\[
          [Z']+(m-n)[C\cdot h]=n[\operatorname{div}(c)\cdot h].    \tag{9}
\]
This is equality at individual points, not equality of finite schemes.
When \(h=4D\) in the unresolved \((6,8)\) case, it also follows
from the section identity that \(c^7=\lambda  u_0s_C^5\) on \(4D\); hence
\(c|_D\) is proportional to \(s_C|_D\), both nonzero degree-one
sections. In degrees \((8,30)\), \(m=60,d=36\), a smooth integral
\(h\sim(1,6)\) transverse to \(C\) passes the class test with
\(N=24\). But at each of its nine distinct \(C\)-marks,
(9) requires \(25\operatorname{ord}(c|_h)\ge35\), hence at
least 18 zeros, while \(c\sim(2,5)\) has degree 17 on \(h\).
This excludes this specified gcd stratum, not a cofactor existence
assertion. For partial poles, if \(C\) is absent from \(h\) and the special cycle is the singleton, the same section identity holds on \(h\) with \(E=h^N\kappa_n\) of divisor \(mC+Nh-[Y]\). Cancelling zero divisors on \(h\) to get (9) is unjustified.

## A forced early pole, and simultaneous interpolation

For nonzero motion write the reduced fraction \(\delta=W/P\),
\(h=RP\), with \(P,W\) sharing no components; \(R\) may share
components with \(P\) unless specified. Suppose \(n\ge3\).
Let \(D\) be a smooth unbalanced integral component of \(R\) of
multiplicity one, disjoint from the remaining \(R-D\) and not a
component of \(P\). Assume \(W\ne0\) at every point of \(D\cap P\),
and that either one residual cofactor restriction is nowhere zero on
\(D\), or they have no simultaneous zero there and \(y\ge2\).
Then the second coefficient of the common \(t\)-graph has a pole
along \(D\). In particular if it disappears, \(y=J_0\) by (6).

Indeed locally write \(R=xR_0\) with \(D=(x=0)\) on \(Q\), and
\(A=xR_0P\alpha'+qA_1+O(q^2)\),
\(F_1=xR_0W\alpha'+qU+O(q^2)\).
Substitute \(q=-tW/P+t^2\phi_2+\cdots\) into \(F\).
If \(\phi_2\) is regular generically along \(D\), clearing
denominators and restricting yields
\[
       W^2A_1-PWU+P^2F_2|_Q=0\quad\text{on }D.                   \tag{10}
\]
The coefficients here are regular sections in local frames, so
\(P|_D\mid A_1|_D\) at all crossings by the avoidance hypothesis.
Likewise for the other row. The normalized conormal lift
\(dx+(A_1/(R_0P\alpha'))dq\) is consequently regular wherever
\(\alpha'\ne0\), even at the crossings. If both rows are needed,
their conormals are proportional generically by \(y\ge2\)
(independent linear terms give a reduced intersection), and hence
the normalized lifts agree. These give a global splitting of the
conormal sequence for \(D\subset Q\subset\mathbf P^3\).

Such a splitting lifts \(D\) to a Cartier divisor on \(2Q\):
choose local equations inducing the split conormal lifts; on overlaps
after unit adjustment their differences are \(qf\) with \(f|_D=0\),
absorbed by another unit modulo \(q^2\). But logarithmic
differentials of transition functions of any line bundle on \(2Q\)
put its restricted first Chern class in the image of
\(H^1(\Omega_{\mathbf P^3}|_Q)\to H^1(\Omega_Q)\), because
\(\Omega_{2Q}|_Q=\Omega_{\mathbf P^3}|_Q\).
The restricted Euler sequence gives only the hyperplane line in the
image; the two ruling classes are independent in characteristic zero.
The unbalanced \(D\) contradicts this. For line rulings the simpler
argument is \(\operatorname{Hom}(\mathcal O(2),\mathcal O(1)^2)=0\).
Compare [Nasu, Proposition 2.6 and Theorem
3.3](https://arxiv.org/pdf/1601.07301), which concern polar sections
and obstruction cocycles in curve deformations, with additional
cohomology-injectivity, disjoint-boundary and lifting hypotheses.
Here it is a simultaneous equation condition; that theorem is not
assumed to apply directly.

If \(C\) is absent from \(h\), \(R\) is reduced with pairwise
disjoint smooth unbalanced components satisfying these hypotheses,
and \(R,P\) share no components, a singleton forces
\([Y]=NP+J_0R\). If \(h_2\le h_1\) this is impossible:
the second degree is at most \(Nh_2\), the first at least \(J_0h_1\),
and \(N\le3J_0\) for \(N\ge2\), whereas \([Y]\) requires
second degree minus three times first equal to \(2d>0\).

**Grid sharpening.** Take \(A|_Q=RP\) a grid of \(l=a-2\)
distinct lines of each ruling, \(R\sim(l,0)\), \(P\sim(0,l)\)
with full pole multiplicities. If any singleton is possible,
\(3m-d=Nl\). Call a line of \(R\) exceptional if \(\phi_2\) is
regular there. With \(J_0=\lfloor N/2\rfloor\), nonexceptional
lines contribute \(J_0\), exceptional lines at least one by (6).
Thus the number of exceptional lines is at least
\[
        T=\left\lceil\frac{lJ_0-(m-d)}{J_0-1}\right\rceil.
\]
Here \(N\ge6\), \(l\ge3\), \(b\ge a\), and \(T\ge3\):
otherwise \(m-d\ge(l-2)J_0+2\), but
\(N=(3l+2)b/(4l)-1<b, d=l+b\) give
\[
 6\left((l-2)J_0+2-\frac{Nl-2d}{3}\right)
 \ge(l-6)N+l+18+4b>0,
\]
contradicting \(3(m-d)=Nl-2d\). At any crossing on an exceptional
line where \(W\ne0\), (10) forces \(A_1=0\); the tangential
derivatives vanish at grid crossings, so this is a singular point
of \(V(A)\). On each pole fiber \(W\) has degree two and is not
identically zero by reduction of the fraction. Thus each pole line
contains at least \(T-2\) singular grid points, at least
\(l(T-2)\) total. Smoothness at the grid excludes singleton limits;
if \(T>l\) the numerical condition itself excludes them. For
\((a,b)=(8,24)\), \(l=6,m=48,d=30,N=19,J_0=9,T=5\),
at least three singular crossings per pole line are required.

**Fixed-jet compatibility.** For a prescribed common graph through
order \(j\), let \(V_j\) be its closure from the generic point of
\(Q\) modulo \(t^{j+1}\). The necessary and sufficient degree-row
test is precisely
\[
 -QA|_{V_j}\in\operatorname{im}\left(
 \bigoplus_{i=1}^j t^iH^0(\mathbf P^3,\mathcal I_C(a))
 \to H^0(V_j,\mathcal O_{V_j}(a))\right),
\]
with the analogous test for \(QB,b\) on the *same* \(V_j\).
This determines prescribed contact, not its next separation or
singleton realization. If \(C\) is absent from \(h\), write
\(W=s_Cc_0\). With lower \((Q,t)\)-terms fixed, an order \(j\)
row change is \(\sum_{i=0}^{j-1}t^{j-i}Q^iU_i\),
\(U_0|_Q=s_Cf\). Substitution and multiplication by
\(P^{j-1}/s_C\) give exactly the numerator system
\[
       P^{j-1}f+\sum_{i=1}^{j-1}(-1)^i P^{j-1-i}
                          s_C^{i-1}c_0^i U_i|_Q,                  \tag{11}
\]
with unrestricted coefficient sections of \(aH-C\) and
\((a-2i)H\), respectively. For common graph change
\(\Delta \phi_j\) its two right-hand sides are
\(-h\alpha'P^{j-1}\Delta \phi_j/s_C\) and the \(\beta'\)-analogue.
The cokernel of global images inside locally representable
regular numerators is
\[
             \bigoplus_{i=1}^{j-1}
                    H^1(Q,\mathcal O_Q((a-2i)H-P)).              \tag{12}
\]
The consecutive syzygies, up to signs, have coefficient pairs
\((c_0,P)\) and then \((W,P)\); they freely generate the kernel
sheaf by peeling the last term modulo \(P\) (both \(W,c_0\)
are nonzerodivisors on \(P\)). Their twists are the displayed
ones; the source bundles have vanishing \(H^1\), proving
(12) by the cohomology sequence. A summand is nonzero exactly
when one entry of its twist is at least zero, the other at most
\(-2\). This does not itself decide whether any required graph
fails the more flexible tests allowing earlier lifts.

For a genuine local/global obstruction use the grid \(l\ge2\),
\(A|_Q=RP, W=s_Cc_0\) avoiding crossings, \(F^*=QA+tF_1^*\)
with \(F_1^*|_Q=RW\), and \(G^*=L_*F^*+Q^n\),
\(B=L_*A+Q^{n-1}\) with \(n\ge4,2n\ge a\). Cofactors are
coprime and the second graph coefficient has a simple pole on
every \(R\)-line by the proved early-pole criterion; the pole has at
most order one by the second-order equation before clearing denominators,
since \(A|_Q=RP\) vanishes simply there.
Keep the first two graph coefficients, and prescribe
\(\Delta \phi_3=-s_CT/(RP^3)\) with \(T\sim(l+1,3l-1)\).
Select \(V_P\in H^0(P,\mathcal O_P(l-2,l-2))\) not extending
to \(Q\), e.g. a nonzero binary form on only one of the \(l\)
fibers: interpolation of degree \(l-2\) cannot do this.
It lifts to \(2P\) since \(H^1(P,\mathcal O_P(l-2,-2))=0\).
Prescribe \(T=s_Cc_0^2V_P\) on \(2P\) using that lift; a global
\(T\) exists by \(H^1\mathcal O_Q(l+1,l-1)=0\).
Locally lift \(V_P\) to \(2P\) as prescribed, then divide the
remainder by \(P^2\); (11) yields the local graph change and the
second row follows by \(G=L_*F+Q^n\).

Earlier global freedoms do not repair it. Equal first coefficient
implies \(\Delta F_1=QU'\), equal second gives
\(P\Delta  f_2=c_0U'|_Q\), so \(P\mid U'|_Q\). The only possible
pole along \(R\) from changing lower terms at third order is
\(\phi_2U'|_Q\). The prescribed change times \(RP\) is regular
there, forcing \(R\mid U'|_Q\); its degree makes it a scalar
multiple of \(RP\). Subtracting that multiple of \(tF^*\)
reduces to a third-order change (11). Modulo \(P\), this requires
a global \(V\sim(l-2,l-2)\) restricting to \(V_P\), impossible.
Even prescribing only the third principal parts on \(R\) forces
agreement of \(V,V_P\) on the grid via (11) modulo \(R\);
the \(l\) points on each fiber determine a degree-\((l-2)\)
form there, again impossible. This is an obstruction to a chosen
graph prescription, not a theorem that singleton-compatible
graphs cannot be prescribed.

## Scope and source

The quantified restrictions are on specified pole strata and a chosen
common graph jet. The example realizes local prescriptions but
obstructs their global simultaneous lift; it does not show that every
graph compatible with a singleton fails. Base-point and crossing
exceptions, shared or repeated factors, zero cofactor restrictions,
and the full higher resultant graph are not settled.

Source: the December 22, 2026 common-quadric higher-cancellation,
partial-pole and simultaneous-higher-pole notes listed in the companion
[proof](common_quadric_higher_cancellation.md). Arithmetic of the
specified grid and full-pole examples is checked by
[the replay](../../computations/verify_common_quadric_poles.py).

Fresh-context constructive and critical reviews independently reconstructed the full-pole zero-cycle identity, the early-pole conormal argument and the fixed-jet interpolation obstruction, including the earlier-jet freedoms in the example. Locally representable numerators mean global sections of the image sheaf, not all regular numerators.
