# Strict polar supplement

Independent check on 24 December 2026 of [strict_polars.md](../../exceptional/strict_polars.md), SHA-256 `c850018a3f189436bd61e0d546b765f4043c2d3177c69e393c97f66543d5b843`, with the same [full integral cut hypotheses](adjunction.md) and pinned STCI sources. Formulas (1)–(8) check. Read \(\beta_J=\sum_i(m_i-1)\) over all geometric transverse branches. Each branch subtracts one.

## Local estimate

At a general branch of a singular curve the longitudinal parameter pulls back to a parameter by generic separability. The two transverse coordinates have minimum order \(m_i\), and their transverse derivatives have minimum order \(m_i-1\) in characteristic zero. Wedge with the longitudinal differential realizes that order. All other minors have at least that order. The pushforward of the divisorial minors thus has the required coefficient, counting residue field degrees. The generic point of \(\Gamma\) is immersive.

The logarithmic wedge from the strict mate has a simple pole along \(\Gamma\) with nonzero residue \(\pm n\,dz\). Off it, the wedge of regular ambient forms vanishes at least to the divisorial order of the minors. On \(Y\) the coefficient after removing the pole has divisor \(\pi^*W'-R+K_{\rm rel}\). On a normalized branch the residue has order \(m_y-1\), while the dualizing generator contributes minus the branch conductor exponent. Summation gives (4). Since \(Z-R=\pi^*V\), the difference of their intersections over \(p\) is \(k_p/n\). The local adjunction identity then gives
\[
 (W'\Gamma)_p+B_p=\mu_p+2\delta_p(D)+(1-1/n)k_p .
\]
Projecting the minors and conductor against the Cartier divisor \(n\Gamma\) proves (1). In the cusp cylinder, the normalization \((s,t)\mapsto(s^2,s^3,t)\) gives minors of order one, conductor order two and strict order \(n\), verifying equality.

## Complete vertical fibers

Trivialize the original mate downstairs near \(x\), yielding \(L=(n+e)\Gamma+eV\) upstairs. Shrink away from the other multiplier roots. With the base coordinate, its differential has zero tangential restriction on every vertical component, canceling the simple logarithmic pole there. In the angular choice, the two normal coordinates, divided by the common exceptional equation, have no common zero along the fiber. The pole divisor is ambient Cartier of degree one on the reduced fiber, chosen to miss the finite directions in \(D\). Its pullback pairs with \(V_x\) to \(h_x\) by projection. Clearing its square makes the differential ambient regular, giving the same minors bound on every nonvertical component. The simple vertical pole costs at most the reduced support.

For (5), the pole divisor misses \(\Gamma\) over \(x\), leaving the reduced vertical correction in the angular case. For (6), a local rational two-form represents the canonical class along these complete curves. Principal changes have degree zero there, also after numerical pullback. For (8) decompose \(W_x\) into vertical and nonvertical parts. Each vertical component pairs to zero with \(L\sim bH\), and all of its intersections with \(\Gamma,V\) are over this one point. The nonvertical part dominates the corresponding part of \(M\), and intersection with the effective rational Cartier summands \(\Gamma,V_x\) preserves the inequality. All intersections of nonvertical minors with \(L\) lie over the base curve. This proves the global comparison without gluing the chosen functions. The sums are finite by (5) and the finite singular, ramification and multiplier sets.

After cancellation the contribution of an angular choice is \(2e h_x\) in addition to the derivative order term. Numerical adjunction on \(\Gamma\) gives
\[
 2g\ge2+a-4e+\rho+\frac a{4e}\left(2\gamma-2-\sum_x t_x\right)
       -\frac{2e}{b}\sum_x\epsilon_x h_x .
\]
Minimizing fiber by fiber gives (2). The all-base choice uses total ramification \(2\gamma-2+2e\), yielding (3). Smooth \(D\) gives the stated all-angular estimate. The proof controls divisorial orders and does not supply a length formula for the full local Jacobian ideal.
