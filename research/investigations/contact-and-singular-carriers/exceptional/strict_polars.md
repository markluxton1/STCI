# Branch multiplicities outside the quartic on a strict carrier

Provisional proof, 24 December 2026. Use the hypotheses and notation
of [strict adjunction](strict_adjunction.md) throughout, including
characteristic zero and integrality of the full exceptional cut.
The estimates here use the smaller equation \(F\) and its actual
mate \(G\), both of normal order \(e\). The first estimate uses the
strict equation \(G'\) of the mate. The global estimate uses the
pullback of the original equation \(G\).

## 1. Statements

For each irreducible curve \(J\) of \(\operatorname{Sing}(S)\) use
\(\alpha_J=2\delta_J\) from (10) of strict adjunction. Use the same
general transverse section to define
\(\beta_J\) as multiplicity minus the number of geometric branches,
or \(\sum_i(m_i-1)\) over those branches of multiplicity \(m_i\). Define
\[
 \rho=\sum_J\beta_J HJ .
\]
Thus \(\rho\) counts only curves mapping to curves outside \(C\)
on the original degree-\(a\) surface. Vertical singular fibers may
enter the first estimate but have degree zero in \(\rho\).

For \(y\in\bar D\) write \(m_y\) for the multiplicity of the branch
of \(D\) as a curve on the smooth exceptional product, and \(j_y\)
for the ramification index over the base \(C\). Write
\[
 \mu_p=\sum_{y\mapsto p}(m_y-1)\quad(p\in D),\qquad
 \mu_x=\sum_{y\mapsto x}(m_y-1),\quad
 R_x=\sum_{y\mapsto x}(j_y-1)\quad(x\in C).
\]
Here \(m_y\le j_y\) because a base coordinate on \(E\) is one
of a regular pair of parameters. Put
\(\mu=\sum_x\mu_x\), \(\delta=p_D-\gamma\), and
\(h_x=\operatorname{ord}_x P\). These \(R_x\) are ramification
numbers on the curve. The divisor \(R\) on \(Y\) still denotes the
exceptional part of the numerical pullback of \(\Gamma\).

With \(k_p,l_{J,p}\) as in strict adjunction, one has
\[
 \boxed{\sum_J(\alpha_J+\beta_J)l_{J,p}
     \ \le\ n\big(2\delta_p(D)+\mu_p\big)+(n-1)k_p.}           \tag{1}
\]
Globally one has
\[
 \boxed{2g\ \ge\ A_0+\rho-\frac a{4e}
   \left[2\delta+\mu+
   \sum_{x:\ h_x>0}\min\left\{R_x-\mu_x,\frac{2e h_x}{n+e}\right\}
   \right].}                                                 \tag{2}
\]
In particular
\[
 2g\ge 2+\frac a2-4e+\rho.                                   \tag{3}
\]
If \(D\) is smooth and the normalized map to the base is unramified
over all roots of \(P\), (2) gives \(2g\ge A_0+\rho\). For any
smooth \(D\) it gives at least \(2g\ge A_0+\rho-2ec/b\).

## 2. Local forms and strict orders

On the normal surface \(X\) let \(M\) be the effective divisor of
the two-row minors of the differential of the map \(X\to U\) on
the smooth locus of \(X\). Its pushforward coefficient along \(J\)
is \(\beta_J\). Indeed at a general geometric point of \(J\) choose
a local coordinate varying along \(J\), and two transverse
coordinates. Over it each normalized branch uses the same first
coordinate, since the map on the branch curves is generically
étale in characteristic zero. In a transverse uniformizer the
minimal order of the two transverse functions is the branch
multiplicity, so the minimal order of their derivatives is that
multiplicity minus one. This proves the assertion after summing
the branches, including the residue field degrees. The same local
argument and its relation to the conductor appear in
[normalized contacts, §3](../carriers/normalized_contacts.md#3-the-stationary-branches-and-the-residual-polar).

Near \(p\in D\) take an ambient regular function \(z\) whose
restriction to \(E\) is a general linear combination of local
parameters. Then \(\operatorname{ord}_y dz=m_y-1\) over \(p\)
simultaneously for all branches, by the finite number of forbidden
leading-coefficient cancellations and characteristic zero. On \(X\)
consider
\[
 \Psi'=dz\wedge\frac{dG'}{G'},\qquad
 W'=\operatorname{div}_X\Psi'+\Gamma .
\]
Here \(G'\) is in a local frame. Away from \(\Gamma\) its
denominator is a unit. At \(\Gamma\) the form has a simple pole
with residue \(\pm n\,dz\) by \(n\Gamma=\operatorname{div}_X(G')\).
In particular \(W'\ge M\), with neither containing \(\Gamma\).

Compute the orders of this residue on the normalized curve from
\(Y\), exactly as in (9) of strict adjunction. The divisor on \(Y\)
after removing the simple pole is
\(\pi^*W'-R+K_{\rm rel}\). The normalized dualizing generator
of \(\Gamma'\) has the negative of its conductor exponent as order.
Consequently
\[
 (W'\Gamma)_p
   =\mu_p+2\delta'_p+(R\Gamma')_p+K_Y R_p .                   \tag{4}
\]
Indeed \((-K_{\rm rel}\Gamma')_p=K_Y R_p\), and the numerical
pullback of \(W'\) can be paired with \(\Gamma'\) because
\(\Gamma\) is \(\mathbf Q\)-Cartier. Moreover
\[
 (R\Gamma')_p=(Z\Gamma')_p-k_p/n
\]
by the local equation of \(nV\). Add (8) of strict adjunction
to (4), use (10) there and
\[
 (W'\Gamma)_p\ge (M\Gamma)_p
                 =\frac1n\sum_J\beta_J l_{J,p},
\]
and multiply through by \(n\). This proves (1).

## 3. Local forms over a complete exceptional fiber

For (2) we retain the entire pullback of the original mate.
Write \(V_x\) for the portion of \(V\) over \(x\in C\). Thus
\[
 \operatorname{div}_X(G)=(n+e)\Gamma+eV=:L,\qquad L\sim bH .
\]
Here \(G\) is pulled back from the original three-space, where
its line bundle can be trivialized on a neighborhood of each
point \(x\in C\). The divisor \(V_x\) is \(\mathbf Q\)-Cartier,
since the distinct fibers are disjoint and \(V\) is
\(\mathbf Q\)-Cartier. Its components are complete curves.
We can choose one of the following two functions \(z\) in
a neighborhood of the inverse fiber in the blowup.

1. Take \(z\) to be the pullback of an ambient lift of a base
   coordinate. Then \(\sum_{y\mapsto x}\operatorname{ord}_y dz=R_x\).
   Since the restriction of \(z\) to each component of \(V_x\)
   is constant, the form \(dz\wedge dG/G\) is regular along it.
   In fact \(dG/G\) has only a simple logarithmic pole there,
   and its wedge with \(dz\) has zero residue.
2. Choose local ambient parameters \(s,u,v\) downstairs with
   \(C=(u,v)\) and \(s\) a base coordinate. Use a general linear
   combination of \(s\) and the angular coordinate \(u/v\) on
   the blowup. Choose the normal frame so the pole direction
   avoids the finite set \(D\cap E_x\). Then
   \(\sum_{y\mapsto x}\operatorname{ord}_y dz=\mu_x\),
   again by the simultaneous general choice of the combination.
   The pole divisor \(N\) of \(z\) on the blowup is the strict
   transform of \(v=0\). Locally \(N|_{E_x}\) has degree one.
   Its pullback, also called \(N\), satisfies \(NV_x=h_x\)
   and does not meet \(\Gamma\) over this point of the base.
   The form \(dz\wedge dG/G\) has at most the additional poles
   \(2N\) and the reduced vertical support of \(V_x\).

The second construction is needed only on a neighborhood of the
fiber. The coordinate \(u/v\) on the blowup can be viewed as the
ratio of the two sections obtained after removing the common
exceptional factor of \(u,v\), so it defines precisely the
simple polar direction just used. Away from a root of \(P\)
one may always take the second choice with no vertical term.

Let \(\epsilon_x\) be zero or one recording these choices in order,
and write \(D_x^{\rm v}\) for the reduced support of \(V_x\).
Define the effective divisor on this neighborhood
\[
 W_x=\operatorname{div}_X\left(dz\wedge\frac{dG}{G}\right)
        +\Gamma+\epsilon_x(D_x^{\rm v}+2N).
\]
In the first choice the term involving \(N\) is omitted.
The indicated bounds on the generic poles prove effectivity.
At the generic point of \(\Gamma\) the residue is
\(\pm(n+e)\,dz\), so \(W_x\) does not contain \(\Gamma\).
Its nonvertical part dominates the nonvertical part of \(M\).
To see this even at a component of the polar divisor of \(z\),
write \(z=A/B\) locally on the blowup with \(B=0\) cutting out
\(N\). Multiplication by \(B^2\) converts \(dz\) to the regular
ambient one-form \(B\,dA-A\,dB\). At the generic point of a
nonvertical curve other than \(\Gamma\), \(G\) is a unit.
The wedge is therefore bounded below by the minors defining \(M\).


## 4. Pairing with the entire pullback

Write \((W_x\Gamma)_x\) for the sum of the local contributions at
the points over \(x\). Put
\[
 t_x=(1-\epsilon_x)R_x+\epsilon_x\mu_x .
\]
The residue calculation (4) now gives
\[
 \begin{split}
 (W_x\Gamma)_x={}&t_x
    +\sum_{p\mapsto x}\big[2\delta'_p+(R\Gamma')_p+K_Y R_p\big]
    +\epsilon_x D_x^{\rm v}\Gamma.                            \tag{5}
 \end{split}
\]
The last term comes from the reduced vertical divisor added in
the angular choice. The \(2N\) term has no intersection with
\(\Gamma\) over \(x\). The complete vertical intersection satisfies
\[
 W_x V_x=(K_X+\Gamma+\epsilon_x D_x^{\rm v})V_x
                        +2\epsilon_x h_x .                  \tag{6}
\]
This uses only local linear equivalence on a neighborhood of
the complete vertical curves, where the divisor of a rational
two-form represents the canonical class. Use numerical pullback
for the Weil divisors and ordinary intersection with the
\(\mathbf Q\)-Cartier \(V_x\).

Since \(L\sim bH\) and \(H\) contracts every vertical component,
\[
 (n+e)D_x^{\rm v}\Gamma+eD_x^{\rm v}V_x=0.                   \tag{7}
\]
The same cancellation applies to any vertical component of \(W_x\),
including a component of positive vanishing in the base-coordinate
choice. Hence
\[
 b\rho\le
 \sum_x\big[(n+e)(W_x\Gamma)_x+eW_x V_x\big].                 \tag{8}
\]
Indeed each nonvertical component of \(M\) projects to a curve
outside the exceptional divisor, and its intersection with \(L\)
is supported entirely over \(C\). It contributes locally at most
the nonvertical part of \(W_x\) paired with the effective
\(\mathbf Q\)-Cartier summands of \(L\). The canceled vertical
terms have total zero at the particular fiber where they occur.
No gluing of the functions \(z\) between fibers is necessary.
The sums in (5)–(8) have finite support by (5), the finiteness
of the roots, and the finiteness of the singular and ramification
sets on the curves.

Use \(R\Gamma'+K_Y R+2p'-2=(K_X+\Gamma)\Gamma\)
from numerical adjunction. Substituting (5)–(7) into (8), and
summing over the fibers gives
\[
 \begin{aligned}
 b\rho
 &\le (n+e)
     \left[\sum_x t_x +2(p'-\gamma)+R\Gamma'+K_YR\right]
       +e(K_X+\Gamma)V+2e\sum_x\epsilon_x h_x\\
 &=b(2g-2-a+4e)+(n+e)\left[2-2\gamma+\sum_x t_x\right]
       +2e\sum_x\epsilon_x h_x .
 \end{aligned}
\]
The second line uses \((K_X+\Gamma)H=2g-2-a+4e\).
Finally
\[
 A_0=2+a-4e+\frac a{4e}(2p_D-2),\qquad
 (n+e)/b=a/(4e).
\]
Choosing the smaller of \(R_x\) and
\(\mu_x+2e h_x/(n+e)\) at each fiber proves (2).
The all-base choice and Riemann–Hurwitz give (3). The all-angular
choice gives the smooth-\(D\) estimate stated after (3).

## 5. Scope and limits

Formula (1) includes the vertical transverse multiplicity defects
even when the singularities are nonisolated. The comparison uses
only the divisorial orders of the differential and the conductor.
It gives no length identity for the entire Jacobian scheme at a
multiplier point. Formula (2) controls the same genus as ordinary
plane-section adjunction, with an explicit correction at singular
branches of the exceptional cut. In the local cusp of §3 of
[strict adjunction](strict_adjunction.md) at a unit multiplier,
\(2\delta_p(D)+\mu_p=3\) and the strict mate has order \(n\)
along the singular curve, which has \(\alpha=2,\beta=1\).
This realizes equality in (1). Thus the local assumptions alone
do not permit dropping the singular-branch term.
