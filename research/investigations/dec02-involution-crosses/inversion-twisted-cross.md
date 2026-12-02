# Inversion-twisted crossed cuts and their residual cycles

This continues the [fixed-cycle, norm, and endpoint comparison](fixed-chow-and-sign-cross.md).

## The inversion square and a nonzero twisted cross

Let \(\rho[z:x:y:w]=[w:y:x:z]\), so
\(\rho T_\lambda\rho=T_{\lambda^{-1}}\) projectively. It exchanges the
two endpoint planes, fixes \(q\) and \(t\), inverts
\(\eta=zy^2/(x^2w)\), and sends \(\omega_t\) to \(-\omega_t\).
It fixes the standard reduced quartic, not every translate or its
thickenings. Pairing a translated cycle with its image preserves the
spectrum and doubles the moment; the minus sign on the form exchanges
the two already oppositely oriented endpoint responses.

For an involution \(r\) of this kind, put \(W_r=[V(F,rG)]\).
If all pairs are proper the other corners are \(rZ\) and \(rW_r\).
The two partial products have cycles \(Z+W_r\), \(Z+rW_r\);
the full product has \(Z+rZ+W_r+rW_r\). Here the crossed pairs can
meet the projection center, unlike for \(\tau\), since \(r\) swaps
its binary coordinates. Use ordered endpoint residues only with the
extra center-disjointness condition. It holds over the nonvanishing
locus of the central resultant. For \(r=\rho_\lambda=T_\lambda\rho\),
the central map is a scaled inversion; this open is nonempty unless a
coordinate root of the first row is the swap of a coordinate root of
the second. Indeed, non-coordinate root coincidences exclude only
finitely many scales, while coordinate coincidences persist at all
scales.

Every \(\rho_\lambda\) acts identically on the set of translated
curves, even when it varies on the source. If one crossed pair is
proper, the possible translated curves for all the proper crosses
form a fixed finite list: they are the translates in
\(V(F)\cap\rho V(G)\) as tested on the set of translated curves, and
each appears in any one proper cross. If the generic cross were
entirely translated, its Chow cycle would be constant on the connected
center-free parameter open (a finite set of possible cycles, of fixed
degree, is closed). But \(\rho_{-\lambda}=\tau\rho_\lambda\); applying
\(\tau\) to the second row alone reverses its first normal jets relative
to its central restriction. By the
[first-jet residue formula](../../arguments/torus/spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets),
the scalar mixed trace \(\Theta(\lambda)\) is odd. Thus a nonzero
value at any admissible scale proves that the generic cross has
residual support. No negative sign is forced by inversion alone.

**An explicit control.** Take the reduced binomial quartet cut by
\(P=x^4-z^3w,\ Q=y^4-zw^3\). Put
\[
 A=P+2Q,\qquad B=P+Q,\qquad
 F=A^2+zx^3B,\qquad G=B^3+zx^3F .
\]
The pair has type \((8,12)\) and ideal \((F,B^3)\).
Reduction modulo \(B\) gives \(F=A^2\), so Cartier addition gives six
times the reduced quartet as its entire cycle. Its first equation and
second equation have no first \(w\)-jets at the center, hence the
original trace vanishes also by the first-jet formula.

Set \(a=x^4+2y^4,\ b=x^4+y^4,\ a^\rho=2x^4+y^4=3b-a\).
At \(\lambda=1\), the binary equations of \((F,\rho G)\) are the
coprime \(a^2,b^3\), and the normal determinant of that crossed pair
is
\[
 x^3y^3 b(a^\rho)^2\equiv-6x^3y^3ab^2\pmod{(a^2,b^3)}.
\]
The ordered binary Jacobian is \(-96x^3y^3ab^2\) and its residue is
the length \(96\). Consequently
\[
 \Theta(1)=6,\qquad \Theta(-1)=-6.
\]
For general \(\lambda\ne0\), write \(c=\lambda^8,\ d=1-2c\).
With the pullback convention \(\rho_\lambda G=G\circ(T_\lambda\rho)\)
and after rescaling the second row by its central scalar, the binary
equations are \(a^2,b_\lambda^3\), with
\(b_\lambda=cx^4+y^4\); hence the admissible open is \(d\ne0\).
The normal determinant is
\(\lambda^{-1}x^3y^3b(2cx^4+y^4)^2\).
Substituting \(b=((1-c)a-b_\lambda)/d\) and
\(2cx^4+y^4=(ca+(1-4c)b_\lambda)/d\) gives
\[
 \Theta(\lambda)=\lambda^{-1}
 \frac{(1-c)(1-4c)^2-2c(1-4c)}{(1-2c)^4}.
\]
Indeed only the coefficient of \(ab_\lambda^2\) survives, and the
binary Jacobian is \(96d\,x^3y^3ab_\lambda^2\).
This gives an actual source and a moving crossed family, not just a
formal freedom of the first jets.


For this control one can also identify the translated and residual
parts. If a translate is contained in \(F=0\), its even and odd parts
vanish separately by intrinsic sign invariance. The odd part
\(zx^3B\) then forces \(B=0\) on its dense orbit, and the even part
forces \(A=0\). Thus the only possible translates are the original
quartet. They all occur in the cross: \(\rho_\lambda\) preserves that
quartet as a set. At their generic points, the first normal forms of
\(F\) and \(\rho_\lambda G\) are units times \(P+Q\) and
\(cP+Q\), respectively. To see the latter, write
\(\rho_\lambda G=(\rho_\lambda B)^3+
(\rho_\lambda(zx^3))(\rho_\lambda F)\); the linear term of
\(\rho_\lambda F\) is a unit times \(\rho_\lambda B\), and
\(\rho_\lambda B=\lambda^4(Q+cP)\).
For \(c\ne1\) these lines are distinct, so the translated part is the
reduced quartet and the residual degree is \(96-16=80\). Its
contribution to the mixed trace is exactly \(\Theta(\lambda)\),
since the reduced quartet is balanced. The nonconstant rational
function therefore detects actual variation of the residual cycles
on this open, not merely variation of a presentation of one cycle.

The operation itself is presentation-dependent. Replacing \(G\) by
\(B^3\) leaves the original ideal \((F,G)\) unchanged but makes the
crossed first-jet trace identically zero: the conjugate of \(B^3\)
has no first normal jets. The comparison must retain the two actual
rows, not just the ideal. This is why a parity average of crossed
values is not a canonical invariant of the original Chow point.

## What to retain from the comparison

The useful difference between the two involutions is exact. Negation
fixes each translate and reverses one crossed trace; inversion can move
a translate within its spectral fiber. The twisted inversion family
makes the crossed trace vary while fixing the candidate translated
support. For a hypothetical one-mark source the sign cross has a
nonzero required residual sum on both endpoint planes; near a smooth
non-eigen conormal it cannot discharge that sum at the marked point.
The new control shows why the other intersections cannot simply be
discarded or averaged away. A further comparison would need to use
the same actual source to identify the residues of the off-endpoint
cuts or to constrain the higher-contact branches. It should distinguish
the original trace from the crossed, presentation-dependent traces,
and should not infer a fixed-support degeneration from a cycle identity.

The proof uses the existing ordered residue transformation and
Jacobian–trace identities, not a new duality theorem. The concrete
example, endpoint contact deductions, and the distinction between
fixed fibers and arcs are available for review independently of any
claim about the general CI image.
