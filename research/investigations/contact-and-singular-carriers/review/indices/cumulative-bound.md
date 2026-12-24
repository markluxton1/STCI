# Retaining the loss in the restriction count

**Status.** Optional extension supplied for fresh independent verification. This is separate from the review of the [contact theorem](../../indices/03-contact-index.md). All notation and hypotheses of that theorem apply. The integral degree-\(a\) carrier is regular at the generic point of a smooth integral curve of degree \(n\) and genus \(g\), admits an actual homogeneous mate, and admits none of degree below \(a\). The maximum local index on the carrier is \(R\). The base field is algebraically closed of characteristic zero.

**Claim.** For fixed \(n\) and all sufficiently large \(a\),
\[
                      R> a^2/(6n).
\]
For the fixed rational quartic this holds for **every** \(a\ge5\), giving \(R>a^2/24\). No simplicity assumption on first-symbol zeros is made.

The idea is to use the same cumulative defects twice. Their upper bound controls contact of small equations, then gives a lower bound on how many sections the early layers lose.

## Two bounds on one correction

Use the notation of the contact theorem and put
\[
 T=\sum c_p=n(a-4)+n^2/a+2-2g,\qquad
 Q=\sum q_p=\ell-n^2/a,\qquad W_i=\sum w_{i,p}.
\]
Then \(0\le W_i\le T\) by (5) there. Also \(T+Q\le na\), since \(\mathcal L^*\) is a line subbundle of the ambient normal bundle of degree \(4n+2g-2\). Indeed the map from the ambient conormal to \(\mathcal J_1/\mathcal J_2\) is onto because the ordinary square is inside the symbolic square. The normal bundle is globally generated, so the quotient by this subbundle has nonnegative degree. For fixed \(n\), the genus is bounded by the plane genus via a general projection. Thus \(T=na+O_n(1)\) and \(Q=O_n(1)\).

For \(u=v\bmod r_p\), \(r=r_p\), the first sum of (8) in the contact theorem and subadditivity give
\[
 \Delta_p(v)\le u w_{-u,p}
       =u(c_p-w_{u-1,p})\le u(c_p+q_p-w_{u,p}).
\]
The last inequality uses \(w_{1,p}=q_p\). Combine with \(\Delta_p(v)\le(r-u)w_{u,p}\) by taking the weighted mean with weights \((r-u)/r,u/r\). This yields
\[
             \Delta_p(v)\le \frac{u(r-u)}r(c_p+q_p).                  \tag{A}
\]
If \(r>v\) the coefficient is \(v(1-v/r)\). If \(r\le v\), use \(v\ge r+u\) and \(z=u/r\) to bound the coefficient divided by \(v\) by
\[
         \frac{z(1-z)}{1+z}\le 3-2\sqrt2<1/5.
\]

## Contact through two thirds of the carrier degree

Suppose for contradiction that \(R\le B=a^2/(6n)\). For any irreducible equation of degree \(e\le 2a/3\) and positive order \(v\), put \(x=e/a\), \(t=nv/(ae)\). Then \(0<t<1\) by absence of a smaller mate. By (1) of the contact theorem some index \(r\) not dividing \(v\) satisfies
\[
              v/x\le \lceil v/r\rceil r.
\]
In particular \(v/r<x/(1-x)\le 2\), so \(t\le 2nR/a^2\le1/3\). If \(x\le1/2\) this improves directly to \(t\le1/6\).

For \(1/2<x\le2/3\), divide the lower bound in (9) by \(nav\), then use (A) and \(T+Q\le na\). This gives
\[
       2/9\le (1-x)(1-t)\le\max\{1/5,1-v/B\}.
\]
Consequently \(6xt=v/B\le x+(1-x)t\), or \(t\le x/(7x-1)\le1/5\).
Summing over factors, every nonzero form of degree \(d=\lfloor2a/3\rfloor\) has order at most
\[
               ad/(5n)\le 4B/5.
\]
Write \(H=\lfloor 4B/5\rfloor\). Restriction to \(Z_{H+1}\) is injective in that degree.

## Cumulative section loss

For each integer \(1\le k\le H+1\), (A) gives
\[
 \sum_p\Delta_p(k)\le k(1-(k-1)/B)(T+Q).
\]
Indeed \(1-(k-1)/B\ge1/5\), and for \(r>k\) we have \(1-k/r\le1-(k-1)/B\). Hence by (7) in the contact theorem
\[
                 \sum_{i<k}W_i\ge \frac{k(k-1)}{2B}T-\frac{kQ}{2}.        \tag{B}
\]
Set \(L_i=nd+1-n^2 i/a\). For large \(a\), \(0\le L_H\le L_i\le L_0\le T\) on this range of layers. Since \(W_i\in[0,T]\), we have
\[
             (L_i-W_i)_+\le L_i(1-W_i/T).
\]
Summation by parts with the decreasing nonnegative weights \(L_i\) in (B) gives
\[
 \binom{d+3}3\le\sum_{i=0}^{H}(L_i-W_i)_+
    \le\sum_{i=0}^{H} L_i\left(1-\frac iB+\frac Q{2T}\right).             \tag{C}
\]
The left side is \((4/81)a^3+O(a^2)\). The right side is
\[
 \frac{a^3}{6}\int_0^{4/5}(2/3-y/6)(1-y)\,dy+O_n(a^2)
    =\frac{166}{3375}a^3+O_n(a^2).
\]
The difference of the two leading coefficients is \(2/10125>0\), proving the asymptotic claim.

## Exact quartic estimate

For \(5\le a\le9\) the half-degree bound (3) in the contact theorem gives respectively \(5/2,2,7/3,4,9/2\), each larger than \(a^2/24\). For \(a\ge10\), we have \(T=4a-14+16/a\), \(Q\le7-16/a\) by the fixed conormal splitting, and \(Q/(2T)\le1/a\) since \((a-4)(a-8)\ge0\). Here \(4d+1\le T\) by direct check at \(a=10\) and \(8a/3+1\le T\) thereafter. Also \(L_H\ge4d+1-8a/15>0\).

Write \(M=4d+1\). Bound the sum of \(L_i(1-i/B)\) in (C) by its first term plus the integral over \([0,4B/5]\) of that decreasing quadratic. In the integral put \(i=By\), so that \(16B/a=2a/3\ge d\). Bound the remaining contribution by \((4B/5+1)M/a\). Since \(B\le(3d+2)^2/96\) and \(1/a\le2/(3d)\), the entire right side of (C) is at most
\[
 U=M\left(1+\frac2{3d}\right)
   +\frac{(3d+2)^2}{96}\left(\frac{12 M}{25}
         -\frac{56d}{375}+\frac{8M}{15d}\right).
\]
Writing \(z=d-6\ge0\), expansion gives
\[
 9000d\left(\binom{d+3}3-U\right)
      =6z^4+4947z^3+64196z^2+215680z+37600>0.
\]
This contradicts (C). The proof uses the contact theorem only in its stated scope, including an actual homogeneous mate on this same surface. The argument gives no exclusion of carriers with larger local indices or with generic singularities along the curve.
