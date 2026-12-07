# Endpoint duality and two arithmetic collision controls

The [positive-characteristic constructions](positive_characteristic_constructions.md)
own the equations and degree sets. This note compares what their endpoint
schemes and normal layers retain. It does not propose a new scalar obstruction.

## The resolved marks in the quartic Frobenius family

Use \(y^4=zw^3\), \(x^N=z^{N-i-j}y^iw^j\), \(3i+4j=N\), with
\(N=p^e\) in the special fiber. In \(w=1\), put \(r=y\). Then \(z=r^4\)
and \(x^N=r^{3N}\); the chart retaining \(U=x/r^3\) gives \(U^N=1\)
on the exceptional cut. At the other end, set \(z=1\) and retain
\((y/x^3,w/x^4)\). On the marked torus these equal
\((\lambda^3,\lambda^4)\) with \(\lambda^N=1\); the inverse is the ratio
of the two coordinates. In each case cancellation of the longitudinal
parameter gives the indicated finite flat chart (it is monic in the
root coordinate), so the exceptional cut is that of the strict transform.
In characteristic zero there are \(N\) reduced points. In characteristic
\(p\) there is one length-\(N\) point, and its nilpotents persist on the
strict transform. This separates genuine thickness from the incidence
of distinct sheets at an endpoint.

As a control on the same family in characteristic zero, allow arbitrary
nonzero root labels in the equation on the normalized parameter chart.
The coefficient of \(x^{N-j}v^j\) in the monic root polynomial must
vanish when \(j=1,2,5\) and \(j\le N\): those powers of \(v\) cannot be
supplied by monomials in \(v^3,v^4\). Conversely all remaining degrees
\(j\) can be homogenized since \(j=3i+4j'\) implies \(j-i-j'\ge0\).
On the diagonal the first missing coefficient is \(-Nq\), where \(q\)
is the common nonzero root. This explains the failure to lift the
single thick exceptional mark in this particular presentation, not
universal first-moment vanishing.

## Duality distinguishes extension data from the layer degrees

For a primitive algebra \(k[[r]][\epsilon]/\epsilon^N\), ordinary trace
is \(N\) times restriction to the reduced branch; the perfect pairing
extracting the \(\epsilon^{N-1}\)-coefficient still recovers reduced
restriction by multiplication with \(\epsilon^{N-1}\).
In the characteristic-three \((3,4)\) example, the smooth equation
used to eliminate a coordinate switches at the two endpoints.
The nilpotent parameters \(w-x^4\) in \(z=1\) and \(x-y^3\) in \(w=1\)
are related modulo their squares by \(2x^{-7}\) along the curve:
\((x/w)-(y/w)^3=x(w-x^4)(w+x^4)/w^3\) in the first chart.
Thus the top layer is \(O_{\mathbf P^1}(-14)\), as in the
[primitive triple calculation](../quartic_specialization_and_symbols.md#characteristic-three-primitive-triple).

At the cuspidal endpoint of the quartic Frobenius family put
\(R=k[[v^3,v^4]]\), \(S=k[[v]]\), and \(\epsilon=x-v\). The monic basis
embeds \(A=R[x]/(x^N-v^N)\) into \(B=S[x]/(x^N-v^N)\).
The extension adds length \(3N\) there, independently of characteristic
for the same integral binomial, because \(S/R\) has length three.
In the Frobenius fiber \(B=S[\epsilon]/\epsilon^N\), and the top layer
is \(A\cap S\epsilon^{N-1}\).
The expansion
\(\epsilon^{N-1}=\sum_{j=0}^{N-1}x^j v^{N-1-j}\) shows that its
coefficient ideal is the conductor \((R:S)=v^6S\): the tested powers
generate \(S=R[v]\) as an \(R\)-module since \(v^N\in R\).
This proof of the conductor identity works for any such monogenic
finite birational extension. At the smooth end the normal parameter
is \(\epsilon/v^4\). The top layer therefore has degree \(-4N-2\),
in agreement with CI adjunction.

Put \(P_i=A\cap\epsilon^i B\). In the first embedded double
\(A/P_2\), the geometric map \((v,x)\mapsto (v^3,v^4,x)\) identifies the
tangent of the mark \(x=v\) and the first normal \(x\)-direction at the
cusp. Thus the coefficient of \(\epsilon\) at \(v=0\) in any lift of
\(v\) is \(1\), and in any lift of \(1\) it is \(0\).
An \(R\)-linear splitting would give every lift the form
\(h(v)+c(v)h(v)\epsilon\), because over the fraction field the
second coordinate of a section is multiplication by one scalar.
The lift of \(1\) makes \(c(v)\) regular, contradicting the coefficient
required for \(v\). This nonsplitting is a tangent-collapse phenomenon,
not the Frobenius descent mechanism.

Over \(R\), the monic algebra \(A\) has perfect coefficient-of-\(x^{N-1}\)
duality. Dualizing the first-double extension gives the last-two-layer
extension; the corresponding annihilator is \(P_{N-2}\), as is seen over
the fraction field and then by torsion-freeness. Dualizing is exact on
these maximal CM \(R\)-modules, and biduality preserves nonsplitting.
For direct bookkeeping, the coefficients of
\(f\epsilon^{N-2}+g\epsilon^{N-1}\) in the monic basis are
\(v^k g+k v^{k-1} f\) for \(0\le k<N\), omitting the second term at zero.
Testing the gaps \(1,2,5\) gives \(f\in v^4S\) outside characteristic three
and \(f\in v^3S\) in characteristic three, with \(g_3=-2f_4,\ g_4=-f_5\).
The first normal layer has coefficient ideal \(v^2S\) or \(v^3S\),
respectively, from the first normal terms of \(x^3-v^3\) and \(x^4-v^4\).
The exponents complement each other to six; the extension contains
information not present in those exponents alone. This is consistent
with the [limits of bare perfect pairings](../torus/residue_cycle_and_scheme.md).

## The endpoint pairing and its global relations

In characteristic zero, in the first transverse chart take \(r=x/z\).
Write the reduced branches as \(y/z=U_i r^3,\ w/z=V_i r^4\) with
generic lengths \(n_i\). To test whether the branch differential with
coefficients \(n_i\gamma_i\,dr/r^d\) extends in the dualizing sheaf of the
reduced union, it suffices to test the residue against ambient monomials.
The coefficient vectors of extending functions through order \(d-1\)
are generated by evaluations of \(U_i^j V_i^k\) with \(3j+4k<d\).
Thus the exact conditions are
\[
 \sum_i n_i\gamma_i U_i^j V_i^k=0\quad(3j+4k<d).
\]
Use the reversed chart at the other endpoint. Finite duality identifies
this module with the part of the CI's dualizing sheaf killed by the
nilradical, not with the whole dualizing sheaf. In R-0089 the two branches
first separate at weight four; the contrast \((4,-6)\) with weights
\((3,2)\) passes at pole order four but not five. The coordinate traces
of the longitudinal pencil already vanish on each translated branch
separately; see the [pencil calculation](../torus/longitudinal_plane_pencil_endpoints.md).

For one reduced support the top module gives no cancellation between
branches. It nonetheless has explicit homogeneous relations. In a
hypothetical \((a,b)\) CI, adjunction identifies the nilradical
annihilator with \(\omega_C(4-a-b)\). In ambient degree \(a+b-3\) its
sections correspond to \(s^2,st,t^2\); let their homogeneous lifts be
\(A_0,A_1,A_2\), which exist by the ACM property of the CI. In degree
\(a+b-2\), its five independent linear relations are
\[
 xA_0-zA_1,\quad xA_1-zA_2,\quad yA_0-xA_2,\quad
 wA_0-yA_1,\quad wA_1-yA_2.
\]
Each belongs to the actual ideal \((F,G)\). These follow by multiplication
on \(C\), and are formal consequences of adjunction, not additional
obstructions. The [quartic pencil classification](../torus/quartic_chow_pencils.md)
and [marked pairing](../torus/marked_pairing_rao_socle.md) retain the
two-branch realization work; in the doubled case the nilradical equals
its own annihilator. The [saturated-layer theorem](../../results/saturated_complementary_pairings.md)
explains which complementary multiplication pairings hold under a
coprime generic initial-CI hypothesis. It does not identify the gluing of
the ordinary powers or eliminate noncurvilinear initial algebras.

## The quartic–quintic collision has a moving second normal jet

Use the actual integral [R-0089 pair](../../results/quartic_quintic_nonzero_first_moment.md),
whose cycle goes from \(3[C_+]+2[C_-]\) to \(5[C]\) at two while the
normalized first moment stays nonzero. In \(z=1\) put
\(x=r,\ y=r^3U,\ w=r^4V,\ T=r^5\). Then the first divided equation is
\[
 f=(U-1)+T(U^2-V^2)-T^2V(U^3-V^2).
\]
The ideal off \(r=0\), near the endpoint where \(1-TU^2\) is a unit,
may be generated by \(f\) and
\[
 \bigl((U-V)-T(U^3-V^2)\bigr)(U^3-V^2)^2,
\]
by the actual congruence in R-0089 with \(a_0=r(1-TU^2)\).
At \(r=0\) these give \(U=1\) and \((1-V)(1-V^2)^2=0\).
They form a regular sequence after adding \(r\) at the marked points,
so \(r\) is regular in their quotient and this is the strict-transform
cut, not a cut of an unsaturated pair. Reversing coordinates fixes
\(F\) and negates \(G\), giving the opposite cut.

At two, write \(u=U-1,\nu=V-1\). The linear \(u\)-coefficient at the mark
is \(1+T^2\); the implicit equation gives no \(\nu\) term and
\(u=T\nu^2/(1+T)\bmod\nu^3\).
The remaining equation is a unit times \(\nu^5\) in the completed endpoint
chart, by generic length and the special cut. Thus the endpoint scheme
lies in \(U=1\), but the actual marked scheme leaves it at second normal
order. In characteristic zero at \(V=\sigma=\pm1\), the coefficient of
\(V-\sigma\) in \(U-1\) is
\((2\sigma T-2T^2)/(1+2T-3\sigma T^2)\); its first-order normal motion
disappears at two. No claim is made at poles of these local frames.
This comparison sees more than both resolved endpoint cuts or the first
normal direction. The [half-turn overlap bound](../../results/torus_quotient_movement_bounds.md)
is a separate all-degree constraint on motion for a hypothetical
characteristic-zero singleton, not a claim that all thickenings have
this same normal form.
