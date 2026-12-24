# Local transverse Milnor numbers over the exceptional product

Provisional deduction for independent verification. Use precisely the
setting and notation of [the meromorphic splitting proof](meromorphic-splitting.md).
In particular the whole exceptional cut \(D\) is integral and can be
singular. Here assume additionally that the smaller multiplier \(P\)
is **reduced**. Write \(\lambda_p\) for the local length on \(D\) of
its fiber over the base and \(\mu_p\) for the plane curve Milnor number
of \(D\) at \(p\), zero at a smooth point.

## Result

Put
\[
 M_0=\frac{ad(e-1)}{2e},\qquad
 R_{\rm sm}=\sum_{p\in D_{\rm sm}}(\lambda_p-1).
\]
Then
\[
 \boxed{
 M\le M_0-\frac{n}{2b}R_{\rm sm}.
 }                                                              \tag{1}
\]
In particular the meromorphic splitting inequality excludes every
reduced \(P\) when \(a=3e\), when \(a\ge4e\), when \(e\le10\), or when
\(D\) is smooth. More generally a necessary condition is
\[
\begin{split}
 (a-3e)(4e-a) \ \ge\
 &\frac{7a}2-8e+\frac{2e(e-1)c}b+\frac{n}{2b}R_{\rm sm}\\
 &+\frac{aK(a,e)-ec-R(a,e)}{b-a}.                            \tag{2}
\end{split}
\]
The last numerator is positive. Thus the only remaining simple
multipliers in this argument would require \(3e<a<4e\), large degree
separation and a large contribution from singular points of the
exceptional curve.

## Local comparison

For a branch of the strict transform of an off-\(C\) singular curve
\(Z\) approaching \(p\in E\), let \(t\) denote the vanishing order of
a local parameter \(x\) for \(E\). Use one summand for each such branch.
The nonvertical singular curves can meet \(E\) only on \(D\), because
away from \(D\) the restriction of \(F'\) to the exceptional product
is smooth at each of its zeros there by reducedness of \(P\).
We claim
\[
 \sum_{Z,\ {\rm branches\ at}\ p}\mu_Z t
 \ \le\
 \begin{cases}
 \mu_p+\lambda_p-1&\text{over a root of }P,\\
 \mu_p&\text{elsewhere}.
 \end{cases}                                                    \tag{3}
\]

Away from the multiplier take local coordinates \(x,s,\xi\) with
\(s,\xi\) parameters on the exceptional product. The two derivatives
of \(F'\) with respect to \(s,\xi\) cut a finite scheme of length
\(\mu_p\) on \(x=0\). Thus their common zero set near \(p\) is empty or
a complete intersection curve finite over a small \(x\)-disk.
A nearby slice \(x=\mathrm{const}\) counts at least the stated
contribution, since it cuts the singular branches in \(t\) transverse
points each with transverse Milnor number \(\mu_Z\). Equivalently use
the projection formula for the complete intersection cycle and \(x\).
The generic slice assertion follows from the limiting-differential
argument in the companion proof, applied to \(x\) at the general
points of each branch. The derivative of \(x\) along a nonvertical
branch is nonzero at the general point in characteristic zero.

Over a root of \(P\), write \(F'=wG'+x^n v\) with \(v\) a unit,
\(w|_E=P/Q\). Since the multiplier root is simple, use \(s=w\)
as a parameter and complete \(x,s\) by an angular coordinate \(\xi\).
After dividing by \(v\) the equation is
\[
                 s\Phi+x^n,\qquad \Phi=G'/v.
\]
On every off-exceptional singular branch, \(s\Phi=-x^n\) and both
\(s,\Phi\) are nonzero generically. The transverse derivatives at
fixed \(x\) therefore generate the ideal
\[
               (\Phi_\xi,\Phi+s\Phi_s)
\]
away from \(s=0\). On \(x=0\) write \(\phi=\Phi|_{x=0}\). The equation
\(\phi=0\) defines \(D\) there, up to a unit, and
\(\phi(0,\xi)\) has order \(\lambda_p\). The required finite
intersection length is
\[
 I(\phi_\xi,\phi+s\phi_s)
    =I(\phi_\xi,\phi)=\mu_p+\lambda_p-1.                        \tag{4}
\]
Here the calculation is empty when \(\lambda_p=1\). Otherwise on
each normalized branch of the polar \(\phi_\xi=0\), with multiplicity
retained, \(s\) has finite positive order \(j\). The same is true of
\(\phi\), with order \(h\), by reducedness and the finite projection
of \(D\) in characteristic zero. Along this branch
\(d\phi=\phi_s\,ds\), hence \(\phi_s\) has order \(h-j\) and
\(s\phi_s/\phi\) has constant term \(h/j\). This gives the first
equality since \(1+h/j\ne0\). It also gives
\(I(\phi_\xi,\phi)=I(\phi_\xi,\phi_s)+I(\phi_\xi,s)\), proving the
second equality. Now apply the same nearby-slice argument as before
to establish (3).

At a smooth point of \(D\) over \(P\), the branch contribution can
be reduced further. Set \(u=\operatorname{ord}G'\) there. If such a
branch exists, \(\Phi_\xi\) vanishes at its limit, hence \(\Phi_s\)
is a unit. On the branch \(\Phi+s\Phi_s=0\), so \(u=\operatorname{ord}s\)
and \(2u=nt\). At every point of \(D\) over \(P\), including singular
ones, \(u\le nt\) simply by \(s\Phi=-x^n\). At all other points the
strict ideal is \((F',x^n)\), so \(G'|_{F'}\) is a unit times \(x^n\)
and \(u=nt\). In particular the order of the original mate on the
branch is at most \(m't\), and at most \((m'-n/2)t\) over smooth
multiplier marks. At a smooth point away from \(P\) there is no
singular branch by (3).

## Summation and arithmetic

Every zero of \(G\) on the normalization of an off-\(C\) singular
curve \(Z\) lies over \(C\), and the order sum is \(b\deg Z\).
Counting with \(\mu_Z\) and using (3) gives
\[
 bM \le m'\sum_{p\in D}(\mu_p+\lambda_p-1)
                     -\frac n2 R_{\rm sm}.
\]
For the reduced plane germ with \(r_p\) branches,
\(\mu_p=2\delta_p-r_p+1\). The sum of \(\lambda_p-r_p\) counts the
ramification of the degree-\(e\) normalization map to the base line.
Thus the sum in parentheses is
\(2p_a(D)-2+2e=2d(e-1)\) by Riemann–Hurwitz. This proves (1) since
\(m'=ab/(4e)\). For the plane germ formula see
[the characteristic-zero identity on p. 1](https://arxiv.org/pdf/1505.07075#page=1).

Finally \(d=7e-16e^2/a-4e^2c/(ab)\) yields
\[
 K(a,e)-M_0=(a-3e)(a-4e)+7a/2-8e+2e(e-1)c/b.
\]
Comparing (1) with the lower bound (2) in the companion proof proves
(2) here. Since \((a-3e)(4e-a)\le e^2/4\) and \(7a/2-8e\ge5e/2\),
this already excludes \(e\le10\). For smooth \(D\),
\(R_{\rm sm}=2d(e-1)\), so \(M\le(1-n/(2m'))M_0\le13M_0/18\),
using \(ab\ge9e^2\). The same displayed comparison shows
\(M_0\le K(a,e)+e^2/4\le 11K(a,e)/10\) since \(K(a,e)\ge5e^2/2\).
This contradicts \(M>K(a,e)\).

The simple-root assumption is essential in the local coordinates and
in excluding singular curves meeting a vertical fiber away from \(D\).
A multiple root makes both transverse derivatives share a factor on
the central slice. Thus (3) is not being used for those roots.
