# Octic comparison on the order-three slice

> **Historical source.** The reported kernels concern one slice. Read the proper pairs with their residual degree. The command and digest below refer to the original script. See the [recovery notes](README.md) for scope, replay and qualifications.

[Original lines 207–295](https://github.com/markluxton1/STCI/blob/393c26bbca2d907e7daa0f5e9c2381e1f850c143/research/synthesis/actual_octic_root_lift_comparison.md#L207-L295)

### Application to the 24 first-compatible order-three roots

The [complete affine four-parameter spectral slice](https://github.com/markluxton1/STCI/blob/393c26bbca2d907e7daa0f5e9c2381e1f850c143/research/synthesis/order_three_roots_and_sextic_lifts.md#5-completion-of-the-four-parameter-slice)
\(q=(1,z,Az+B,Cz+D)\) has 24 smooth roots satisfying \(K_1\), decomposing over
\(\mathbf Q\) into three Galois strata:

1. Two rational parity roots \(A=D=0, B=2, C\in\{6,-10\}\), with \(h_f=1\)
   (spanned by \(\alpha_+(z)=16-12z^4+9z^8\) at \((2,6)\) and
   \(\alpha_-(z)=16+64z^2+276z^4-80z^6+25z^8\) at \((2,-10)\)).
2. Four parity roots over \(K_4=\mathbf Q[B]/(P(B))\) with
   \(P(B)=3B^4-22B^3-92B^2-88B+48\) (irreducible modulo \(19\)),
   \(A=D=0\), \(C=-3B^2-11B-12\), and \(h_f=0\).
3. Eighteen non-parity roots over \(K_{18}=K_9[A]/(A^2-X(B))\) with
   \(K_9=\mathbf Q[B]/(P_9(B))\) (\(P_9\) irreducible modulo \(251\) and
   \(X(B)^{(251^9-1)/2}\equiv -1\pmod{251,P_9(B)}\), so \(K_{18}\) is a field
   of degree \(18\)) and \(h_f=0\).

The [slice kernel calculator](octic_order_three_slice_kernels.py)
evaluates the exact comparison maps \(\rho_f\) and \(\kappa_f\) across all three
strata and verifies both affine charts \(x_0=1\) and \(x_3=1\):

- **Surjectivity and exact kernel dimensions.** At all 24 roots, \(\rho_f:V_8(f)\to T_f\)
  (\(\dim V_8(f)=40,\dim T_f=28\)) and \(\kappa_f:H^0(\mathbf P^1,\mathcal O(16))\to Q_f\)
  (\(\dim Q_f=6+h_f\)) have full rank. The 129-variable lifting system has rank
  \(117=57+32+28\), \(\dim\ker\rho_f=12\), \(\dim\ker(\rho_f|_{V_{8,3}})=1+h_f\), and
  \[
  \dim\ker\kappa_f = 17-\dim Q_f = 11-h_f =
  \begin{cases}
  10 & \text{at } (B,C)\in\{(2,6),(2,-10)\},\\
  11 & \text{at the 4 roots in } K_4 \text{ and 18 roots in } K_{18}.
  \end{cases}
  \]
  On the second chart \(x_3=1\), with local cubic lift \(G_\infty(w,U,V)\)
  extracted from \(S_3\) at \(z^{-6},z^{-5}\), all twelve basis octics of
  \(\ker\rho_f\) satisfy exact polynomial divisibility
  \(F_{2,\infty}=\alpha_\infty f_\infty\) and
  \(F_{3,\infty}-\alpha_\infty G_\infty=f_\infty(\lambda_\infty U+\mu_\infty V)\).
- **Basepoint-freeness on \(\mathbf P^1\) and explicit Bézout multiplier pairs.**
  At all 24 roots, the degree-one multiplication map
  \(H^0(\mathcal O(1))\otimes\ker\kappa_f\to H^0(\mathbf P^1,\mathcal O(17))\)
  is surjective of rank \(18/18\); hence \(\ker\kappa_f\subset H^0(\mathbf P^1,\mathcal O(16))\)
  has homogeneous common-zero divisor of degree zero on \(\mathbf P^1\)
  (including \(z=\infty\)). Moreover, explicit jointly generating pairs with
  a monic degree-16 member exist on each algebraic stratum:
  - On \(K_4\), the map \(\kappa_f\) has pivot degrees
    \(\{0,1,2,3,5,7\}\), so each even free degree \(d\in\{4,6,8,10,12,14,16\}\)
    gives an even trinomial \(\alpha_d(z)=c_{d,0}+c_{d,2}z^2+z^d\in\ker\kappa_f\).
    Solving a \(2\times 2\) linear system in \(K_4[z^2]/(\alpha_4(z))\) yields a
    monic degree-16 multiplier \(\alpha_G=\alpha_{16}+\lambda_1\alpha_6+\lambda_2\alpha_8\in\ker\kappa_f\)
    satisfying \(\alpha_G(z)-q(z^2)\alpha_4(z)=1\).
  - On \(K_{18}\), the map \(\kappa_f\) has pivot degrees
    \(\{0,1,2,3,4,5\}\) and kernel basis \(\alpha^{(r)}(z)=\sum_{k=0}^5 c_{r,k}z^k+z^{6+r}\)
    (\(0\le r\le 10\)). Solving a \(6\times 6\) linear system for the degree-\(\le 5\)
    combinations \(w_r(z)=z\alpha^{(r)}(z)-c_{r,5}\alpha^{(0)}(z)-\alpha^{(r+1)}(z)\)
    produces \(\alpha_F\in\ker\kappa_f\) (\(\deg\alpha_F=15\)) and monic
    \(\alpha_G\in\ker\kappa_f\) (\(\deg\alpha_G=16\)) satisfying
    \(z\,\alpha_F(z)-\alpha_G(z)=1\).
  By the \(G+tq^4\) perturbation argument below, every root in \(K_4\) and
  \(K_{18}\) therefore admits proper homogeneous \((8,8)\) complete-intersection
  pairs vanishing on \(\Sigma_1\) of generic length \(8\) along \(C_0\) and
  residual degree \(32\).
- **Explicit proper \((8,8)\) pairs at the two rational roots.**
  At \((B,C)=(2,6)\)
  (\(G_0=-\frac{9}{4}u^3-\frac{9}{8}zu^2v-\frac{27}{8}uv^2+\frac{3}{16}zv^3\) on
  \(x_0=1\) and \(G_\infty=2wU^3-9U^2V-wUV^2-\frac{1}{2}V^3\) on \(x_3=1\)),
  the lifted pair \((F,G)\in(\ker\rho_f)^2\) with \(\alpha_F(z)=\frac{16}{9}(4+3z^4)\)
  and degree-16 \(\alpha_G(z)\) (leading coefficient \(\frac{16}{3}\)) has
  \(\gcd(\alpha_F,\alpha_G)=1\) on \(\mathbf P^1\), ambient \(\gcd(F,G)=1\) in
  \(\mathbf Q[x_0,x_1,x_2,x_3]\), and primitive quartic contact remainder at \(z=0\)
  \[
  13018464u^4-15057643u^2v^2+2791312v^4,
  \]
  which is coprime to \(f|_{z=0}=-4u^2+2v^2\) (evaluating at \(u^2=1,v^2=2\)
  gives \(-5931574\ne 0\)). At \((B,C)=(2,-10)\)
  (\(G_0=-\frac{25}{4}u^3-\frac{225}{8}zu^2v+\frac{325}{8}uv^2-\frac{45}{16}zv^3\) on
  \(x_0=1\) and \(G_\infty=18wU^3-65U^2V-9wUV^2-\frac{1}{2}V^3\) on \(x_3=1\)),
  the lifted pair \((F,G)\in(\ker\rho_f)^2\) with \(\deg\alpha_F=10\) and
  degree-16 \(\alpha_G(z)\) (leading coefficient \(-\frac{16}{45}\)) has
  \(\gcd(\alpha_F,\alpha_G)=1\) on \(\mathbf P^1\), ambient \(\gcd(F,G)=1\),
  and primitive quartic contact remainder at \(z=0\)
  \[
  487174474279094628300u^4+1296557144550702873175u^2v^2+367033254419536247328v^4,
  \]
  which is coprime to \(f|_{z=0}=-4u^2+2v^2\) (evaluating at \(u^2=1,v^2=2\)
  gives \(4548421781058645363962\ne 0\)). Both rational pairs therefore have
  generic initial ideal type \((2,4)\), cycle \([V(F,G)]=8[C_0]+R\), and
  residual degree \(\deg R=32\). Higher contact and the higher root tower
  \(K_r\) (\(r\ge 2\)) remain separate open conditions; sole support for
  \((8,8)\) would require generic length \(16\).

[Original lines 368–379](https://github.com/markluxton1/STCI/blob/393c26bbca2d907e7daa0f5e9c2381e1f850c143/research/synthesis/actual_octic_root_lift_comparison.md#L368-L379)

The phenomenon extends to any pair in \(\ker\rho_f\) with jointly
generating nonzero multipliers. Since \(q^4\) has no quadratic or cubic
symbol, replacing \(G\) by \(G+tq^4\) preserves these first conditions.
The equation \(F\) is not divisible by \(q\). Each irreducible factor of
\(F\) divides \(G+tq^4\) for at most one constant \(t\), so properness
holds outside finitely many values. Over \(k(C)\), cancel the common first
root through cubic order. The quartic remainder changes by a nonzero
multiple of \(t\ell^4\) modulo \(f\). Since smooth \(\Sigma\) is integral,
\(f\) is irreducible over \(k(C)\); every nonzero quartic remainder class
is therefore coprime to \(f\). Outside at most one further value, the
initial type is \((2,4)\) and (14) follows. The formal row operation is
only a generic local calculation on the actual homogeneous pair.

[Original lines 517–541](https://github.com/markluxton1/STCI/blob/393c26bbca2d907e7daa0f5e9c2381e1f850c143/research/synthesis/actual_octic_root_lift_comparison.md#L517-L541)

- Order-three slice kernel calculator SHA-256:
  `2215e1a47bc925a91e8bdd104e3bcf05da4075739ed76ed883dfeb1d7f7c9a63`.
  The standard-library script runs with Python 3:

      python3 research/computations/octic_order_three_slice_kernels.py

  It certifies modular irreducibility of \(K_4\) (\(\bmod\,19\)) and
  \(K_{18}=K_9[A]/(A^2-X(B))\) (\(\bmod\,251\)), evaluates the exact comparison
  maps across all 24 smooth first-compatible roots on the completed
  four-parameter slice (\(\dim\ker\rho_f=12\), \(\dim\ker\kappa_f=11-h_f\),
  surjective degree-one multiplication map of rank \(18/18\), and homogeneous
  common-zero divisor degree zero on \(\mathbf P^1\)), checks all twelve basis
  octics on the second chart \(x_3=1\) against \(G_\infty\) across all three
  strata, constructs explicit 1-step Bézout multiplier pairs on \(K_4\) and
  \(K_{18}\), and certifies explicit proper \((8,8)\) complete-intersection
  pairs and primitive quartic contact remainders at \((B,C)=(2,6)\) and
  \((2,-10)\). An independent mathematical and computational review verified
  the modular field certificates, the lossless \(129\times 129\to 40\times 39\)
  reduction against the unreduced \(129\times 129\) system over \(K_4\) and
  \(K_{18}\), the second-chart \(x_3=1\) divisibility, and direct homogeneous
  Taylor evaluation of the rational pairs at \(z=0\), with no open material
  findings.
- No new global root-locus elimination or sole-support search was run. No
  canonical metadata or priorities changed. The computation is a fixed
  laboratory for the general comparison, not an asymptotic complexity family.
