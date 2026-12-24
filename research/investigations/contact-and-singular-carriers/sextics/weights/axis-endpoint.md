# A direction limiting to the opposite axis

Keep §§1–2 of [mixed-endpoint.md](mixed-endpoint.md) and its notation.
Suppose \(f\) has a zero of order at least two at zero, allowing
\(f=0\). Then \(g(0)\ne0\) and \(D_t/(tg)\) limits to
\(\partial_U\). Thus the largest weight \(\rho\) lies in \([20,35]\)
and satisfies the same 25-column evaluation problem with
\(L=-V,\ M=U\).

For \(\rho=22,\ldots,35\), the 25 columns have rank 25 on the
forbidden set. For \(\rho=21\), they have rank 25 after adding
the single evaluation \((U,V)=(21,23)\), corresponding to
\(i=6,\ j=5\). These lower bounds are certified modulo 65521 in
`python3 -B axis_endpoint.py` using the row selection routine of
`mixed_endpoint.py`. Therefore \(\rho=21\) forces the first nonzero
binary degree \(10+k=11\), the preceding rows being zero by (3)
and the parity condition. The extremal bound (8) of
[the source](../../../../arguments/torus/singleton_extremal_rank_bounds.md)
would give \(144\ge13^2-(1+2)^2=160\), impossible.

If \(\rho=20\), the last row of the central matrix forces its first
entry \(b_5\) to be nonzero since every other entry needs a larger weight.
Consequently \(k=0,\ u=0\), contradicting (9) of the same source
with \(\Delta=0\). This excludes the assumed limiting axis. Reversal
covers a zero of order at least two of \(g\) at infinity, including
\(g=0\). Together with the mixed-endpoint result this would force
\(f(0)g(\infty)\ne0\) for every sextic singleton. Equivalently, the
plane field of the saturated first direction avoids the respective
hyperosculating planes at both endpoints.
