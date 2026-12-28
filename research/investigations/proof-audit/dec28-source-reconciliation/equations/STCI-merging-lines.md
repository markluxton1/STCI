# When the two lines of the extension conic meet

*Embedded predecessors of the rational quartic · 26 December 2026*

Let \(C=[s^4:s^3t:st^3:t^4]\) in characteristic zero over an algebraically closed field. Assume \(ab=4m\). We study the case where the bad conic for one-step extensions of a fixed embedded predecessor \(Y\) has two distinct geometric lines at the generic point. We keep the quotient from adjunction marked.

## Results at a glance

The bad conic is the locus of quotients whose kernel needs more than two generators on the transverse plane. Its two lines live in a plane of **quotients**. The roots of a quadratic normal equation live on a different projective line. Their collisions agree in one of the two generic cases. They must be distinguished in the other.

Suppose at least one quadratic term survives at the point in question. Write \(r\ge s\ge2\) for the generic chain exponents, \(r+s=m\). For unequal exponents let \(k\) be the contact order of the two bad lines and \(f\) the vanishing order in the adjunction line of the long power. Then
\[
 \boxed{0\le f\le (r-s-1)k.}
 \qquad
 \boxed{k=1\ \Longrightarrow\ f+1\mid r-s.}
\]
For simple contact the second test is exact locally. Every permitted value occurs in an explicit local family, with the qualification \(f\ge1\) when \(s=2\). For higher contact there is an exact divisibility test in a two-variable power series ring (§3).

Here is a global consequence in arbitrary degrees.

> **Exclusion.** If \(r>s\ge3\) and \(s\ge 2(r-s)+4\), any homogeneous realization must have a point where **both equations vanish to order at least three** in the normal variables. Merging the two roots of a surviving quadratic, with any contact orders, cannot suffice.

For example this excludes the entire everywhere-quadratic family with \((a,b)=(6,16)\) and \((r,s)=(13,11)\). The conclusion allows a jump to higher order. It does not exclude that bidegree.

Section 6 gives exact homogeneous tests both for a specified predecessor and for a prescribed collision pattern without a fixed predecessor. The classification of local forms does not decide which global parameter spaces are nonempty.

## 1. Read the lines from the two actual equations

Write \(I=I_C,\ J=I_Y,\ E=I/I^2=\mathcal O(-7)^2\), with degrees on \(\mathbf P^1\). For \(Z=(F_a,G_b)\), \(Y=Z:C\) and \(\sigma=a+b\), adjunction gives
\[
 T=J/\mathcal I_Z=\omega_C\otimes(\omega_Z|_C)^{-1}
       =\mathcal O(14-4\sigma).
\]
In the three-generator case \(M=J/IJ\) fits in
\[
 0\longrightarrow H=\mathcal O(-4a)\oplus\mathcal O(-4b)
      \longrightarrow M\xrightarrow{q}T\longrightarrow0 .
\]
Here \(a,b\ge6\) follows by restriction to the smooth quadric. An equation of order at least two restricts to a section containing \(2C\) of type \((2,6)\), and neither equation can contain the quadric since the other would have to cut out a multiple of a \((1,3)\)-curve in equal bidegree. In particular \(m\ge9\).

Locally choose a third generator \(h\) mapping to a frame of \(T\). In quotient coordinates \([p:q':z]\) on the generators \(F,G,h\), completing the square gives the bad conic
\[
        W^2=\operatorname{disc}(pG_2-q'F_2).
        \tag{1}
\]
The subscript denotes the normal quadratic. For verification, if the two quadratic coefficient triples on \(x^2,xy,y^2\) are \((A,B,C_2),(D,E_2,F_2')\), one may take \(W=2z+E_2p-Bq'\) for the determinant generator of the elementary predecessor note. The two linear relations give the determinant
\(z^2+(E_2p-Bq')z+(Dp-Aq')(F_2'p-C_2q')\).
Changing the third generator translates and rescales the last coordinate. The adjunction quotient is always \([0:0:1]\), off the conic even at a double line. Thus a line collision does not itself obstruct \(q\).

Over the generic field choose an equation with two distinct tangent factors and straighten it to \(XY\). Successive corrections work because every higher monomial belongs to \((X,Y)\). The other equation modulo \(XY\) consists of two pure series, with first exponents \(r,s\). Counting their two chains gives \(r+s=m\). The predecessor over a splitting field has ideal \((XY,X^r,Y^s)\). These exponents are intrinsic. The maximal nonzero power upstairs has exponent \(r\), so \(s=m-r\).

Let \(t\) be a parameter on \(C\). In (1) remove the common power of \(t\) from the coefficients of the linear form on the right after extracting squares. The local equation becomes
\[
                 W^2=t^j U(t)L(p,q')^2 ,
                 \tag{2}
\]
with \(U\) a unit and \(L\) primitive, meaning at least one coefficient is a unit. An even \(j=2k>0\) means two local lines whose equations first differ in order \(k\). An odd \(j\) means their labels exchange around the point. After \(t=v^2\) their contact order is \(j\). Units have square roots in the completed ring.

### A single generic quadratic, \(s\ge3\)

Write \(F_2=cQ,\ G_2=dQ\) with \(Q\) primitive, and put \(\alpha=\min(\operatorname{ord}c,\operatorname{ord}d)\). Then
\[
                    j=2\alpha+\operatorname{ord}\operatorname{disc}Q .
\]
Common vanishing of both coefficients and collision of the roots of \(Q\) can occur together. If \(r>s\), the two exponents distinguish the branches, so the two roots are defined over the generic field. Their primitive linear factors meet to order \(k_0\), with \(j=2(\alpha+k_0)\). Thus **an odd \(j\) forces \(r=s\)**. At a point with \(\alpha=0\), the contact of the lines for unequal chains equals the contact of the roots.

### A generic quadratic pencil, \(s=2\)

The two quadratics have a common linear factor. Otherwise the length would be four. Extend that factor as a primitive linear form \(x\), complete it by \(y\), and write
\[
 F_2=x(ax+by),\quad G_2=x(cx+dy),
 \qquad k=\min(\operatorname{ord}b,\operatorname{ord}d).
\]
The letters inside this display are local coefficients. Equation (1) has right side \((pd-q'b)^2\), so \(j=2k\). Here the lines merge when both mixed coefficients vanish, even if a square survives.

The order \(e=\operatorname{ord}(ad-bc)\) measures loss of independence of the pencil. It can differ from \(k\). Always \(e\ge k\). When a quadratic survives at a rank drop it must be a square. Indeed if it were square-free one could straighten it over \(k[[t]]\) by lifting its distinct factors. Each of the two remaining chain exponents could only increase on specialization. Their sum is constant, so neither would change, contradicting the rank drop. Thus \(e,k\) have the same support for an actual pair. Where a square survives we will obtain \(e=f\).

## 2. The length equation when a quadratic survives

Use a local linear combination \(F\) with nonzero special quadratic and square-free generic quadratic. In the pencil case choose a general combination with its mixed coefficient of minimal order \(k\). These conditions exclude only finitely many choices of constant ratio. A complementary equation will be denoted by \(G\). Changes of generators here are local calculations on a fixed ideal. They are never used to assert availability of new homogeneous forms.

Choose the transverse variable \(x\) with unit coefficient on \(x^2\) in \(F\). Divide by a unit to make \(F\) monic quadratic in \(x\) and complete the square. Divide \(G\) by \(F\). In the resulting coordinates the two equations are
\[
 \boxed{ F=x^2-y^2 d(t,y),\qquad G=y^{s-1}(yA(t,y)+xB(t,y)). }\tag{3}
\]
For monic preparation, one can start at \(y=0\) by dividing by the unit multiplying \(x^2\). At each next power of \(y\), split the error into a multiple of \(x^2\) and a remainder linear in \(x\), and correct the unit and the two coefficients. The absence of constant and linear normal terms gives the factors of \(y\) in the completed square. Generically the roots are \(x=\pm y\sqrt d\). The least order of the two restrictions of \(G\) is \(s\). Adding and subtracting the restrictions proves the indicated powers of \(y\) divide the remainder coefficients over the generic field, hence also integrally.

Multiplication by \(G\) on the basis \(1,x\) modulo \(F\) has determinant \(y^{2s}(A^2-dB^2)\). Over each parameter value the length is its order in \(y\), by ordinary row and column reduction over a one-variable power series ring. Thus generic and special lengths both equal \(m\) exactly when
\[
                   A^2-dB^2=y^{r-s}U,\qquad U(0,0)\ne0.
                   \tag{4}
\]
This suffices for flatness here. The determinant makes the quotient finite over \(k[[t]]\), and equal generic and special dimensions exclude parameter torsion.

**Equal chains.** If \(r=s\), (4) is just a unit condition. When \(d(0,0)=0\) it says \(A(0,0)\ne0\). Every positive discriminant order \(j\) occurs locally, for example \(F=x^2-t^j y^2,\ G=y^s\) with \(s\ge3\). This includes the exchange of the two lines for odd \(j\).

**Unequal chains.** Put \(\ell=r-s>0\). Choose signs so \(d(t,0)=c(t)^2,\ A(t,0)=c(t)B(t,0)\), with \(B(t,0)\ne0\) as a series. Then \(k=\operatorname{ord}_t c\), by §1 and the choice of \(F\). The long branch has tangent \(x=-cy\). If \(s=2\) then \(G_2=B(t,0)y(x+cy)\), whereas \(F_2=(x-cy)(x+cy)\). Taking the determinant after dividing out the common factor gives \(e=\operatorname{ord}_t B(t,0)\).

To see exactly what adjunction measures, write the two equations against \(x,y\) and take the determinant
\[
           \tau=x y^{s-1} A+d y^s B.
\]
This generates the added line \(T\). In the quotient by \(F,G\) there is the elementary identity
\[
             B\tau=-y^s(A^2-dB^2)=-y^r U.
\]
As \(x,y\) kill \(\tau\), the order of the long power \(y^r\) in \(T\) is
\[
                      f=\operatorname{ord}_t B(t,0).
                      \tag{5}
\]
Thus \(e=f\) for the pencil when a quadratic survives. In particular a pencil collision requires \(f\ge k\). For a single generic quadratic, \(f=0\) is allowed even when \(k>0\).


## 3. What the order of contact permits

Work with \(\ell>0\) and a surviving quadratic. Introduce \(z\) with \(z^2=d(t,y)\) and put \(P=A+zB\), \(\bar P=A-zB\). For this argument use \(P\bar P=y^\ell U\). The algebra in \(z\) is free with basis \(1,z\).

**Arbitrary contact.** At \(y=0\) on \(z=c\), \(P\) has order \(k+f\) in \(t\). On \(z=-c\) it vanishes identically. Over \(k((t))[[y]]\) the roots are distinct at \(y=0\), so \(P\) is a unit on the first branch and has \(y\)-order \(\ell\) on the second. It follows that
\[
                  (z+c)^\ell\bar P\in (y^\ell)
\]
on both branches. This divisibility descends to \(k[[t,y]][z]/(z^2-d)\) because the coefficients of \(1,z\) below \(y^\ell\) vanish after inverting \(t\), and hence already vanish. Dividing by \(y^\ell U\) shows \(P\) divides \((z+c)^\ell\) integrally. Restriction back to \(y=0,\ z=c\) gives
\[
                      k+f\le k\ell .
\]
In particular no top-power zero is possible away from a collision when a quadratic survives.

For a fixed prepared \(F\) there is also an **exact test**, including higher contact. Expand \(\rho=\sqrt d\) with constant coefficient \(c\) in \(k((t))[[y]]\) to order \(\ell\). Take integral \(A,B\) through order \(\ell\) in \(y\). Require
\[
 \begin{split}
 A-\rho B&=0\bmod y^\ell,\qquad B(t,0)\ne0,\\
 [y^\ell]\,(A^2-dB^2)&\in k[[t]]^\times .
 \end{split}
\]
The first row is linear after clearing powers of \(t\). On its solutions the lower norm coefficients vanish identically. The second row tests a single unit. Conversely any solution extended arbitrarily above order \(\ell\) satisfies (4). For a given \(F\) and choice of long branch all successful solutions have the same \(f\). Indeed \(P_1\bar P_2\) and \(P_2\bar P_1\) are divisible by \(y^\ell\) by the same argument, so \(P_1,P_2\) differ by a unit. For \(s=2\) retain \(f\ge k\) when using the minimal-contact convention for \(F\).

**Simple contact.** Now \(k=1\). We can write
\[
                   d(t,y)=T_0(t,y)^2-C(y)
\]
with \(T_0\) a parameter in place of \(t\). Indeed solve \(d_t(t_0(y),y)=0\) one coefficient at a time since \(d_{tt}(0,0)\ne0\). The remainder after subtracting the critical value is \((t-t_0)^2\) times a unit, which has a square root. Choose the sign so \(T_0(t,0)=c(t)\).

If \(C=0\), the product \((A+T_0B)(A-T_0B)\) is \(y^\ell\) times a unit in \(k[[T_0,y]]\). The first factor is nonzero modulo \(y\) but not a unit, impossible. Otherwise let \(N=\operatorname{ord}_y C\). Absorbing a unit gives
\[
           u v=y^N,\qquad u=T_0+z,\quad v=(T_0-z)\cdot\text{unit}.
\]
Substitute \(u=p^N,\ v=q^N,\ y=pq\). In the ordinary power series ring \(k[[p,q]]\), \(P\bar P\) is \(p^\ell q^\ell\) times a unit. Restrict to \(q=0\), where \(z=T_0\). There \(P\) is nonzero, of order \(N(1+f)\) in \(p\). On \(p=0\) the conjugate is nonzero. Consequently \(P\) is \(p^\ell\) times a unit, by canceling factors of \(p,q\). Comparison proves
\[
              \boxed{\ell=N(1+f).}                       \tag{6}
\]
The equation \(uv=y^N\) is the familiar local surface model of type \(A_{N-1}\) for \(N>1\). Only the displayed substitution is needed.

The converse is constructive. For every \(j\mid\ell\) take
\[
        N=\ell/j,\qquad d=t^2-y^N,\qquad A+zB=(t+z)^j .
\]
Then \(A^2-dB^2=y^\ell\) and \(B(t,0)=2^{j-1}t^{j-1}\). Thus \(f=j-1\). For \(s=2\) omit \(j=1\), when the second quadratic prevents the collision. For a fixed \(d\) of simple contact with \(N\mid\ell\), the same construction with \(T_0+z\) works up to a unit in the norm.

For example, in the stretched case \(m=12,\ (r,s)=(10,2)\) the possible orders at a simple collision with a surviving square are \(f=e=1,3,7\). Each occurs locally. The bad conic has the same local form \(W^2=t^2L^2\) in all three.

## 4. Putting the local choices on one quartic

Assume \(r>s\) and denote the line of linear forms vanishing on the long tangent direction by \(R_1=\mathcal O(-7-d_1)\subset E\). Thus the moving direction has degree \(d_1\ge0\). The top power gives a nonzero map
\[
              (E/R_1)^r\longrightarrow T,\qquad
              \deg P=(7-d_1)r-4\sigma+14              \tag{7}
\]
where \(P\) is its zero divisor. This defines \(f=P_p\) also at points where normal quadratics disappear. Indeed a factor in \(R_1\) kills the product generically, and the next power vanishes generically, so both statements hold by purity. The product lands in the added line by the generic two-chain calculation and purity of the predecessor. In particular \(d_1\le6\).

### A single generic quadratic and no simultaneous quadratic zero

Let \(s\ge3\), and let \(R_2=\mathcal O(-7-d_2)\) be the second factor. In this subsection assume at least one quadratic survives at every point. The collision divisor \(K\) is the determinant of the two primitive linear factors. Thus
\[
      \deg K=d_1+d_2,\qquad
      0\le P\le(\ell-1)K,\qquad
      1+P_p\mid\ell\ \text{if }K_p=1 .
      \tag{8}
\]
These are pointwise conditions by §§2–3. In particular when all collisions are simple, the prescribed total in (7) must be a sum of \(d_1+d_2\) integers \(j-1\) with \(j\mid\ell\).

The actual homogeneous equations impose another expression for the very same divisor. Their quadratic map is onto the line \(R_1R_2\). Its kernel is a line \(N_0\) of degree \(-4\sigma+14+d_1+d_2\). Cancel the quadratic and reduce the second equation modulo the first to degree \(s\). This gives a map
\[
              N_0\longrightarrow R_1\otimes(E/R_2)^{s-1}.       \tag{9}
\]
Here are the details behind this cancellation. Locally pick the first equation with primitive quadratic and complete it to a basis. Below degree \(s\) every remaining term is divisible by the first quadratic at the generic point after preceding terms have been canceled. It is divisible integrally because the first quadratic can be taken monic. At degree \(s\) the remainder is defined modulo \(R_1R_2\operatorname{Sym}^{s-2}E\). Changing a lifted kernel generator by higher multiples of the two equations leaves this remainder unchanged. In any difference of order at least \(s\), the second, already reduced generator has zero constant coefficient as a multiplier, leaving only a multiple of the first quadratic in degree \(s\). Generically the remaining term vanishes on the long direction, hence is a multiple of the first linear factor. The quotient of these multiples by the products containing both factors is the indicated line. Its inclusion into the full quotient is a subbundle even at a double root, where the class is \(xy^{s-1}\) modulo \(x^2\).

In (3) the degree-\(s\) remainder is \(B(t,0)(x+cy)y^{s-1}\). Thus the zero divisor in (9) is precisely \(P\), by (5). Taking degrees gives
\[
     \deg P=4\sigma-14-7s-2d_1+(s-2)d_2 .
\]
Adding and comparing the two formulas yields
\[
 \begin{aligned}
 (r-2)d_1+(s-2)d_2&=7m+28-8\sigma,\\
 2\deg P&=\ell(7-d_1)+(s-2)(d_1+d_2)-4d_1.
 \end{aligned}                                                    \tag{10}
\]
The first equality also follows from the exceptional intersection cycle. We used only the two homogeneous generator degrees and cancellation.

Combine (8) and (10). A necessary inequality is
\[
       \ell(7-d_1)+(s-2\ell)(d_1+d_2)-4d_1\le0 .
\]
If \(s\ge2\ell+4\) the left side is at least \(\ell(7-d_1)+4d_2>0\). This proves the exclusion in the introduction. For \((6,16)\) and \((13,11)\), (10) gives \(11d_1+9d_2=20\), so \(d_1=d_2=1\). Adjunction requires \(\deg P=4\) while (8) permits at most two.

### A generic pencil

For \(s=2\) let \(D\) record the determinant orders \(e\) from §1. Dividing both quadratic terms by their primitive common factor gives \(H\to R_1\otimes E\), so
\[
       \deg D=4\sigma-28-2d_1 .
\]
At every collision with a surviving square,
\[
        k\le e=f\le (m-5)k,\qquad
        k=1\Longrightarrow e+1\mid m-4 .
\]
Thus the local condition tests a divisor computed directly from the actual pencil. In particular if \(m-4\) is prime every simple collision with a surviving quadratic consumes \(m-5\) units of that divisor.

At a simultaneous zero retain the earlier pointwise formula \(P=D+V\) from §5 of the elementary note, where \(V\) counts vertical exceptional fibers. In particular \(\deg V=7m+28-8\sigma-(m-4)d_1\). The divisibility rule for simple contact with a surviving square cannot simply be applied at a simultaneous zero.


### Equal chains

If \(r=s\ge3\) and a quadratic survives everywhere, let \(Q\) have base degree \(\epsilon\) in the balanced frame. The discriminant has degree \(2\epsilon\). The map \(H\to\mathcal O(-14-\epsilon)\) has kernel of degree \(-4\sigma+14+\epsilon\). Its reduced term of degree \(s\) must be coprime to the quadratic at every point by the unit condition in (4). The binary resultant never vanishes. It has degree \(s\) in the coefficients of \(Q\) and two in the reduced term. Adding a multiple of \(Q\) does not change it, so its degree on the parameter line is
\[
          s\epsilon+2(-7s+4\sigma-14-\epsilon)=0 .
\]
Equivalently \(8\sigma=14s+28-(s-2)\epsilon\). This numerical condition does not guarantee the existence of the second term. On the full root curve \(\Sigma=\{Q=0\}\subset\mathbf P^1\times\mathbf P^1\), the degree-\(s\) form in the direction variables must give a nowhere-zero section of \(\mathcal O_\Sigma(4\sigma-14-\epsilon-7s,s)\). This is the repository’s [graded root-curve criterion R-0008](https://github.com/markluxton1/STCI/blob/main/research/results/spectral_root_picard_criterion.md) in these twists. It retains repeated roots.

## 5. Where the embedding forces the strongest collisions

Here is a useful refinement when the long direction is constant, \(r>s,\ r\ge4\), all contacts are simple and a quadratic survives everywhere. Call a point a pole if the long branch, written to second order in regular normal coordinates, has a quadratic coefficient with a pole on the base.

Generically that coefficient is forced by the pair. In coordinates \(XY=0\) the long axis supports the length-three jet \(X=0,\ Y^3=0\). Any other jet with that direction and \(X=bY^2\) has the same length-three equation \(XY=0\bmod Y^3\), so the length-three condition alone would not determine \(b\). Requiring extension through order three, modulo \(Y^4\), forces \(b=0\). The second equation permits this along the long axis because \(r\ge4\). Thus the quadratic coefficient is independent of the locally chosen nodal member.

In (3) the long branch begins
\[
           x=-c(t)y-\frac{d_y(t,0)}{2c(t)}\,y^2+\cdots .
\]
At simple contact its quadratic coefficient has at most a simple pole. A pole occurs exactly when \(d_y(0,0)\ne0\), equivalently \(N=1\) in §3, since \(d=T_0^2-C(y)\). An invertible regular coordinate change scales that coefficient by a unit and adds a regular term. Hence
\[
             \text{pole}\quad\Longleftrightarrow\quad f=\ell-1
             \qquad\text{at a simple contact.}
\]
Off the contacts the coefficient is regular.

For completeness, the quartic’s two-chart calculation gives a direct count. Use the frame in §4 of the elementary note. On \([1:z:z^3+A:z^4+B]\), put \(u=B-\frac32zA,\ v=A\). For a fixed long tangent \(u+\theta v=0\) the two local quadratic corrections differ, up to sign, by
\[
 h_\theta=3\theta^3 z^{-5}-\tfrac32\theta^2z^{-4}
                    +\tfrac34\theta z^{-3}-\tfrac38 z^{-2},
 \qquad h_\infty=3z^{-5}\quad(v=0).
\]
This is the [repository’s two-chart formula](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_lifting_interfaces.md#4-applying-accepted-p-010-data-to-c0). If \(p(z)\) represents the reduced divisor of the poles, of degree \(b_0\) counting infinity, multiplying the corrections by that section makes them regular. Hence \(p h_\theta\) can have no powers \(z^{-1},\ldots,z^{-(6-b_0)}\): a chart polynomial contributes powers at least zero and the opposite chart contributes powers at most \(b_0-7\).

* At the two coordinate directions, at least **five** poles are necessary. For \(\theta=0,\ b_0\le4\), the coefficients of \(z^{-2},z^{-1}\) force a double root of \(p\) at zero. This contradicts reducedness. Interchange the charts for \(\infty\).
* At a mixed direction at least **three** poles are necessary. For a polynomial of degree at most two the coefficients of \(z^{-1},z^{-2},z^{-4}\) force it to vanish identically. For exactly three poles the same gap calculation forces \(p\) proportional to \(z(z+2\theta)\) as a binary cubic, with the third root at infinity.

In the stretched \((6,8)\) case with no simultaneous quadratic zero, \(\deg V=0\) forces \(d_1=0\), and \(\deg D=28\). Every pole costs seven units. Thus simple contacts alone are impossible in either coordinate direction, since \(5\cdot7>28\). A mixed direction requires three or four poles, with the three-pole set prescribed above if there are exactly three. These are necessary conditions, not examples of homogeneous realizations.

## 6. Simultaneous zeros and the actual homogeneous tests

At a point with both quadratic terms zero, (2) still computes the collision and whether the lines exchange. The monic quadratic in (3) need not exist there. To retain the higher terms there is an exact elementary replacement.

**For local equations already given**, choose a generic normal coordinate axis and choose one member \(F\) with finite special order \(p\ge3\) on it. Prepare \(F\) as a monic degree-\(p\) polynomial in \(x\) over \(k[[t,y]]\), by the same successive division, now in \((t,y)\). Reduce \(G\) modulo \(F\). On \(1,x,\ldots,x^{p-1}\) write the multiplication matrix of \(G\). Its determinant must be \(y^m\) times a unit. This is necessary and sufficient for an isolated length-\(m\) intersection on the generic and special slices, by the length argument for (4). If the special pair has no isolated intersection it fails this test. This checks actual lifts. There is no claim that the order \(j\) alone determines the lifts.

**For a fixed predecessor \(Y\) and proposed adjunction quotient \(q\)** require the local two-generator test of the elementary note. In particular \(M=J/IJ\) is locally free of rank three and the linear relations evaluated on \(q\) give an invertible matrix everywhere. Let \(U=\ker(M\to T)\). Require \(U\simeq H\) and use the images of the complete spaces
\[
 H^0(\mathbf P^3,J(a)),\qquad H^0(\mathbf P^3,J(b))
\]
in the corresponding twists of \(U\). They land there because \(T(a),T(b)\) have negative degrees \(14-4b,14-4a\). The determinant of two images is a scalar in \(H^0(\det U(a+b))=k\). It must be nonzero for some pair. This is also sufficient: the two lifts generate the kernel ideal along \(C\), any common surface factor would meet \(C\), and Bézout exhausts the degree. This is the [penultimate equation bundle test](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md). If only \(Y\) is specified and it has three generic generators, one may instead test the two complete spaces for a coprime pair directly, by [R-0151](https://github.com/markluxton1/STCI/blob/main/research/results/penultimate_coordinate_sections.md).

**For prescribed collisions without a fixed predecessor**, the following is a finite exact incidence test in the coefficients of the two actual homogeneous forms. It also covers every simultaneous zero.

1. On the first affine chart substitute \([1:z:z^3+A:z^4+B]\) into both forms. Require order at least two in \(A,B\). Use the opposite chart as well. Impose (1)–(2) on their binary quadratic coefficients, retaining common factors. For prescribed \(r>s\), require the generic last nonzero normal power to be \(r\); together with two distinct generic lines and length \(m\), this fixes \(s=m-r\).
2. Work modulo \((A,B)^{m+1}\). There are \(L=\binom{m+2}{2}\) monomials. Form the columns of both equations times all monomials of degree at most \(m-2\). Require rank exactly \(L-m\) at every parameter value. This means all larger minors vanish identically and the minors of size \(L-m\) have no common zero, checking infinity on the second chart. The last-power test uses membership of the degree-\(r+1\) monomials in the generic column span and nonmembership of at least one degree-\(r\) monomial.
3. This truncation is exact. A local algebra of length \(m\) has zero \(m\)-th power. Conversely, dimension \(m\) after truncating at \(m+1\) forces an equality of successive powers by step \(m\), since otherwise there would already be at least \(m+1\) dimensions. Nakayama gives actual vanishing at that step. A common surface factor would meet \(C\) and violate finite slice length. Hence the pair is proper, and its generic length uses all \(ab=4m\) degrees. Its once-linked predecessor and the required quotient then follow by adjunction.

The unknowns in this incidence are constant coefficients of homogeneous equations. Local normal forms chosen separately at the points cannot be substituted for these common unknowns. This test is intended for sufficiency and for exceptional strata. The small divisor tests above discard whole families before such a calculation.

## 7. Overlap and limits

The open determinantal parameter space for one-step covers is covered by [Elias–Homs–Mourrain, Theorem 5.6](https://arxiv.org/pdf/1901.04165) for Artin rings of Gorenstein colength one. [Wood](https://arxiv.org/abs/1007.5285) treats binary quadratic forms over general bases. Formula (1), the adjunction and source tests, and the stretched identity \(P=D+V\) are inputs from the previous notes and repository. The local substitution \(uv=y^N\) is classical. The calculation here connects its exponent to the difference of the chain lengths and the zeros of the adjunction power. I did not find that particular rule or the exclusion in §4 in the sources checked. No novelty claim is needed.

The results distinguish three levels of classification. Equation (2) classifies the marked conic locally up to invertible changes of quotient coordinates preserving the marked point. Equation (4), or the higher-order determinant at a simultaneous zero, tests the transverse intersection. The homogeneous test decides a given embedded candidate. The list of all globally realizable collision patterns as the predecessor varies remains open.

