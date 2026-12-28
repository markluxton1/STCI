# A square of the conjugate row near the disjoint line

Provisional proof. Algebraically closed field of characteristic zero.
Write the homogeneous variables as \([z:x:y:w]\), let
\(C=[s^4:s^3t:st^3:t^4]\), \(L=V(z,w)\),
and let \(\iota\) negate \(z,w\). On projective space this is the intrinsic
half-turn. Put \(J=(F_a,G_b)\), \(a\le b\), for an actual homogeneous CI with
sole support \(C\). Write \(F'=\iota F\), \(G'=\iota G\), and
\(B=(F-F')/2, D=(G-G')/2\).

**Claim.** If \(b\ge 2a-4\), one cannot have both
\[
                   B^2,\ BD\in J.                                      \tag{1}
\]
In particular the movement ideal \((J+\iota J)/J\) cannot square to zero,
whether or not the transverse algebra is curvilinear. If it is generically
curvilinear of length \(m=ab/4\), the generic length \(c\) of
\(Z\cap\iota Z\), \(Z=V(J)\), satisfies \(2c<m\). In the transverse
Artin algebra a colength-\(c\) ideal is then \((t^c)\) modulo \(t^m\).
If \(2c\ge m\), its square is zero, and CI purity gives (1) globally.
The coefficient quotient of R-0177 is common to opposite fibers, so its
length is at most \(c\). This gives strictly more than \(m/2\) positive
summands in this range in the generically curvilinear case.

## Inputs

The quartic exclusion gives \(a\ge5\). No sign-eigenform can divide \(F\).
Indeed a factor paired with \(G\) still has sole support, contradicting
R-0084. Thus \(\gcd(F,F')=1\), since a common irreducible factor either
is an eigenform or occurs together with its conjugate in \(F\). In particular
\(\gcd(F,B)=1\). Put
\[
 F=f+P+F_2+F_3+\cdots,\qquad G=g+R+G_2+\cdots,
 \qquad P=zp+wq,\quad R=zr+ws,
\]
where subscripts are degrees in \((z,w)\) and \(f,g\in k[x,y]\) are
coprime by disjointness from \(L\). The existing first-jet formula gives
\(\operatorname{Res}_{f,g}(ps-qr)=2m\ne0\).
In particular \(p,q\) are independent. To see this last step, after
a linear change of \(z,w\), dependence gives \(q=0\), and the order-two
part of \(BD\in J\) gives \(ps+qr=0\) in \(k[x,y]/(f,g)\).
The change only rescales the alternating test. This reasoning only requires
nonzero determinant class in the binary CI socle.

## The small cofactor

Put \(d=2a-b\le4\). Write the actual polynomial identity
\[
 B^2=UF+VG,\qquad \deg U=a,\quad\deg V=d.                              \tag{2}
\]
The cofactors lie in \((z,w)^2\). Indeed \(b>a\) here and the coefficients
in orders zero and one would be syzygies of \(f,g\) below their first
syzygy degree \(a+b\). For \(BD\in J\) the same statement follows by
first subtracting the constant Koszul syzygy. The cofactor \(V\) is nonzero
by coprimality. Comparison of orders two, three and four gives
\[
\begin{aligned}
 P^2&=fU_2+gV_2,\
 0&= fU_3+P U_2+gV_3+R V_2,\
 2PF_3&= fU_4+P U_3+F_2 U_2+gV_4+R V_3+G_2 V_2.                       \tag{3}
\end{aligned}
\]
Absent terms are zero.

Suppose \(V_2=0\). Then \(f\mid P^2\), so \(P\) vanishes at all
roots of \(f\) on \(L\). Hence \(V_3\) does too, by (3). Its degree in
\(x,y\) is at most one. With only one distinct root of \(f\), the order
of \(P\) there is at least \(\lceil a/2\rceil\ge3\), so the second
identity forces \(V_3=0\) also in that case. Now \(f^2\mid P^3\), so
\(U_2=P^2/f\) vanishes at every root of \(f\). The third identity forces
\(V_4=0\) since it is independent of \(x,y\). This contradicts \(V\ne0\).

The discriminant of \(V_2\) in \(z,w\) vanishes modulo \(f\) by the
first identity and \(\gcd(f,g)=1\). Its degree in \(x,y\) is at most
\(2(d-2)\le4<a\), so it vanishes identically. Unique factorization gives
\[
             V_2=h(Az+Ew)^2
\]
with \(A,E\) primitive of equal degree, either constants or independent
linear forms.

## Constant direction

Change \(z,w\) so that \(V_2=h z^2\). Modulo \(f\) we have
\[
                 p^2=gh,\qquad pq=q^2=0.
\]
At a root of \(f\) off \(h=0\), the element \(p\) is a unit so \(q\)
vanishes to full multiplicity. At a simple root of \(h\) that is also a
root of \(f\), the multiplicity in \(f\) is one, since \(p^2\) cannot
have order one. Again \(q\) vanishes to full multiplicity. Thus
\(q=0\) unless \(d=4\) and, absorbing scalars, \(h=l^2\) with \(l\)
linear and \(f=l^e f_0\), \(e\ge2\), \(l\nmid f_0\).

If \(e\ge3\) then \(p\) has order one at \(l\) and \(q\) has
order at least \(e-1\). Since \(\deg q=a-1\), a nonzero \(q\) must be
\(\gamma f/l\) with \(\gamma\ne0\). The \(zw^2\) coefficient of (3)
in order three gives
\[
                   0=3p q^2/f+g[zw^2]V_3\pmod f.
\]
The first term has order exactly \(e-1\ge2\), impossible for the second
unless its linear coefficient vanishes identically, which is also impossible.

For \(e=2\), both \(p,q\) vanish at \(l\), and \(q=\gamma f/l\)
if nonzero. Order three forces \(V_3=l C_3(z,w)\), and its \(w^3\)
coefficient, \(q^3/f+g[w^3]V_3=0\pmod f\), forces \(C_3(0,1)\ne0\).
Thus
\[
               V=l^2 z^2+l C_3(z,w)+V_4(z,w)
\]
is a cone over a plane quartic in \([l:z:w]\). At \([1:0:0]\) it has
one irreducible germ. A factorization into two nonunits would give both
linear parts multiples of \(z\), impossible from the nonzero \(w^3\)
coefficient. Its conjugate germ is distinct since its \(w^3\) coefficient
has opposite sign while its \(z^2\) coefficient agrees.

Let \(H\) be the irreducible cone factor carrying this germ, with vertex
\(\xi=V(l,z,w)\). Then \(H\nmid V'\). The cone \(H\) cannot contain
\(C\). In the original longitudinal coordinates its image in the projection
\([l:z:w]\) is a quartic, since the base-point-free three quartics on the
parameter line give a birational map. Indeed \(w/z=t^4\) in \(s=1\)
and \(l/z=\alpha t+\beta t^3\) has trivial stabilizer in \(\mu_4\).
The image misses \([1:0:0]\), so cannot equal the plane factor underlying
\(H\). Changing the basis \(z,w\) does not affect these conclusions.
On \(H\cap F\), (2) gives \(B=0\), hence \(F'=0\), and the conjugate
identity gives \(V'G'=0\). The components on \(G'=0\) would be in \(C\).
Thus \(H\cap F\) is supported on finitely many ruling lines through
\(\xi\), since \(H\cap V'\) is the intersection of coprime cones
with this vertex. There is no common surface component of \(F,H\) by
\(\gcd(F,B)=1\), and the intersection is pure. Restrict \(F\) to a general
ruling line of \(H\). All its roots are at the vertex. In a basis with first
vector the vertex and second a local lift of the plane direction the restriction
is a multiple of the \(a\)-th power of the second parameter. This polynomial
condition persists at the direction \([1:0:0]\), so \(f=F|_L\) vanishes
to order at least \(a\) at \(\xi\), contradicting \(e=2\).

## Moving direction and the Chow form on one ruling

Now \(d=4\) and \(V_2=\ell^2\) for the smooth quadric
\(\ell=Az+Ew\) with \(A,E\) independent linear forms. Substitute
\(Z=(z,w)=(-E,A)\). We have \(P(Z)=cf\) for a scalar \(c\).
Indeed over each local factor of the possibly nonreduced divisor \(f=0\)
on \(L\), use \(\ell\) as one of the two longitudinal linear coordinates.
The coefficient of \(\ell\) in \(P\) squares to the unit \(g\), and the
other coefficient is zero by the mixed term. Thus \(f\mid P(Z)\), and
degrees give the assertion. Consequently \(U_2(Z)=c^2 f\).
Evaluate the order-three identity at \(Z\), also after either first
derivative in \(z,w\). This gives divisibility by \(f\) of \(V_3(Z)\)
and its evaluated first derivatives. Their degrees are \(4,3<a\).
Therefore \(\ell^2\mid V_3\) by the double root test over \(k(x,y)\)
and primitivity, impossible for degree one in \(x,y\) unless \(V_3=0\).
Order four then forces \(f\mid V_4(Z)\), so \(V_4=0\). We have
\[
                  B^2=UF+\ell^2G.                                     \tag{4}
\]

On \(Q=V(\ell)\) consider the ruling lines
\(\Lambda_t:(z,w)=t(-E,A)\), with \(\Lambda_0=L\).
The surface \(F=0\) is smooth at every point of \(F\cap L\), since
\(P^2=g\ell^2\) there as binary forms and \(g\ne0\).
At these points \(B/\ell\) is integral on \(F\) by (4), hence regular by
smoothness, so \(B\in(F,\ell)\) locally. The same holds on \(F'\).
Thus \(F,F'\) cut the same divisor on \(Q\) near \(L\). Every integral
curve on the smooth quadric disjoint from \(L\) is a fiber of this ruling.
On the generic \(\Lambda_t\) it follows that
\(F=s(t)F'\) for a scalar \(s(t)\in k(t)^*\), with \(s(0)=1\).
The last equality follows by comparing any coefficient nonzero on \(L\).

At each point of the generic line lying on \(F\), lift \(s\) regularly
off \(Q\) using either \(-z/E\) or \(w/A\) for \(t\). Write locally
\(W=(F-sF')/\ell\). Squaring modulo each equation and using (4) and
its conjugate gives
\[
                  W^2=4s^2G\pmod F,\qquad W^2=4G'\pmod {F'} .
\]
Here \(\ell\) is regular modulo both equations by coprimality and (4).
Thus on the entire divisor of \(F\) on \(\Lambda_t\), including
multiplicities, \(G'=s^2G\). Binary resultants on this line satisfy
\[
 \operatorname{Res}(F',G')=s^{2a-b}\operatorname{Res}(F,G).
\]
On the other hand the entire cycles of the original and conjugate pairs
coincide. Their homogeneous Chow forms as binary line resultants are
proportional, and agree at \(L\), with the same fixed orientation.
The common restriction is nonzero at \(t=0\). Thus \(s^4=1\) and
\(s=1\). It follows that \(\ell\mid B\) in the polynomial ring.
Writing \(B=\ell H\) gives \(G=H^2\bmod F\). The polynomial \(H\)
is sign-even. The actual pair \((F,H)\) has sole support, contradicting
R-0084. This proves the claim.

## Comparison and outstanding cases

The proof requires precisely the two products in (1), not square-zero
of the whole nilradical. It does not prove that a half-length quotient
of a noncurvilinear Artin algebra has square-zero kernel. The previously
accepted bounds R-0072 and R-0177 apply in all degrees. For \(d>4\)
the cofactor may have genuinely higher-order terms, and the discriminant
test itself needs \(2(d-2)<a\). No unrestricted assertion follows here.

Mathematical inputs and comparisons in the current tree

* [quartic carrier exclusion](../../../results/quartic_carrier_exclusion.md) and [chow acm parity vanishing](../../../results/chow_acm_parity_vanishing.md)
* [spectral jacobian first jet bridge](../../../arguments/torus/spectral_jacobian_first_jet_bridge.md) §4
* [marked jet degree constraints](../../../arguments/torus/marked_jet_degree_constraints.md), especially the final comparison
* [marked pairing rao socle](../../../arguments/torus/marked_pairing_rao_socle.md), final wide-mate argument
* [chow source parameter geometry](../../../arguments/torus/chow_source_parameter_geometry.md), line resultant and cycle map
* [torus quotient movement bounds](../../../results/torus_quotient_movement_bounds.md) and [positive summand upper bound](../../../results/positive_summand_upper_bound.md)
* The determinant principle in Eisenbud–Schreyer, Resultants and Chow forms via exterior syzygies, introduction, pp. 2–3, https://arxiv.org/pdf/math/0111040
