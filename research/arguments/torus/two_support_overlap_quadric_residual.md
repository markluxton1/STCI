# Quadric residuals on the two-character quartic overlap

On the common-\(U,h\) locus the residual curve in either used quadric
has degree four. Its contact with the corresponding translate has degree
ten, so the degree of an actual mate on that residual curve forces
singular or endpoint contact on the heavier support.

Work over an algebraically closed field of characteristic zero. Use the
[two-character form (TS4)](two_support_quartic_source_reduction.md#canonical-quartic-forms-on-the-remaining-character-loci)
and simultaneously normalize the supports to \(C_\pm=C_{1,\pm1}\),
with spectral marks \(q_i=\pm1\). Write
\[
 H_U=z^2y-x^3,\qquad H_h=y^3-xw^2,\qquad
 F=H_U L+H_h M+\lambda Q_1Q_2,\qquad Q_i=xy-q_i zw.
\]
Assume \(F\) is integral and \((F,G_b)\) is a proper pair whose entire
cycle is \(n_1[C_1]+n_2[C_2]\) with positive weights and
\(n_1+n_2=b\).

## The residual and its contact bound

Parameterize \(Q_i\) by
\([z:x:y:w]=[ac:ad:bc:q_i^{-1}bd]\). Then
\[
 F|_{Q_i}=(bc^3-ad^3)(a^2 L+b^2 M),
\]
where \(L,M\) on the right are pulled back to the quadric. The first
factor cuts \(C_i\), of class \((1,3)\); the second cuts a residual
\(K_i\) of class \((3,1)\). Its degree in \(\mathbf P^3\) is four.
The factor is nonzero because \(F\) is integral, and \(K_i\) cannot
contain \(C_i\) because \((3,1)-(1,3)=(2,-2)\) is not effective.
Thus \(K_i\cap C_i\) has length ten on \(Q_i\).

Write \(L_z\) for the coefficient of \(z\) in \(L\) and \(M_w\) for
the coefficient of \(w\) in \(M\). The residual avoids both endpoints
if \(L_z M_w\ne0\), by evaluating its equation at the two ruling
corners. Then \(K_i\) is disjoint from \(C_j\) for \(j\ne i\).
The mate cuts a Cartier divisor of degree \(4b\) on \(K_i\), supported
at its contacts with \(C_i\). At a contact where \(F\) is smooth,
the contribution is \(n_i\) times the local contact length: in the
regular surface \(F\) the mate is a unit times the \(n_i\)-th power
of a local equation of \(C_i\). If all contacts are smooth on \(F\),
this gives \(4b=10n_i\).

In particular that equality is impossible for a heavier support,
\(n_i\ge b/2\). If the residual misses both endpoints, let
\(\kappa_i\) be the sum of the contact lengths at the points where
\(F\) is singular, and let \(s_i\) be the number of these points.
The smooth contributions are exact and each singular contact
contributes at least one, so
\[
 4b\ \ge\ n_i(10-\kappa_i)+s_i.
\]
In type \((4,5)\) the heavy triple requires \(\kappa_i\ge4\).
The heavy quadruple requires \(\kappa_i\ge6\), since
\(\kappa_i=5\) would use all twenty units at smooth contacts
while at least one singular contact remains. If all ten contacts
are simple, the bound requires at least five singular contacts
for the triple and at least seven for the quadruple.

These constraints exclude the open carrier locus with no endpoint
on \(K_i\) and with all heavy-support contacts smooth on \(F\).
For fixed \(L,M\) with \(L_zM_w\ne0\), the contacts are independent
of \(\lambda\). At each contact, varying \(\lambda\) changes
\(dF\) by a multiple of \(Q_j\,dQ_i\ne0\), so at most one
\(\lambda\) makes that point singular. For a prescribed heavier
support there are at most ten candidate parameters \(\lambda\).

The excluded open is nonempty in the carrier space. Take \(L=z\)
and \(M=w\), so \(K_i\) is the smooth ruling graph
\(a^3c+q_i^{-1}b^3d=0\), which misses the endpoints. General
\(\lambda\) makes all contacts smooth on \(F\). The quartic is
integral: a proper surface factor would restrict to a nonempty
effective divisor of equal positive bidegrees on \(Q_i\).
Neither of the two reduced irreducible factors \(C_i,K_i\) of
\(F|_{Q_i}\) has equal bidegrees, so no proper factor is possible.

## First symbols at the contacts

For the support with \(q_i=\varepsilon\in\{1,-1\}\), work in \(z=1\)
with coordinates \(s=x,\ u=y-s^3,\ v=w-\varepsilon s^4\). For a
linear form \(N\) write \(N_i(s)=N(1,s,s^3,\varepsilon s^4)\).
Put \(D=Q_1Q_2=x^2y^2-w^2\). The equation becomes
\[
 F=A u+B D,\qquad A=L+y^2 M,\quad B=\lambda+sM.
\]
Along the support \(dD=2s^5u-2\varepsilon s^4v\), using \(u,v\)
also for their linear increments. The normal linear forms
\(u,dD\) are independent at each torus point. Define
\[
 K(s)=L_i+s^6M_i,\qquad P(s)=\lambda+sM_i,\qquad
 R(s)=L_i-\lambda s^5.
\]
Here \(K\) is the equation of the contact divisor in this chart,
and at a contact \(F\) is singular exactly when \(P=0\).
The identity \(K=R+s^5P\) gives two polynomials \(P,R\) of
degree at most five for the singular contacts.

## Quintic mates with simple contact

Assume \(L_z M_w\ne0\) and the contact divisor of the heavier
support consists of ten simple points. Then \(P\) has degree
exactly five. This excludes the quadruple profile, which needs at
least seven singular contacts. For a heavy triple, the five
singular contacts are exactly the five distinct roots of \(P\).
They lie on the torus, so \(\lambda\ne0\), and \(R=kP\) for
\(k=L_z/\lambda\ne0\). Coefficient comparison gives
\[
 L_y=M_x=0,\qquad L_x=kM_z,\qquad
 L_w=k\varepsilon M_y,\qquad M_w=-\lambda/(k\varepsilon).
\]

The five smooth contacts contribute fifteen to the mate degree
on \(K_i\). Each singular contact therefore contributes one,
so \(G\) is smooth there. In this smooth surface \(F\) cuts
\(3C_i\) locally. Its quadratic term vanishes on the tangent
plane to \(G\) and consequently has rank at most two.

To test that rank let \(T=A-(k+s^5)B\), which vanishes along
the support. At a root of \(P\) the quadratic term of \(F\) is
\[
 u\,dT+dB\,\ell,\qquad
 \ell=(k+s^5)u+dD.
\]
Its only dependence on the tangent increment \(ds\) is
\(P'\,ds\,\ell\), with \(P'\ne0\). Hence the rank bound
requires \(u\,dT\) to vanish when \(ds=\ell=0\).
On this line \(v=(k+3s^5)u/(2\varepsilon s^4)\). Substituting
this value and \(M_i=-\lambda/s\), the coefficient of \(u\) in
\(2s^4 dT\) becomes
\[
 kM_y(k+s^5)+\lambda s(k-s^5)
 \equiv k^2M_y-kM_zs^2 \pmod{P}.
\]
The polynomial on the right vanishes at all five distinct roots,
so \(M_y=M_z=0\). Thus \(L=L_z z,\ M=M_w w\) and
\(\lambda^2=-\varepsilon L_z M_w\).
Scaling the equation and applying
\((z,x,y,w)\mapsto(z,rx,r^3y,r^4w)\) with \(r^5=k\)
gives \(F=zH_U-\varepsilon wH_h+D\). Changing the sign of \(w\)
exchanges the supports. This characterizes the carrier in the
simple-contact triple case up to these changes of coordinates.

The [explicit quartic–quintic realization](../../results/quartic_quintic_nonzero_first_moment.md)
has this carrier with \(\varepsilon=1\) and mate
\((x^2+yw)H_U+(y^2+zx)H_h\). On \(C_+\) its polynomials are
\(K=1-s^{10}\) and \(P=1-s^5\), giving five simple singular contacts.
On \(C_-\) they are \(K=1+s^{10}\) and \(P=1+s^5\), which have
no common root. Its entire cycle is \(3C_++2C_-\), and
\(M_1=1\) refutes UM1.

For any actual pair on this simple-contact stratum, the characterization
of \(F\) and its degree-five mate classification below identify the entire
ideal with the displayed one in the transported coordinates. Every
quintic generator of such a pair therefore has only weights \((3j,2j)\)
in degree \(4j\), listing the heavy component first.
[All quintic generators](quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection)

## All mate degrees on the explicit fixed quartic

Fix \(F=zH_U-wH_h+D\) and the quintic \(G\) above. The quartic
summands have intrinsic torus weights \(3,13,8\), respectively.
On any translate contained in \(F\), their restrictions are
distinct monomials in the longitudinal parameter, so all three
vanish. Since \(z,w\) are nonzero on the torus, \(H_U=H_h=0\)
forces \(U=1\) and \(V=\pm1\). Thus the only translates on
this fixed quartic are \(C_+,C_-\).

Let \(T_b\) be any proper mate to this \(F\) whose entire cycle
consists of translates. Write its weights as \(r,s\ge0\), with
\(b=r+s>0\). On \(F\) the rational section \(T_b^2/G^s\) has
degree \(2r-3s\), with that same order on \(C_+\) and order zero
on \(C_-\). If \(2r-3s\ne0\), take this section or its reciprocal
to make the degree and order positive. It is regular at both
generic points by their discrete valuation rings, and a unit in
local frames at every other codimension-one point. The \(S_2\)
surface property extends the section. It lifts to an ambient form
of its degree \(d\) by \(H^1(\mathbf P^3,\mathcal O(d-4))=0\).
The lift gives sole support on \(C_+\), contradicting the
[quartic-carrier theorem](../../results/quartic_carrier_exclusion.md).

Consequently \(r=3j,\ s=2j,\ b=5j\) for some \(j\ge1\).
The ratio \(T_b/G^j\) and its reciprocal extend across the
codimension-two points by the same argument. The ratio is a
nonzero constant by projectivity and integrality. Conversely each
restriction \(T_b|_F=cG^j|_F\) with \(c\ne0\) gives the stated
cycle. This determines the exact mate degrees and sections on this
fixed quartic.

The same section division precludes an unequal mate on any
integral quartic regular at the marked generic points if it also
has a balanced mate on just these two supports. Indeed for a
balanced mate \(P\) with weights \((a,a)\) and a mate \(T_b\) with
weights \(r>s\), the ratio \(T_b^a/P^s\) extends as a section of
degree \(a(r-s)>0\) supported only on the heavier translate.
The [retained exceptional pencils](quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier)
have the exact mate sequence \(b=4j\), with equal weights
\((2j,2j)\) and restrictions given by powers of an independent
pencil section.

The joint review of PRs #198 and #199 independently reconstructed the
residual class, contact counts, first symbols, and quadratic-rank
calculation, and checked the fixed-carrier section argument. The
simple-contact result leaves the \((4,1)\) profile unresolved at
endpoint or nonsimple contact on varying quartic carriers.
