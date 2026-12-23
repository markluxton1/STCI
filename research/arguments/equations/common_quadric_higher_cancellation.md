# Higher cancellation at the common quadric: signed cuts and two slices

Work over an algebraically closed field of characteristic zero, with the
fixed smooth rational quartic \(C\sim(1,3)\) on its unique smooth quadric
\(Q\), and write \(H=(1,1)\). (Most local length arguments below need
no characteristic-zero hypothesis.) Let \(a,b\ge3, ab=4m, d=a+b-2\).
Consider a generically proper formal arc of degree-\((a,b)\) pairs
through \(C\):
\[
 F=QA+tF_1+\cdots,\qquad G=QB+tG_1+\cdots,
\]
where \(A,B\) are homogeneous coprime cofactors, with nonzero restrictions
\(\alpha =h\alpha', \beta =h\beta'\) and divisorial gcd \(h\sim(h_1,h_2)\).
Put \(Y=V(A,B)\), \(Z'=V_Q(\alpha',\beta')\), and use \(X_0\) for the full
parameter-saturated special scheme, not a pair of initial generators.

**Main result.** The entire limiting cycle is the cofactor cycle plus a
*signed* rational divisor on the quadric. A pole can absorb all of a
cofactor component, but its multiplicity cost is bounded by two ordinary
slices of the same full vertical primary part. The upper bound for a
partially cancelled component depends on the first nonregular higher
coefficient. This gives special-cycle exclusions beyond the injective
normal-map locus, not a universal STCI exclusion or resultant-graph
classification.

## Established inputs and exact scope

The [clean boundary](common_quadric_chow_boundary.md) identifies the
special ideal and the restriction Koszul image when the first cut is
nonzero. The [resultant graph](common_quadric_resultant_blowup.md)
already handles every contact when the restriction gcd has second degree
zero. Neither determines higher cuts in the nonzero cancellation kernel.

The underlying techniques are classical. [Lazarsfeld, *Excess
intersection of divisors*, Lemma 1.1 and Proposition
3.1](https://www.numdam.org/article/CM_1981__43_3_281_0.pdf) treats
generic first directions for \(n\) moving divisors on a smooth \(n\)-fold
with basepoint-free systems, including the proper determinant cut for two
divisors on a surface. Here the tangent determinant may vanish identically
on \(Q\) and the systems are constrained through \(C\). [Benoist, *The
resultant divisor is negative*, Theorem 3.1 and Proposition
3.3](https://www.math.ens.psl.eu/~benoist/articles/Resultant.pdf) treats a
binary-form gcd blowup tower for \(1\le d'<e'\); its normal cancellation
map is relevant, but the tower does not glue the varying-line geometry
of these constrained surfaces. We use the classical univariate Poisson
product (compare [D'Andrea–Sombra](https://arxiv.org/abs/1310.6617)).

For nested regular sequences of the same length, [Kuhn–Mallory–Thatte–
Wickelgren, *An explicit self-duality*, Lemma
2.1](https://sites.math.duke.edu/~kgw/papers/stacksproject.pdf)
identifies the annihilator and its generator as the determinant of the
change-of-generators matrix, with the smaller quotient its coefficient
module. This applies to \((F,G)\subset(q,t)\) in the local regular ambient
ring. [Franco–Kleiman–Lascu, Propositions 2.1 and
2.3](https://arxiv.org/pdf/math/0003075) give residual duality for a CM
pure codimension-zero subscheme in a Gorenstein scheme and the Noether
linkage sequence. These justify the earlier
[full attachment](../torus/quadric_higher_order_attachment.md) for a
vertical **curve**, and the distinction of ordinary and full thick
attachment lengths. Do not assume global CM or Gorenstein structure
of the vertical **surface** below: only the local DVR freeness is used.
Likewise the
[layerwise comparison](../residuals/layerwise_attachment_and_triples.md)
uses a different generically curvilinear multiple curve; here the single
generic variable follows from the implicit equation for the vertical
surface. The cohomology used below is the standard
[projective-space calculation](https://stacks.math.columbia.edu/tag/01XS)
and [Künneth formula](https://stacks.math.columbia.edu/tag/0BEC).
[Djaljapayan, Theorem 1.1](https://arxiv.org/pdf/2612.26121) excludes
a degree at most four for an **actual** characteristic-zero pair with
sole reduced support a smooth rational quartic, not for a special
cycle of an arbitrary arc. No priority claim is made.

## First displacement, annihilator and signed cut

Assume the first normal cancellation vanishes. The pinned Koszul
calculation gives
\[
 (F_1,G_1)|_Q=w(\alpha',\beta'),\qquad
 w=s_C c,\qquad c\in H^0\mathcal O_Q(1+h_1,h_2-1).
\]
The implicit common first motion at the generic point of \(Q\) is
\(q=-t\delta+O(t^2)\), \(\delta=w/h\) a rational section of \(2H\).
Its pole divisor is \(P=h-\gcd(h,\operatorname{div}w)\) for
\(w\ne0\), zero otherwise. For nonzero motion with \(C\) absent from
\(h\), \(P\ne0\) since \(H^0\mathcal O_Q(1,-1)=0\).

Write \(BF_1-AG_1=QL\). Locally, suppressing twists, there is an
isomorphism \(0:_{\mathcal O_Y}Q\simeq\mathcal O_h\), taking
\([L]\) to \(w\bmod h\). Indeed write \(QM=BU-AV'\) and restrict
\((U,V')|_Q=(\alpha',\beta')u\). Ambient coprimality makes the ambiguity
exactly \(u\bmod h\); divisibility by \(h\) permits subtracting a
multiple of \((A,B)\) and dividing by \(Q\). Conversely local lifts
of every \(u\) give such an \(M\). Thus
\[
                 \operatorname{Ann}_{\mathcal O_Q}([L])=\mathcal I_{P/Q}.
\]
This retains pole multiplicities. The class \([L]\) and the
restriction \(L|_Q\) are different information. In fact the second cut
on the formal \(F\)-sheet is
\[
       \kappa_2=(BF_2-AG_2)|_Q-\delta L|_Q.
\]
Some second jets cancel this exactly iff \(cL|_Q/h^2\) is regular and
lies in the scheme ideal of \(Z'\): substitute the displayed first
motion and use Koszul surjectivity from the clean boundary account.

Let \(n\ge2\) be the first nonzero order of \(BF-AG\) on the formal
\(F\)-sheet, with coefficient \(\kappa_n\), and \(N=n-1\). Implicit
solution applies at the generic point since \(\alpha \ne0\); \(n\) is
finite by generic properness. The first separation is intrinsic
(the leading difference of the two sheet graphs times
\(\alpha \beta \)); changing local tangential lifts affects only higher
orders. Its coefficient is a rational section of \(dH\). Then
\[
                 \boxed{[X_0]=[Y]+\operatorname{div}_Q(\kappa_n).}       \tag{1}
\]
Divisors here are pushed forward from \(Q\), and the right divisor is
signed. To prove this, restrict the equations to a general line,
where the two roots of \(Q\) are distinct and avoid the cofactor
roots. The two Hensel factors specializing to \(A,Q\) yield the
cofactor resultant and the two contributions \(-t^n\kappa_n/A\);
the \(A\)-evaluations cancel. This works with repeated cofactor roots
by multiplicativity. For a degree-\(d\) comparison form \(J\) nonzero
generically on \(Q\), the leading line resultant is, up to a scalar,
\[
 t^{2n}\operatorname{Res}(A,B)\operatorname{Res}(Q,J)
         \operatorname{Norm}_{\ell\cap Q}(\kappa_n/J).
\]
The divisor of the norm pushes forward the principal divisor on the
incidence of points of \(Q\) and lines through them. Lines contained
in \(Q\) have codimension greater than one in the Grassmannian;
tangencies introduce no separate factor. The initial Chow form
represents the flat limit cycle, giving (1) and order \(2n\).

In particular, if \(n=2\), \(h\kappa_2\) is regular and
\([X_0]=([Y]-[h])+\operatorname{div}(h\kappa_2)\), both terms
effective because \(Y\cap Q\) has divisorial part \(h\).
The latter's class \((d+h_1,d+h_2)\) is not proportional to \((1,3)\),
since \(h_2\le\min(a,b)-2\). So a nonzero second cut excludes the
singleton, even when both cofactors contain \(C\).

## The two-slice theorem

For an integral curve \(D\subset Q\), let \(k,p,y,r\) be its
multiplicities in \(h,P,[Y],[X_0]\) respectively, and
\(J_0=\lfloor N/2\rfloor\). Then
\[
 \boxed{Np\le y,\qquad r\ge y-Np-J_0(k-p).}                       \tag{2}
\]
If \(r=0\), the sharper interval and the full-pole equality are
\[
 Np+(k-p)\le y\le Np+J_0(k-p),\qquad
                 p=k\ \Longrightarrow\ y=Nk.                    \tag{3}
\]
Moreover \(Q^N\mathcal O_Y\) has generic length at most \(r\); when
\(r=0\) the \(Q\)-nilpotence index is at most \(N\), or at most
\(J_0\) if \(p=0\). These conclusions include nonreduced \(h\)
and \(D=C\), with disappearance statements conditional on \(r=0\).

**Proof.** Localize along a generic point of \(D\) on the special
fiber and complete. The ambient regular ring is \(R[[q,t]]\)
with \(R=k(D)[[x]]\) a DVR and \(q\) a local equation of \(Q\).
The total intersection \(\mathscr Z\) is codimension-two CI: generic properness
and the nonzero special equations rule out height-one components.
Its only vertical surface has reduced support \((q,t)\).
Write \(V\) for the entire primary component and \(M=\mathcal O_V\),
and let \(K=\operatorname{Frac}R\). Unmixedness identifies the
horizontal closure by parameter saturation. Generically
\(M_K\simeq K[t]/t^n\) by implicit solution of the first equation
and order \(n\) of the second. Primaryness implies
\((q,t)^nM=0\) and \(R\)-torsion freeness; \(M\) is finite free of
rank \(n\) over \(R\). The same argument remains valid after
completion since \(x\) is regular and \(q,t\) nilpotent.
In particular \(q^nI_{\mathscr X}\subset (F,G)\) for the horizontal ideal
\(I_{\mathscr X}\); setting \(t=0\) and dividing by \(q\) yields
\(q^NI_{X_0}\subset I_Y\), giving the asserted bound on the
\(q^N\)-image.

**Retaining horizontal contact.** Write \(j_D\) for the order of the
image of the horizontal ideal in \(\mathcal O_Q\) along \(D\); equivalently
it is the generic length of \(X_0\cap Q\) along \(D\), so \(0\le j_D\le r\).
There is a stronger lower bound
\[
                         y\ge Np+r-j_D.                              \tag{2a}
\]
In the total CI the nested regular-sequence determinant lemma gives
\(0:(q,t)=\mathcal O_Q\mathcal D\), with
\(\mathcal D=B(F-qA)/t-A(G-qB)/t\). Choose an element \(v\) of the
horizontal ideal restricting to order \(j_D\) on \(Q\).
Both \(t^Nv,q^Nv\) lie in this annihilator: they vanish on the
horizontal component, and their products by \(q,t\) vanish on the
vertical primary component. At the generic point of the latter,
\(\mathcal D=\kappa_nt^N\) and \(q=-\delta t+O(t^2)\).
The coefficients of these two elements in the free \(\mathcal O_Q\)
annihilator are therefore \(v|_Q/\kappa_n\) and
\((-\delta)^Nv|_Q/\kappa_n\). Their regularity, together with
\(\operatorname{ord}_D\kappa_n=r-y\) by (1), gives (2a) (use the first
coefficient when \(p=0\), including \(\delta=0\)).
This retains information at a component shared by the horizontal
cycle, notably \(D=C\); when \(r=0\) it is the earlier lower bound.

For a variable \(u\) generating the generic nilpotent ideal of \(M_K\)
let
\(\lambda(u)=\ell_R((M/uM)_{\rm tors})\).
The reduction \(M\to R\) splits as an \(R\)-module, with kernel \(I\).
The annihilator of \(I\) is a saturated rank-one module \(R\sigma\),
and
\[
                 u^N=\epsilon_u\sigma,\qquad
                \lambda(u)=\operatorname{ord}_x\epsilon_u.        \tag{4}
\]
Indeed \(u\) as an endomorphism has rank \(n-1\), its adjugate is
\(\pm u^N\) by the nilpotent characteristic polynomial, and Smith
normal form computes the maximal-minor valuation as the torsion
length; the image of \(u^N\) is \(R\epsilon_u\sigma\), with
\(\sigma\) primitive.

The slice \(M/tM\) is a quotient of \(R[[q]]/(qA,qB)\).
Its torsion ideal is the image of \((q)/(qA,qB)\simeq\mathcal O_Y\).
Thus \(\lambda(t)\le y\), with equality when \(r=0\) because then
the horizontal closure is absent at the generic point of \(D\).
Let \(f=(F-qA)/t, g=(G-qB)/t\), and
\(\mathcal D=Bf-Ag\). It is killed by both \(q,t\) in the total CI,
and equals \(\kappa_n t^N\) generically on \(V\) (divide \(BF-AG\)
by \(t\) **before** truncation). Equation (4) and (1) give
\[
                         y-r\le\lambda(t)\le y.                   \tag{5}
\]

If \(p>0\) take \(u=q, v=t+\delta^{-1}q\); if \(p=0\) take
\(u=t, v=q+\delta t\). The coefficients used are regular in \(R\).
In the first case \(q^N=(-\delta)^Nt^N\), so in both cases
\(\lambda(t)=Np+\lambda(u)\). Generically \(v\) has order
at least two in \(u\); consequently \(v^{J_0+1}=0\) on \(M\)
by torsion freeness. In \(M/uM\) the torsion ideal is generated by
\(v\). Its first quotient \((v)/(v^2)\) has length at most \(k-p\)
by reducing the equations modulo \((u,v^2)\): the coefficients
are \(h(\alpha',\beta')\) if \(u=t\), or \(w(\alpha',\beta')\)
if \(u=q\). They give equality when \(r=0\), since the equations
then present \(M\). Multiplication by \(v\) surjects onto the
successive quotients, so \(\lambda(u)\le J_0(k-p)\).
Together with (5), this proves (2),(3). In particular \(y-r\le Nk\) on every component, so \(h^N\kappa_n\) is regular globally. If \(C\) is absent from \(h\) and the first motion is nonzero, \(P\ne0\) and \(Np\le y\) bounds \(N\) for that direction. When \(p=0=r\), reduce
\(v^{J_0+1}=0\) modulo \(t\) and divide by \(q\).

If \(r=0, e=k-p>0\), subtract further regular coefficients in the
\(u\)-graph through order \(s-1\), where \(s\ge2\) is the first
nonregular coefficient and \(b_s>0\) its pole order. Such a coefficient
must occur before \(n\), since otherwise \(v\) can be made zero,
contradicting \(e>0\). Put \(j=\lfloor N/s\rfloor\). The same
filtration argument gives the upper bound below, while the identity
\(v^j u^{N-sj}=\gamma_s^j u^N\) with \(\gamma_s\) of order \(-b_s\)
gives the lower bound by integrality in \(M\):
\[
        j b_s\le y-Np\le je,\qquad
        e=1\ \Longrightarrow\ y=Np+\lfloor N/s\rfloor.           \tag{6}
\]
In particular \(s\le\lfloor N/\lceil(y-Np)/e\rceil\rfloor\).
There is no assumed curvilinearity of the desired singleton.

## Consequences and sharp controls

For \([X_0]=m[C]\), (1) forces \(Y\) to be supported on \(Q\), with
\([Y]\sim(m-d,3m-d)\). In particular \(m<d\) excludes all separation
orders in this scope, including \((6,6)\) and \((5,8)\).
All its components occur in \(h\). For
\(D\sim(u_D,v_D)\) set \(b_D=Np_D+J_0(k_D-p_D)\).
Applying the functional \((u,v)\mapsto v-3u\) gives the necessary
inequality
\[
        2d\le\sum_{D\ne C} b_D\max(v_D-3u_D,0)\le Nh_2.           \tag{7}
\]
Since \(h_2\le\min(a,b)-2\), every separation order \(n\le5\)
is excluded. If \(C\) is absent from \(h\), (3) also gives the
componentwise bidegree interval
\[
        NP+(h-P)\le(m-d,3m-d)\le NP+J_0(h-P).                    \tag{8}
\]
The cofactor CI is unmixed, so in that case \(Q^N\in(A,B)\).
For \(a\le b\), \(m\ge d\) and \(4\mid ab\) imply \(b\ge8\),
hence \(3m-d\ge5a-6>5(a-2)\), excluding \(n\le6\).
At \(n=7\), the inequality \(3m-d\le6(a-2)\) permits only
\(b=8, 6\le a\le8\) (if \(b\ge9\), substitution of \(b=9\)
forces \(a\ge20\), while \(b\ge a\) excludes \(a\ge9\)).
Equation (8) forces \(h_2=P_2\), since \(a-6\le2\) is the slack
in \(5a-6\le6(a-2)-3(h_2-P_2)\). Thus every component of positive
second degree has full poles and \(6\mid(5a-6)\), giving \(a=6\).
Now \(m-d=0\) implies \(h=P\sim(0,4)\).
The cofactor CI is connected (Koszul resolution gives
\(H^0\mathcal O_Y=k\)); distinct fibers of this ruling are disjoint.
The only remaining numerical possibility in this scope is
\((a,b)=(6,8)\) up to exchange, \(h=P=4D, [Y]=24[D]\),
\(D\sim(0,1)\). Realization is unresolved.

**Actual cofactor control where the sharper bound matters.**
For \((a,b)=(36,17)\), \(m=153,d=51\), use
\(Q=XZ-UV\), Segre coordinates
\(X=u_0v_0,U=u_0v_1,V=u_1v_0,Z=u_1v_1\), and
\(A=X^{34},B=U^3V^{12}\).
The cofactors are coprime;
\([Y]=102[D_1]+408[D_2]\), \(h=3D_1+12D_2\) for
\(D_1=(u_0=0),D_2=(v_0=0)\).
The class is exactly \((m-d,3m-d)\).
Take \(c=u_0v_0^{11}c'\), \(c'\sim(3,0)\) nonzero generically
on both lines, a genuine restriction kernel vector with
\(P=2D_1+D_2\) (first jets lift by restriction surjectivity).
The earlier weaker \(Np\le y\le Nk\) admits \(N=46\);
even \(Q^{45}\in(A,B)\) by binomial expansion.
But (2) on \(D_1\) gives \(2N\le102\), and on \(D_2\),
\[
              r\ge408-N-11\lfloor N/2\rfloor\ge82.
\]
So every generically proper arc with this first direction retains at
least 82 copies of \(D_2\); no assertion about realizing order 47.

**Simultaneous disappearance really occurs.** Choose integers
\(s,l\ge2, e,p>0, e+p=2s-2\), and \(a=2s, b=(p+2)l\ge a\)
with \(4\mid ab\). Let \(D\) be the equation of a tangent plane to
\(Q\), so \(D|_Q=D_1+D_2\) consists of meeting ruling lines.
Choose \(W_*\) of degree \(p+2\) through \(C\), containing neither
restricted line, and \(L_*\) of degree \(b-a\) nonzero on \(Q\).
Set
\[
 V_*=QD^p+tW_*,\quad F=D^eV_*+Q^s,\quad G=L_*F+V_*^l .
\]
Then \(A=D^{e+p}+Q^{s-1},B=L_*A+Q^{l-1}D^{pl}\) are coprime (neither \(Q\) nor \(D\)
divides \(A\)). On the formal \(F\)-sheet
\(t=-qD^p/W_*-q^s/(D^eW_*)\). At both lines the first
nonregular coefficient in \(q\) has order \(s\), pole \(e\);
\(n=sl\) and \([Y]=y([D_1]+[D_2])\) with
\(y=(l-1)(e+p)+pl(s-1)=Np+(l-1)e\).
(The multiplicity follows by intersecting \(A\) with
\(Q^{l-1}D^{pl}\).)
Both ends of (6) agree, and the generic proper pair has the
constant cycle \(sl[\operatorname{div}_Q(W_*|_Q)]\):
on \(V_*=0\), \(F=Q^s\), and for \(t\ne0\) the proper
intersection \((V_*,Q)\) is \((W_*,Q)\).
Thus the entire cofactor cycle disappears, but the balanced divisor
of \(W_*|_Q\) necessarily has other support besides \(C\).
The smallest case is \((4,6)\), \(s=l=2,e=p=1\).
For a simpler full-pole control, take \(F=QA+tW\),
\(G=JF+Q^n\) in degrees \((4,2n)\) with \(A\) quadric,
\(W\) quartic through \(C\) sharing no restriction component with
\(A\), \(J|_Q\ne0\). Then \([Y]=N[h]\) disappears completely
and the limit is \(n[\operatorname{div}_Q(W|_Q)]\).
These controls disallow any blanket pole-persistence inference.

## Scope and source

The [marked full-pole identity and higher graph interpolation](common_quadric_pole_interpolation.md)
use these local slice inequalities to obtain constraints on simultaneous
global lifts; they do not follow just from the cycle class. The signed
cut permits cancellation, and the homogeneous examples above really
achieve it. This calculation does not identify the full special ideal
at deeper contact, the full resultant base ideal, or the closure of all
varying translated arrangements. Zero cofactor restrictions and common
ambient cofactors remain outside its scope.

Source: December 22, 2026 notes `STCI-common-quadric-poles-and-higher-cuts.md`,
`STCI-partial-poles-and-higher-cancellation.md` and
`STCI-simultaneous-higher-poles.md`; the pinned predecessors are linked
above. The direct local arguments are distinct from global CM assumptions.
The exact bidegree and cofactor arithmetic is checked in
[the small replay](../../computations/verify_common_quadric_poles.py);
the homogeneous examples have direct proofs, not a numerical
extrapolation.

Fresh-context constructive and critical reviews independently reconstructed the signed cut, the DVR slice determinant and refined disappearance bound, and the homogeneous controls. The December 23 reconstruction recovered (2a) from the determinant module, keeping horizontal contact in the lower bound. The order bounds are conditional on the stated cofactor and separation hypotheses.
