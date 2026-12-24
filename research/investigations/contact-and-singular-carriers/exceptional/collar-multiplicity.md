# A sharper annular estimate using the transverse multiplicity

**Review status.** This extension has not received a complete independent proof check. It is kept for follow-up and is separate from the main conclusions.

Provisional proof. Use the notation and the two transports of
[the signature note](collar-signature.md). In particular
\(k=b-a>0\), the degree of the integral whole exceptional cut
over the quartic is \(e\ge2\), \(A=\sum_Z2\delta_Z\deg Z\), and
\(kK+J=ec(n-1)-R(a,e)\). Put
\[
 \rho=\sum_Z(q_Z-r_Z)\deg Z ,
\]
where \(q_Z\) and \(r_Z\) count the multiplicity and branches of a
general transverse plane germ. The result is
\[
 \boxed{kK+J \le (3k/4+1)A+(k/4)\rho .}                      \tag{1}
\]
In fact one may subtract \((k/2+2)\sum_Z(r_Z-1)\deg Z\) from the
right side. With the global stationary bound (3) of
[strict polars](strict_polars.md), this
excludes **all \(a\ge12e\)**, allowing singular \(D\) and all
multiplier multiplicities.

## The eigenvalue sum

For one transverse plane germ \(f\), suppress \(Z\) from the notation.
Write \(\mu,q,r\) for its Milnor number, multiplicity and branch
count. For each monodromy eigenvalue \(\exp(2\pi i\theta)\), counted
with algebraic multiplicity, let \(d_\theta\) denote distance from
\(\theta\) to the nearest integer. We will use
\[
                  \mu-4\sum_\theta d_\theta\le q-1.           \tag{2}
\]
Resolve the reduced germ by point blowups giving a simple normal
crossings total transform, beginning with the origin, and blowing
up only points on the strict plane curve. In particular a node can
be blown up once. Use \(m_i\) for the total transform multiplicity
of an exceptional component and \(v_i\) for its valency, including
arrows of the strict branches. A'Campo's formula gives
\[
  \det(TI-h)=(T-1)\prod_i(T^{m_i}-1)^{v_i-2},
\]
where \(h\) is plane monodromy. See
[Némethi, §4, characteristic polynomial](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/nemethi8.pdf#page=27).
The sum of the distances for all \(m\)-th roots of unity is
\(\lfloor m^2/4\rfloor/m\). The formula therefore gives the exact
identity
\[
      \mu-4\sum_\theta d_\theta
         =1+\sum_{m_i\ {\rm odd}}\frac{v_i-2}{m_i}.           \tag{3}
\]
This use of an additive sum over roots is legitimate even when
the product on the right side has cancellations.

For \(q\ge3\) it suffices to bound the total positive valency
excess by \(q-1\), since all \(m_i\ge q\), giving an upper bound
\(1+(q-1)/q<2\) in (3). Here are details of that tree count.
The number of satellites, meaning point blowups centered on two
existing exceptional components, is at most \(q-r\). Indeed label
each exceptional component by its multiplicity in the pullback of a
general line through the origin. The first label is one. At a blowup
on just one exceptional component its label is inherited, and at a
satellite the two labels add. Along any strict branch, each satellite
it passes through increases its current label by at least one.
The terminal label equals the original multiplicity of that branch,
by intersecting the total pullback of the general line with the
transverse final branch. Summing over the branches counts each
satellite at least once.

A valency-one exceptional component other than the first must have
been created at a blowup on just one older component, since exceptional
valency ignoring arrows never decreases. At creation it meets a
strict branch, and in the final tree it has no arrow. The first
subsequent blowup on it must therefore be at its intersection with
the older component. A blowup at another point would raise its
exceptional valency to at least two. This assigns distinct satellites
to the noninitial valency-one components, because at that intersection
the newer component is specified uniquely. Thus the number of
valency-one components is at most \(1+q-r\). Since the sum of
\(v_i-2\) is \(r-2\) for a tree with \(r\) arrows, its positive
part sums to at most \(q-1\).

For \(q=2\) use the splitting lemma, which gives a plane equation
\(u^2+v^m\), \(m\ge2\), up to analytic coordinates. Its monodromy
eigenvalues are \(-\exp(2\pi i j/m)\) for \(1\le j<m\), by the
Brieskorn calculation in
[Kauffman, §IV](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kaufsign.pdf#page=10).
The sum of their distances equals
\((m-1)/2-\lfloor m^2/4\rfloor/m\). Consequently the left side of
(2) is 1 for even \(m\) and \(1-1/m\) for odd \(m\). This proves (2).

## Transfer and degree consequence

Apply (6) of the signature note, retaining the distance sum instead
of replacing it by its uniform mean. For the positive index in a
single collar,
\[
 p(k)\ge \frac{k}{4}(\mu-q+1)-(\mu-r+1).
\]
Thus
\[
 k\mu-p(k)\le (3k/4+1)\alpha+(k/4)(q-r)-(k/2+2)(r-1),
 \qquad \alpha=\mu+r-1 .
\]
Summing this in the actual collars proves (1) and its strengthening.

By the global stationary estimate \(2g\ge2+a/2-4e+\rho\), so
\[
 A+\rho\le a^2-7a/2-4e^2+8e.
\]
It follows that for \(a\ge12e\),
\[
 4K-3(A+\rho)\ge a^2-14ae+28e^2+21a/2-24e>0.
\]
Indeed the quadratic part has value \(4e^2\) at \(a=12e\) and
is increasing thereafter. Also \(J>A\) in this range. To see this
set \(x=a/e\). The cubic part of \(J\), divided by \(a^3\), is
\[
 1/3-7/(2x)+12/x^2-28/(3x^3).
\]
Its derivative has sign that of \(7x^2/2-24x+28\), positive on
\(x\ge12\), and its value at 12 exceeds \(1/9\). Therefore
\(J>a^3/9-19a/3>a^2\ge A\) for \(a\ge24\), using the positive
remaining quadratic and constant terms in the formula for \(J\).
These comparisons contradict (1).
