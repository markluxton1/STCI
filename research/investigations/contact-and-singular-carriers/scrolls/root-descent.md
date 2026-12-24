# When the conductor on the marked curve contributes no gaps

Provisional argument for independent verification. The ambient field is algebraically closed of characteristic zero. The point here is to remove the finite exceptional set in the existing [conductor power semigroup](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/conductor_power_semigroup.md) in actual generically singular sectors. Its general criterion for the existence of a power is already [STCI-R-0003](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/fixed_carrier_conductor_criterion.md).

## A homogeneous descent test

Let \(X=V(F_a)\) be integral and contain the fixed smooth quartic \(C\). Let \(W\) be a rational section of \(\mathcal O_X(t)\) regular at the generic points of all curves on \(X\) other than \(C\). Suppose for \(k\ge0\) that
\[
 \mathcal I_C^k W\subset \mathcal O_X(t)
\]
at the generic point of \(C\). Here the power is the ordinary sheaf power on projective space, restricted by taking its image on \(X\). By the \(S_2\) property of the integral hypersurface the inclusion holds everywhere, applying extension to the product with each local generator. Thus multiplication gives a global homomorphism \(\mathcal I_C^k\to\mathcal O_X(t)\).

For \(k=0\) the section is regular. For \(k>0\), applying \(\operatorname{Hom}_{\mathbf P^3}(\mathcal I_C^k,-)\) to the hypersurface sequence gives the obstruction to lifting this map in
\[
 \operatorname{Ext}^1_{\mathbf P^3}(\mathcal I_C^k,\mathcal O(t-a))
 \simeq \operatorname{Ext}^2_{\mathbf P^3}(\mathcal O_{C_k},\mathcal O(t-a))
 \simeq H^0(C_k,\omega_{C_k}(4+t-a)),\quad C_k=V(\mathcal I_C^k).
\]
The first identification uses the vanishing of intermediate line-bundle cohomology on projective three-space. The second is Serre duality, or the local-to-global spectral sequence and the codimension-two Cohen–Macaulay property of \(C_k\). In fact its filtration quotients are \(\operatorname{Sym}^j N_C^*=\mathcal O_{\mathbf P^1}(-7j)^{j+1}\) for \(0\le j<k\). The obstruction vanishes exactly when \(W\) is regular. Indeed a lift is multiplication by a global section of \(\mathcal O(t)\), by extension from the complement of codimension two, and that section represents \(W\) by restriction to a dense open. Conversely each regular section on the hypersurface lifts by the same cohomology vanishing.

By Serre duality on \(C_k\), the dual obstruction space is \(H^1(C_k,\mathcal O_{C_k}(a-t-4))\). Its filtration quotients have parameter-line degrees \(4(a-t-4)-7j\), all at least \(-1\) if \(4(a-t)>7(k+1)\). Thus
\[
 \boxed{\quad 4(a-t)>7(k+1)\quad\Longrightarrow\quad W\text{ is regular on }X.\quad}          \tag{1}
\]
No smoothness of \(X\) along \(C\) occurs in this implication. This bound uses the given embedding. The inputs are [the conormal calculation](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/quartic_conormal_characteristic_jump.md), [projective-space cohomology](https://stacks.math.columbia.edu/tag/01XS), and [Serre duality](https://stacks.math.columbia.edu/tag/0E31).

When \(\sigma=a-t-4\ge0\), this obstruction lies in precisely the dualizing-section space of [the proposed marked-plane potential](../projection/hyperplane-potential.md), with last ambient order at most \(k-1\). The obstruction class is killed by \(F\), since the connecting map above is followed by multiplication by \(F\). One must still test whether the specific marked root gives zero there. The vanishing estimate (1) does not depend on the proposed theorem.

## The actual conductor threshold for smooth branches

Suppose the formal transverse branches of \(X\) over the geometric generic point are distinct smooth graphs \(z=f_i(u)\), \(1\le i\le p\), as in [the branch calculation](../projection/potential-branches.md). Put \(S_i=\sum_{j\ne i}v_u(f_i-f_j)\). Let \(W\) be a section upstairs on the normalization whose divisor has full inverse support over the quartic, and assume actual descent at all codimension-one points other than \(C\), including the full artinian conductor test. It is a rational section downstairs. Write \(n_i\) for its positive valuation along branch \(i\). Then
\[
 k=\max(0,\max_i(S_i-n_i))
\]
suffices in (1). Indeed the products of order \(k\) have values on the branches of valuations at least \(S_i\), so Lagrange interpolation produces a regular element in the completed local ring. This membership descends by faithful flatness from completion and the splitting extension. In more detail, for a rational section write it as a ratio with a nonzero denominator downstairs. After flat extension the denominator remains a nonzerodivisor, and membership is membership of the numerator in the extended principal ideal of that denominator. The same argument applies to the products.

### Irreducible generic initial form

Suppose the order-\(p\) normal form of the integral carrier is irreducible over \(k(C)\), with \(p\ge2\). There are \(p\) simple conjugate tangent directions, \(S_i=p-1\), and one arithmetic branch of residue degree \(p\) and ramification order one for the marked ideal. The last assertion follows equivalently by blowing up the ordinary multiple point in the transverse plane and using the unramified splitting roots. For the degree-\(t\) section above, all \(n_i=n\) and the projection formula gives \(4pn=at\). There is no quadric factor and \(a\ge3p\). Thus \(n\ge3t/4\). If \(k=p-1-n>0\), then
\[
 4(a-t)-7(k+1)=4a-7p+7n-4t\ge5p+5t/4>0.
\]
Hence **every** such section that descends away from the marked curve also descends across it. This result imposes no line ruling or smoothness of the global direction curve.

On the unique positive normalized ray, let \(t_0\) be the least degree giving a divisor relation, and \(d\) the order of the full off-\(C\) conductor-unit class of its section. If either is infinite there is no mate. Otherwise the mate degrees are exactly the multiples of \(t_0 d\). This follows from the one-ray criterion and the vanishing just proved, including the necessity of full inverse support. The conclusion extends the no-gap conclusion for generically regular carriers to this singular class.

The argument actually covers a larger class. With distinct smooth branches and all \(n_i=at/(4p)\), it suffices that \(7(1+\max_i S_i)\le4a\). With arbitrary \(n_i\) the direct test above uses each \(S_i-n_i\) separately. No assertion about arbitrary singular plane branches follows from the graph interpolation formula.

### Line-ruled first carrier

For the one-section scroll of [the ruling reduction](ruled.md) the section on the incidence surface has degree \(t\) and divisor \(tD_x\). Write \(t_0\) for the torsion order of its quotient line \(L\), and \(d\) for the order of the full off-\(C\) conductor-unit class of the resulting degree-\(t_0\) section, with both orders allowed to be infinite. Existence implies finiteness. Conversely if testing a candidate scroll from the coordinate construction, require it to have exactly the stated full inverse support and \(r\ge2\) distinct rulings over a general mark. The incidence map is then its finite normalization. A positive-dimensional inverse fiber would force all lines to pass through one point, incompatible with \(r\ge2\). Thus the full fixed-carrier criterion applies.

Assume the two orders are finite and put \(t=t_0d\). All possible mates are multiples of this degree, and every multiple at least \(S=\max S_i\) is a mate by the conductor threshold above, since \(n_i=t\). Here \(S\le2r+1\) by the Plücker contact estimate. Every actual mate has degree at least \(3r+1\) by [the order bound](ruled-thick.md) and [the strict slope](../review/ruled/strict-slope.md).

Suppose \(t<S\). The first positive multiple of \(t\) at least \(S\) is at most \(S+t-1\le2r+t\), hence \(t\ge r+1\). For \(r=2\), the additional possibility \(t=3\) is impossible because \(S\le5\) and six would be a mate. Thus \(2r+3t>14\) in every case. With \(k=S-t>0\),
\[
 4(4r-t)-7(k+1)\ge 2r+3t-14>0.
\]
Consequently (1) gives descent in degree \(t\), contradicting \(t<S\le2r+1\). Thus \(t\ge S\), \(t\ge3r+1\), and the exact degrees on the scroll are **all multiples of \(t\)**.

The only periods in this conclusion are the quotient-line torsion and actual conductor unit orders off the marked curve. In particular small orders there cannot be rescued by an arbitrarily large generic conductor gap on \(C\). The open constructive problem is to produce a scroll with full inverse support and finite off-curve descent satisfying these bounds. The local algebra of a split conductor can allow arbitrarily large reduced phase order and gives no such example by itself.

## Both primitive periods are forced by an integral full exceptional cut

Assume the full scheme of common zeros of the two normal symbols is an integral divisor of class \((d,e)\), with \(e\ge2\), as in [R-0153](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/integral_exceptional_cut.md). Then the two orders equal \(e\). Each initial form is irreducible over \(k(C)\), and the first symbol is its integral horizontal equation times a base multiplier of strictly positive degree \(4a-7e-d\). Likewise for the second. In particular each equation is integral. Indeed every positive-degree factor must contain \(C\), by intersecting it with the other equation, and hence any nontrivial factorization would factor the generic initial form.

First observe a useful fact that only needs one irreducible initial form of order \(e\). Every degree-\(t\) mate of order \(q\) to that carrier has \(q\ge e\). In fact its contact on each of the conjugate branches is \(at/(4e)\), which is strictly larger than \(q\) by \(a\ge3e\), \(t\ge3q\). Its initial form thus vanishes at all \(e\) branch directions. Consequently every mate has degree \(t\ge3e\).

Let \(S\) be the normalization of the first carrier, \(H\) the pullback of the hyperplane class, and \(\Gamma\) its unique reduced prime over \(C\). There are no isolated extra points by the actual mate. With
\[
 g=\gcd(a,4e),\qquad
 \Delta=(a/g)[\Gamma]-(4e/g)[H]\in\operatorname{Cl}(S),
\]
let \(c\) be the order of \(\Delta\), and let \(j\) be the order of the full off-\(C\) conductor-unit class of the upstairs section in degree \(4ec/g\). Existence guarantees both are finite. The exact least mate degree is \(t=4ecj/g\) by the preceding proof. Moreover
\[
 \boxed{\quad b=t,\qquad cj=\frac{b\gcd(a,4e)}{4e}>1.\quad}              \tag{5}
\]

To see the first assertion, every mate is a power of the degree-\(t\) mate \(W\) modulo \(F\), up to a nonzero scalar. This follows by comparing the divisors on the proper normal surface \(S\), as their exponents lie on the single ray. If \(b=lt\) with \(l>1\), the power has normal order at least \(2e\). Thus \(G=\lambda W^l+FP\) gives \(\sigma_e(G)=P|_C\sigma_e(F)\). This forces a common vertical component from the positive-degree multiplier of \(F\), impossible for the integral cut.

Suppose \(cj=1\). Then \(3e\le b=4e/g\), so \(g=1\), \(b=4e\). In this case the strict cycle identities of R-0153 give
\[
 n=a-e,\qquad d=3e(a-3e)/(a-e).
\]
Integrality of \(d\) implies \((a-e)\mid 6e^2\), hence \((a-e)\mid6\) by coprimality. Since \(a-e\ge2e\ge4\), we would have \(a-e=6\) and \(e=2\) or \(3\), contradicting \(\gcd(a,e)=1\). This proves (5).

The two sides can be exchanged, irrespective of their degree ordering. Hence **each** carrier of such a pair needs nontrivial torsion in this specific normalized divisor class or nontrivial finite conductor-unit order away from \(C\). In particular a candidate that is normal off \(C\) with torsion-free normalization class group cannot occur on either side. A nontrivial order in the unit quotient still requires the full unit condition, including the nilpotent part. The two integers in (5) are constraints on the very same carrier and its actual normalization. They do not force independent choices of arbitrary classes.
