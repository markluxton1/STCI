# Interpolating two CI links by their common residual

Provisional proof. The hypotheses below concern the
actual homogeneous equations, including the embedding of each residual.
They do not require a flat limit to be a complete intersection.

## Statement

Let \(k\) be algebraically closed of characteristic zero. Write
\(S=k[z,x,y,w]\), \(B=k[z,w]\), \(\mathfrak m=(z,w)\),
\(L=V(z,w)\). Write \(\iota\) for the involution negating \(z,w\).
Consider a proper homogeneous CI
\(J=(F_a,G_b)\), \(a\le b\), missing \(L\).
Write \(F'=\iota F\), \(G'=\iota G\), \(J'=(F',G')\).
Put
\[
 F=f+zp+wq+O(\mathfrak m^2),\qquad
 G=g+zr+ws+O(\mathfrak m^2).
\]
Suppose there is a homogeneous ideal \(T\supseteq J+J'\) such that
\[
                    I=J:T=J':T .                                      \tag{1}
\]
Then the binary residue of \(ps-qr\) for \((f,g)\) is zero.
For an entire translated cycle
\[
 [V(J)]=\sum_i n_i[C_{[w_i:u_i:v_i]}],\qquad
 C_{[w_i:u_i:v_i]}=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4],\quad
 w_i u_i v_i\ne0,
\]
this says \(M_1=\sum_i n_i u_i/v_i=0\), equivalently the coefficient
of \(A^{m-1}B\) in \(\prod_i(v_i A-u_i B)^{n_i}\) is zero,
where \(m=\sum n_i\) and here \(A,B\) are binary variables.

In fact only the translated version needs the first-moment formula.
For other cycles the residue is likewise determined by the cycle via
the matrix two-form or the trace primitive, as explained below.

## Proof

Since both intersections miss \(L\), the rings
\(A=S/J, A'=S/J'\) are graded free over \(B\) of rank \(ab\).
Indeed \(z,w\) are parameters on the homogeneous CI and give a regular
sequence. Homogeneous lifts of a central basis give freeness.
Both reductions are the identical binary CI
\(\bar A=k[x,y]/(f,g)\). Let \(e=a+b-2\). Equip \(A,A'\) with perfect
\(B\)-linear product pairings of degree \(-e\),
\[
                \lambda(uv),\qquad \lambda'(u'v').
\]
Choose their reductions to coincide. The ordered relative residues work.
Alternatively lift the same homogeneous basis of the binary CI, including
a socle generator, in both rings and take the coefficient of that generator.
The reduced pairings are perfect by binary Gorenstein duality. The
corresponding maps to the graded duals with the common shift are
isomorphisms by graded Nakayama and equal ranks.

By (1), \(I\) contains \(J+J'\). Put \(M=I/J=0:_A T\). There are two
graded \(S\)-linear maps \(\phi,\psi:I\to M\). The first is quotient.
For \(H\in I\), define the second by
\[
        \lambda(\psi(H)P)=\lambda'(H P)\quad(P\in S).                  \tag{2}
\]
This is well-defined because \(HJ\subseteq HT\subseteq J'\), hence
the right side factors through \(A\). Perfection gives a unique element
of \(A\), of the required degree, killed by \(T\) since \(HT\subset J'\).
It also gives \(S\)-linearity. In particular \(\psi(J')=0\).
Here one is identifying the two copies of the dual of \(S/T\), with
the same ambient grading. No involution on \(A\) is assumed.

The decisive comparison in \(A\), using the ambient \(\mathfrak m\)-adic
filtration, is
\[
 \begin{aligned}
  \psi(H)&\equiv\phi(H)\pmod{\mathfrak m A} &&(H\in I),\\
  \psi(H)&\equiv\phi(H)\pmod{\mathfrak m^2 A} &&(H\in I\cap\mathfrak m S).
 \end{aligned}                                                         \tag{3}
\]
For the first congruence reduce (2) using equality of the reduced
pairings. For the second write \(H=zH_0+wH_1\) in \(S\). The values
of the two functionals on every \(H_iP\) agree modulo \(\mathfrak m\),
even though the \(H_i\) need not belong to \(I\). Now use \(B\)-linearity
and perfection. The ambient filtration is essential.

Set \(\phi_t=(1-t)\phi+t\psi\). This remains surjective for all \(t\)
in a Zariski open neighborhood of zero. Check surjectivity in the
finitely many degrees of homogeneous generators of \(M\), using the
surjectivity of \(\phi\). On this open the ideal \(J_t=\ker\phi_t\)
fits in
\[
            0\longrightarrow M\longrightarrow S/J_t
              \longrightarrow S/I\longrightarrow0 .
\]
Thus \(S/J_t\) has the same Hilbert function and top-dimensional cycle
as \(S/J\), by additivity, including the generic lengths.

In degrees \(a,b\), lift \(F,G\) to members \(F_t,G_t\in J_t\) regular
in \(t\) near zero, specializing to the original rows. These are kernels
of surjective maps of finite-dimensional vector spaces, so this is just
linear algebra after inverting a nonzero minor. By the first congruence
of (3), both restrictions to \(L\) are in \((f,g)\). After shrinking,
normalize them to \(f,g\) exactly. For \(a<b\) this uses two scalar
units and a shear of the second row by an ambient degree-\((b-a)\)
multiple of the first. For \(a=b\) use an invertible scalar matrix.
Since \(f,g\) are coprime, the resulting forms are a regular sequence.
Their ideal is contained in \(J_t\) and has the same graded Hilbert
function, so it is \(J_t\). This constructs actual equations.

Write \(P=zp+wq\), \(R=zr+ws\). Now \(F_t-F\in I\cap\mathfrak m S\).
Since \(\psi(F')=0\), (3) gives
\[
 \psi(F)=\psi(F-F')\equiv \phi(F-F')\equiv 2P
                                        \pmod{\mathfrak m^2 A}.
\]
Consequently
\[
 0=\phi_t(F_t)=\phi_t(F)+\phi_t(F_t-F)
   \equiv 2tP+(F_t-F)\pmod{\mathfrak m^2 A}.
\]
The same argument applies to \(G_t\). By freeness,
\(\mathfrak m A/\mathfrak m^2 A=\bar A\otimes_k
\langle z,w\rangle\). Thus the two first jets of the new ordered pair
are \((1-2t)P,(1-2t)R\) **modulo the central equations**. Their
alternating binary residue scales by \((1-2t)^2\).

For the whole translated cycle this residue equals \(2M_1\) by the
first-jet theorem, so it is constant in \(t\). The only possibility
is zero. The proof uses the open neighborhood of zero. It never
assumes that the midpoint \(t=1/2\) is a CI, or even that its map
is surjective.

For any original cycle missing \(L\), the same constancy follows from
the projection identity of the Hilbert-scheme form. On the base
\(\mathbb A^2_{z,w}\) the pullback is the binary residue times
\(dz\wedge dw\). Equivalently its primitive is
\(\operatorname{Tr}(X\,dY)\), where \(X,Y\) are multiplication by
\(x,y\). After splitting the generic support in a finite separable
extension, simultaneous triangularization gives the sum of
\(x_i\,dy_i\) with the generic lengths. Frame changes add the trace
of a commutator against a commuting matrix, hence zero. Thus the
form depends only on the cycle, and the same argument applies.

## Reading the common residual hypothesis

The following purely generic construction suffices. Suppose the two
reduced supports coincide. At each generic height-two prime \(\mathfrak p\)
choose a quotient ideal \(T_{\mathfrak p}\) containing both local ideals
such that
\[
 J_{\mathfrak p}:T_{\mathfrak p}
       =J'_{\mathfrak p}:T_{\mathfrak p}.
\]
Use homogeneous choices, for example powers of the maximal ideal in
the homogeneous generic localizations as below, or pure projective
subcurves with these generic ideals. Intersect the primary contractions
to obtain \(T\). Membership of \(H\) in \(J:T\) is tested at the
generic primes since \(S/J\) injects into its generic localizations
by unmixedness. The same holds for \(J'\), so (1) follows. In particular
an easier sufficient test is
\[
                         J:J'=J':J .
\]
Indeed one takes \(T=J+J'\) in (1). No saturation of the sum at the
endpoints or cone vertex is required for this test.

Suppose a component of generic length \(n\) is fixed by the sign and
the two local algebras are curvilinear. Let \(c\) be the length of the
common quotient by \(J+J'\). If \(2c\ge n\), the colons by this sum
are equal locally. Indeed, in a length-\(n\) chain ring the ideal of
colength \(c\) is the \(c\)-th power of the maximal ideal, and its
annihilator is the \((n-c)\)-th power. Its ambient preimage is
\(J+\mathfrak p^{n-c}\) locally. Because \(n-c\le c\), the same
preimage is obtained from the common length-\(c\) quotient, and hence
also from \(J'\). This includes \(c=n\) with annihilator the whole ring.

Consequences for translated CIs follow directly.

* Every simple/double whole translated cycle has zero first moment in
  arbitrary degrees. Its local rings have length one or two and are
  curvilinear, and \(c\ge1\) on every component. Equivalently, take
  \(I\) to be the entire reduced union and \(T\) the reduced union
  of the doubled components, using the unit ideal for an empty union.
* If the first moment is nonzero and all components are generically
  curvilinear, at least one component has \(2c<n\). In the known
  quartic–quintic \((3,2)\) example the triple component must therefore
  have overlap one.
* For the singleton \(C\), every generically curvilinear actual CI has
  strict opposite overlap \(2c<m=ab/4\) in **all** degrees. The
  coefficient quotient of R-0177 is common to opposite fibers. Thus
  the number of positive summands is strictly greater than \(m/2\).
* If a singleton has any transverse algebra and its movement ideal
  \(P=(J+J')/J\) squares to zero and has length exactly \(m/2\)
  generically, then \(P=0:P\) generically by Artin Gorenstein duality.
  This gives the same common residual and is impossible. More generally
  (1) may hold for a common intermediate ideal even when \(J+J'\)
  itself does not give equal colons.

A half-length inequality alone does not give the colon test for
arbitrary Artin CI algebras. For instance, in \(k[[u,v]]\) the ideals
\((u^3,v^5)\) and \((v^3,u^5)\) have lengths 15 and common length 9.
The mutual products square to zero in the respective quotients,
but the two colons are \((u^3,v^2)\) and \((u^2,v^3)\), respectively.
This is only a local comparison. [The small cofactor proof](cofactor.md)
covers arbitrary generic algebras when \(b\ge 2a-4\) and excludes even
the two specified products there.

## Exact owners

* [spectral jacobian first jet bridge](../../../arguments/torus/spectral_jacobian_first_jet_bridge.md) §4
* [chow hilbert symplectic form](../../../arguments/torus/chow_hilbert_symplectic_form.md) §§1,4
* [self linkage spectral pairing](../../../arguments/torus/self_linkage_spectral_pairing.md) §§1,3
* [marked pairing rao socle](../../../arguments/torus/marked_pairing_rao_socle.md) §§1–4 and the wide-mate section
* [sign source controls](../../../arguments/torus/sign_source_controls.md) §§3–4
* [positive summand upper bound](../../../results/positive_summand_upper_bound.md) and [torus quotient movement bounds](../../../results/torus_quotient_movement_bounds.md)
* [quartic quintic nonzero first moment](../../../results/quartic_quintic_nonzero_first_moment.md)

The linear combination above is formed on maps out of a common ideal.
Direct linear interpolation of the two ordered pairs need not preserve
the support. This distinction allows use of the nonconstant first-jet
factor while retaining the entire cycle.
