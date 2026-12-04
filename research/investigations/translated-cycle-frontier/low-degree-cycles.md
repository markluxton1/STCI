# Low-degree translated-cycle classifications

Work over an algebraically closed field of characteristic zero. Translates
are \(C_{U,V}=[s^4:s^3t:Ust^3:Vt^4]\), with \(U,V\ne0\).
These are candidate results for independent review.

## Invariant degree types

An intrinsic-torus-invariant proper homogeneous CI with entire translated
cycle exists in bidegree \((a,b)\) exactly when \(a,b\in\langle3,4\rangle\)
and at least one is divisible by four.

Indeed, choose two eigenform generators of weights for \((0,1,3,4)\).
Their restrictions to the disjoint line \(z=w=0\) are coprime monomials,
hence pure powers \(x^a,y^b\) after orienting the degrees. A generator
cannot have a plane factor: the other generator would intersect it in
a plane curve, whereas no translate is planar. A term of the first
generator not involving \(x\) therefore gives \(a\in\langle3,4\rangle\);
reverse for \(b\). The disjoint line \(x=y=0\) forces one of the weights
\(a,3b\) to be divisible by four. Conversely write \(a=4d,\ b=3i+4j\)
and use
\[
 F=x^a-z^{3d}w^d,\qquad G=y^b-x^iz^jw^{b-i-j}.
\]
On \(zw\ne0\) these force \(xy\ne0\) and give
\(V^d=1,\ U^b=V^{b-i-j}\). There are \(db=ab/4\) distinct
translates; on \(zw=0\) the only points are the two endpoints.
This proves properness and the full reduced cycle.
[Generator lifting](../../results/torus_eigenvector_generator_lifting.md).

## The quartic–quintic profile (4,1) is empty

The [existing reduction](../../arguments/torus/chow_quintic_mate_partitions.md#3-the-characteristic-zero-frontier)
leaves \((3,2)\) and \((4,1)\) on the opposite pair
\(C_\pm=C_{1,\pm1}\). Thus write the putative carrier
\(F=H_UL+H_hM+\lambda D\), where
\[
 H_U=z^2y-x^3,\qquad H_h=y^3-xw^2,\qquad D=x^2y^2-z^2w^2.
\]
Link off the reduced union \(Y=C_+\cup C_-\) in the putative
\(4C_++C_-\). The branch contact length is four at each end, so
\(p_a(Y)=7\). Liaison gives a pure triple \(R\) on \(C_+\) of genus
\(17\), since \(p_a(R)-p_a(Y)=(4+5-4)(12-8)/2=10\).
It is generically curvilinear: on \(Q_+\) the quartic restricts to one
copy of \(C_+\) plus the \((3,1)\) residual, which cannot contain
the \((1,3)\) curve. The quadric then gives a uniformizer at the
generic point of \(C_+\) on \(F\).

The first torsion-free ordinary conormal layer of \(R\) is a quotient
\(\mathcal O(-7+d)\) of the balanced conormal, with \(d\ge0\).
The next torsion-free layer is its square: the ordinary graded algebra
is generated in degree one, and its torsion-free layers have rank one
in degrees \(0,1,2\). With total ordinary torsion length \(\tau\), the
genus is \(19-3d-\tau\), so \(d=0\). As \(F\in I_R\), its first
symbol has constant direction in the balanced frame.
[Normal-layer genus](../../arguments/normal-geometry/curvilinear_genus_and_defects.md#3-curvilinear-generic-algebra-the-bundle-part-is-forced).

In \(z=1,\ x=t\), set \(a=y-t^3,\ b=w-t^4\). In the frame
\((b-\frac32ta,a)\) the coefficients of the first symbol are
\(-2t^5 M|_{C_+}-2\lambda t^4\) and \(L|_{C_+}-\lambda t^5\).
Neither coefficient can vanish identically without making \(F\)
reducible. Proportionality restricts both to powers \(t^4,t^5\).
Thus \(L=\delta w,\ M=\alpha z,\ \alpha\delta=-\lambda^2\),
with all three constants nonzero. Scaling and the intrinsic torus
normalize \(F=wH_U-zH_h+D\).

At \(p_0\) the affine equation is
\(w(y-t^3)-y^3+(t-1)w^2+t^2 y^2\).
Its transverse Hessian in \(y,w\) is nonsingular. The formal critical
section has \(y=t^3+O(t^5),\ w=-2t^5+O(t^6)\), so the critical value
starts with \(t^8\). The formal Morse lemma gives an \(A_7\) equation
\(uv=\mathrm{unit}\cdot t^8\), with transverse linear coordinates at
\(t=0\) proportional to \(w,y-w\). The strict branches have orders
\((4,4)\) in \(u,v\) and meet the middle exceptional transversely, at
different points (their leading \(w/t^4\) are opposite). This is the
fourth \(t\)-chart of the successive point blowups. The end entry of
the middle column of the inverse \(A_7\) Cartan matrix is \(1/2\).
Orthogonality to the exceptional chain would therefore give coefficient
\(5/2\) in the pullback of \(4C_++C_-\), impossible for the Cartier
divisor of the quintic mate.
[Mumford numerical pullback](https://www.numdam.org/articles/10.1007/BF02698717/).

Hence the characteristic-zero \((4,5)\) cycle image is exactly the
known \((3,2)\) orbit. This does not classify its realizing ideals.

## No quartic carrier for the balanced binomial pairs

These are a different support: scale \(y\) so the pair is \(C_{\pm1,1}\).
No common quadric exists and its only common cubic, \(H=zy^2-wx^2\),
contains the disjoint line \(z=w=0\). The quartic space is
\[
 HS_1+\langle D,\ x^4-z^3w,\ y^4-zw^3\rangle.
\]
If the first binomial occurs, it is an irreducible extreme weight.
Regular initials preserve the cycle, giving a mate on that binomial.
In \(z=1,\ w=x^4\) a degree \(b=m+n\) mate must then equal a scalar
times \((y-x^3)^m(y+x^3)^n\). The first two coefficient slots cannot
contain \(x^3,x^6\), respectively (available exponents in slot \(j\)
are \(i+4k\) with \(i+k\le j\)). This would give both \(m-n=0\)
and \((m-n)^2=m+n\). Reverse to exclude the other extreme.
The remaining carrier is \(F=HL+\lambda D\), with \(L\ne0,\lambda\ne0\)
since a factor of degree at most two cannot carry a subcycle.
[Initial sequence lemma](../../arguments/torus/chow_realization_moment_separation.md#3-cycle-preserving-regular-initial-sequences).

The line \(T=\{y=w=0\}\) is on \(F\). A degree-\(b\) mate restricts
to order exactly \(b\) there at \(p_0\). By reversal choose
\(L=\alpha z+\beta x+\gamma y+\delta w\) with \((\alpha,\beta)\ne(0,0)\).
If \(\alpha\ne0\), the cut \(w=0\) is locally \(y^2\) times a unit,
giving intersection length \(2b\), while \(w\) cuts each branch to
order four, giving \(4b\).

If \(\alpha=0,\beta\ne0\), the first blowup has a double exceptional
line, with singular directions given by \(y^2(\beta x+\gamma y)\).
The simple direction is a node; in the \(x\)-chart the strict equation is
\[
-(\lambda+\delta x^2)W^2+(\delta xY^2-\beta x^2-\gamma x^2Y)W+
(\beta x+\gamma xY+\lambda x^2)Y^2,\quad y=xY,\ w=xW.
\]
Blow up its double direction. The second double line has singular
directions \(xY^2=0\). In the \(Y\)-chart \(x=YX,\ W=YV\) the simple
direction has node quadratic \(-\lambda V^2+\beta YX\); the first and
second double lines meet its new exceptional at distinct points.
In the \(x\)-chart \(Y=xU,\ W=xV\), the leading terms are
\(-\lambda V^2-\beta xV+\beta xU^2\), with any other cubic terms
divisible by \(V\) or \(x^2\) and not affecting the next exceptional or
node quadratic. Blow up again. In \(U=xJ,\ V=xK\), the exceptional
lines are \(K=0,-\beta/\lambda\); the two branches and \(T\) meet
\(K=0\) transversely at \(J=1,-1,0\). In \(x=UX,\ V=UW\) the
remaining node has quadratic \(-\lambda W^2-\beta XW+\beta UX\);
the two lines and the second double line have distinct tangent
directions there. After resolving the nodes the \(D_7\) graph has a
long arm consisting of the first node exceptional, first double line,
second node exceptional, second double line, and then the central
vertex; the two final lines are its fork leaves. The occupied
leaf's inverse-Cartan column in this order and then the two leaves
is \((1/2,1,3/2,2,5/2,7/4,5/4)\).
The pulled-back mate restricts on strict \(T\) to order \(7b/4\), since
its only contact there is with the occupied leaf. This contradicts \(b\).

Thus any CI supported on either binomial pair has both degrees at least
five, even with unequal multiplicities. The first equal-weight type
left is \((5,8)\), because \(8\mid ab\).

## The invariant (6,8) case on the binomial pair

The first admissible invariant degree type for this equal-weight pair is
\((6,8)\). Reverse if necessary so the octic has pure \(x^8\) and the
sextic pure \(y^6\). Their torus equations in \(U,V\) can be written
\[
 f=1+aU+bV+cU^2+dUV+eV^2,\quad
 g=U^6+B U^2V^3+C V^4.
\]
Indeed vanishing at \((\pm1,1)\) forces \(a+d=0\) and kills the sextic's
odd \(U^3V^2\) term. Also \(C=-1-B\ne0\), since otherwise the sextic
has the plane factor \(y\). In \(W=U^2\), the two sextic germs are
smooth, and \(\operatorname{ord}(V-1)\le2\) there, since
\(g(W,1)=W^3+BW+C\) cannot have a triple root at \(W=1\).
The equal multiplicities must each be six. Comparing \(f(U,V)\) with
\(f(-U,V)\) on the sextic forces \(aU(1-V)\) to vanish to order at
least six, so \(a=d=0\). If \(c=0\) the contact is at most four.
If \(c\ne0\), solve \(W\) as a quadratic in \(V\) with \(W(0)\ne0\).
Substitution gives a polynomial of degree at most six with a zero of
order six at \(V=1\), hence \(W(0)^3(1-V)^6\). Its first three
coefficients come from \(W(V)^3\) alone and force
\(W(V)=W(0)(1-V)^2\), contradicting \(W(1)=1\).
Non-invariant higher-degree cases are not settled.
