# Symbolic growth with a fixed order-one quadric section

Work over the complex numbers with the fixed rational quartic C of class
(1,3) on its unique smooth quadric Q=(q=0). Fix the **whole** intersection
divisor C+R on Q, where R is effective of class (a-1,a-3), not containing C.
Put D=R|_C=sum e_p p, N=deg D=4a-6. Vary the degree-a equation
F=F_0+qH, deg H=a-2. Unless stated otherwise S=V(F) is normal integral and
C is Q-Cartier. The order-one cut hypothesis excludes Q-sections containing
2C. The earlier [weighted residual-capacity theorem](../curve/normalization_residual_capacity.md#weighted-fixed-quadric-residuals-arbitrary-effective-fixed-divisors)
excludes a general lift in each prescribed affine family
F_0+q H^0(I_C^{m-1}(a-2)) of the fixed higher-multiplicity section mC+R,
including every effective residual in its scope. Here we retain the entire symbolic scheme on R and
compare lifts with their first derivative fixed.

## Actual residual schemes and the Cartier period

Let J_i=O_S(-iC) be the actual symbolic ideals. On Q divide the inverse
image of J_{n+1} modulo q by the ideal of C to define Z_n.
In completed coordinates C=(x,q), F=xr(x,t)+qh(x,t,q), with r cutting
R on Q and ord_t r(0,t)=e_p. The resulting ideal contains (r,x^n);
thus Z_n is a subscheme of R intersect nC. Write K_n=I_{Z_n/R},
K_0=O_R, ell_{n,p}=length_p Z_n and L_n=sum ell_{n,p}.

If mC is locally Cartier, J_m=(g), multiplication gives
J_{m+n+1}=gJ_{n+1}. Reducing on Q, cancel the local equation x in the
regular ring of Q, then pass to R. This yields
\[
 K_{m+n}=g|_R K_n,\qquad \ell_{m+n,p}=\ell_{m,p}+\ell_{n,p}.
\]
The element g|_R is a nonzerodivisor, since R has no C-component and
g cuts exactly mC; use the exact sequence with subquotients
(g)/(gK_n) and O_R/(g). This works for nonreduced R, which is a Cartier
curve on the smooth Q and thus has no embedded primes. In particular
Z_m is the actual Cartier cut g on R. Passing to a common Cartier
multiple shows
\[
 \lambda_p=\lim_n\ell_{n,p}/n=(C\cdot_S R)_p,\qquad \lambda=\sum_p\lambda_p=C\cdot_S R=8-C^2\ge 8-16/a.
\]
The last inequality and equality iff a sole-support mate exists are
[R-0113](../../results/normal_carrier_hodge_and_exact_index.md), since
R is linearly equivalent to 2H_S-C. If mC~dH_S is a Cartier mate,
O_R(Z_m)=O_R(d). When R is smooth at every attachment this is the weighted
divisor-class condition sum lambda_p p ~_Q (4/a) H_R, with d=4m/a.

Let B=Z_1, b_p=ell_{1,p}, b=deg B and s_p=e_p-b_p. The saturated normal
multiplication flag [already in the corpus](symbolic_flag_cartier_index.md)
has E_n=J_n/J_{n+1}, free rank one on C, and defect d_{n,p} for
E_1^n -> E_n. The class of q generates the generic first layer and has
vanishing b_p in E_1: in the local equation its first-layer coefficient
is r(0,t) divided by the gcd of r(0,t), h(0,t,0). In particular
s_p=min(e_p,ord h(0,t,0)). The residual length is the colength of q^n in
E_n, as is also seen by the lattice calculation below. Hence
\[
 \ell_{n,p}=nb_p+d_{n,p},\qquad nb_p\le\ell_{n,p}\le ne_p.
\]
This is the same saturated defect, interpreted on the fixed residual,
not an independent new defect. The lengths are superadditive by
multiplication; their limiting slope is periodic as above. By the
[actual symbolic index criterion](symbolic_flag_cartier_index.md#reading-the-index-from-a-length-n-lci-thickening-and-the-carrier-symbol),
because the common first-symbol order is s_p, the actual index r_p
is the least positive n with ell_{n,p}-ell_{n-1,p}=e_p. In particular
\[
 \lambda_p=b_p+d_{r_p,p}/r_p,\qquad d_{r_p,p}=s_p+d_{r_p-1,p}.
\]
The index itself is recovered from an additive period, not necessarily
from the first residual scheme.

## Maximal slope with a prescribed first layer

For each p with s=s_p>0 set
\[
 \rho_p=\min\{si+j:r_{ij}\ne0\},\quad r(x,t)=\sum r_{ij}x^it^j.
\]
Equivalently rho is the intersection of R with a general smooth germ
x=gamma(t) of order s. Here s<=rho<=e=e_p. For a>=5, every nonzero
subdivisor B<=D occurs, and even fixing the entire first normal
derivative with gcd D-B, the general lift is normal Q-Cartier along C
and has
\[
 \ell_{n,p}=n(e-s)+\sum_{i=0}^{s-1}\left\lfloor \frac{ns+i}{s+\rho_p}\right\rfloor\quad(s>0),\qquad \ell_{n,p}=ne_p\quad(s=0).
\]
Consequently
\[
 \lambda_{\max}(B)=b+\sum_{s_p>0}\frac{s_p^2}{s_p+\rho_p},\qquad N/2<\lambda_{\max}(B)\le(N+b)/2.
\]
The local upper slope bound holds in every degree for normal Q-Cartier
lifts in this setup; attainment with prescribed derivative uses a>=5.
A general unrestricted lift is smooth along C, B=D and Z_n=R intersect nC.
The strict lower estimate for the **maximum** is not a lower bound for
special lifts. Since N/2>8-16/a, every fixed B has a general lift missing
the mate target.

### Lattices distinguish partial sums from individual layers

Put V=C[[t]], K=C((t)). Solve F=0 formally for x=psi(t,q) over K,
with initial coefficient -h(0,t,0)/r(0,t). Let M_j be the image of
the completed carrier in K[q]/(q^{j+1}); the kernel is the symbolic
ideal of order j+1. Indeed q is a generic uniformizer along C, and
the finite symbolic quotient is pure along the smooth curve. Completion
is compatible with these symbolic ideals: the completed quotient has
a filtration with free rank-one factors on C[[t]], hence is still
primary along the completed C and has the correct generic length.
Set P_j=V[q]/(q^{j+1}). The projection M_j -> M_{j-1} is onto, and qM_j
identifies with M_{j-1}. Modulo q, the torsion in M_j/qM_j is
(x)/(x I_{Z_j/Q}), of length ell_j. The constants split off, so
\[
 \operatorname{length}_V(M_n/P_n)=\sum_{j=1}^n\ell_{j,p}.
\]
Equivalently the coefficient lattice of the kernel of
M_j -> M_{j-1} in order j is t^{-ell_j}V, by taking the difference
of the two lattice colengths. This also proves the q^j interpretation
in E_j above.

With r fixed, M_n is spanned over V by x^i q^j with i+j<=n.
Recursive implicit division by r(0,t) bounds the pole order of
[q^i]psi by (2i-1)e (induct on i: in xr a nonlinear term is a
product of at least two positive-order coefficients; in qh the
total order drops by at least one). Only finitely many t-shifts are
therefore needed modulo P_n. Their principal parts form a finite
matrix polynomial in the relevant coefficients of h, with fixed
denominators. Specialization cannot increase its rank. For each n
the sum of the first n lengths is bounded by that of any lift with
the marked general model below (the conditions for that model form
a nonempty dense open in the relevant local coefficient space).
Divide by n(n+1)/2 and pass to the Cartier-period slopes. This
justifies comparison without claiming termwise semicontinuity.

### The general local marked singularity

For s=0 the surface is regular at p and the first layer contributes e.
For s>0 choose a lift of x modified by a constant multiple of q if
needed so ord h(0,t,0)=s (only needed when s=e). With the first normal
derivative fixed, varying the xq coefficient makes y=h(x,t,0) a
coordinate; y=0 gives a general germ x=gamma(t) of order s. Use y
instead of x. The equation has shape
\[
 F=A(t)+yB_0(t)+y^2 U_0(y,t)+yq+q^2 V_0(y,t,q).
\]
Here ord A=s+rho, ord B_0>=rho (differentiation of xr lowers its
weighted order by at most s). The Hessian in y,q is invertible for
general V_0(0); the critical section over t vanishes to order at least
rho. The critical value is A mod t^{2rho}. When rho=s choose V_0(0)=0:
the critical y has order >s, so the degree-2s critical value is that
of A and is nonzero. Thus generically it has order s+rho. The
parameterized formal Morse lemma gives, up to units,
\[
 UV=t^k,\quad C:(U,V)=(t^s,t^{k-s}),\qquad k=s+\rho.
\]
Indeed the two transverse derivatives on C have common vanishing
s, preserved by the coordinate changes, and ord U+ord V=k; scale
by reciprocal units. This is the classical marked A_{k-1,s}
model (s<=k/2). Its local Cartier index is k/gcd(k,s).
The marked classification and index are established in
[Jaffe, Thm 4.1 and Props 5.2–5.3](https://arxiv.org/pdf/alg-geom/9410008);
the parameter-Morse recognition is also
[Brevik–Nollet, Thm 2.6](https://arxiv.org/pdf/1208.0269).
Finite index in the completed local ring descends by faithful
flatness: a symbolic ideal whose completion is principal is cyclic
by Nakayama and is invertible in the original local domain.

Use the quotient U=u^k,V=v^k,t=uv of weights (1,-1) modulo k.
The reduced inverse divisor of C is w=u^{k-s}-v^s; the cyclic cover
is unramified at its generic points. A principal generator of mC pulls
back to w^m times a unit, which can have weight ms only if ms=0 modulo
k; conversely w^m is invariant and cuts mC when ms=0 modulo k. Invariants of symbolic order n
are w^n times weight-ns series. For r_n the residue of ns modulo k,
the latter module is generated by u^{r_n},v^{k-r_n} (factor uv and
kth powers from monomials). On w=0, with order normalized by t,
the smallest possible coefficient order is
\[
 c_n=\min(r_ns,(k-r_n)(k-s))/k,\qquad c_1=s^2/k.
\]
On the possibly several inverse branches the two monomial orders
agree branchwise; coefficients invariant on C lie in C[[t]],
and a minimum-order monomial realizes the minimum. Relative to
the nth power of a generator of E_1, the nth layer gains
nc_1-c_n orders. The q class has vanishing e-s in E_1, so
ell_n=n(e-s)+nc_1-c_n. Division with remainder gives the floor sum
above, and its slope e-s+s^2/k. This agrees with the classical
marked intersection correction s(k-s)/k (not a new ADE formula).
The inequalities e/2<=e^2/(e+s)<=e-s+s^2/(s+rho)<=e-s/2 give the
bounds on the sum, strict at some p because b>0.

### Global interpolation and normality

N_C/P3=O(7)^2 by [R-0020](../../results/quartic_conormal_characteristic_jump.md).
The two first-derivative entries have degree N-1, projecting to the
fixed derivative with divisor D; their common divisor A=D-B cannot
be all of D. For a>=4 the correction H|_C ranges over all sections
of O_C(N-2) (restriction from Q uses H^1(O_Q(a-3,a-5))=0).
Prescribe vanishing along A of length <=N-1 by interpolation,
avoiding every extra vanishing in D-A; if length A=N-1 the
extra vanishing to D is impossible by the splitting. This prescribes
the gcd, not arbitrary independent higher jets.

For a>=5 the corrections with first derivative unchanged are
q H^0(I_C(a-2)); I_C is generated by q and the cubics because
restriction to Q yields O_Q(2,0). They vary the xq and q^2
coefficients independently at each specified point. Intersect
finitely many nonempty open conditions (not simultaneous independent
jet interpolation at every point). Bertini gives regularity off Q
because q^2 times forms of degree a-4 are available. On each
component of R away from C the normal derivative can be varied and
is generically nonzero (I_C(a-2) globally generated there).
On C only finitely many points are singular. A reducible or repeated
hypersurface in P3 would be singular along a curve, hence the lift is
integral; R1 and S2 give normality. The marked models give finite
Cartier index along C. This proves attainment even with the full
first derivative prescribed.

## Visible smooth contacts and reduced attachment

If R is smooth at p with b_p>0, **every** lift with this first layer
has
\[
 \ell_{n,p}=nb_p+(e_p-b_p)\lfloor n/2\rfloor.
\]
For s=0 this is smoothness along C. Otherwise e>s>0 implies
r_x(0,0) is a unit. The ratio u(t)=r(0,t)/h(0,t,0) vanishes;
on q+u(t)x=0 the equation is x^2 times a unit. Hence this is locally
the Cartier divisor 2C, cutting length e+b_p on R; apply the period
formula. In particular the sum of (e_p+b_p)/2 over visible smooth
contacts is a lower bound on lambda for every such lift, strict if
any other contact remains (positive Cartier-cut length there).
This is an all-lift obstruction whenever that lower bound exceeds
the mate target. If R is smooth along all D, a mate must omit at least one point from
B, since otherwise the exact visible sum is greater than the target.
Writing E_vis=sum_{b_p>0} e_p, the necessary first-layer test is
\[
 E_{\mathrm{vis}}+b<16-32/a.
\]
Thus the integer sum is at most 9 for a=5 and 10 for a=6. For R
smooth along D the general maximum is (N+b)/2; varying B gives, for example, slopes N and (N+1)/2.

Now suppose D is reduced, so x,r are transverse coordinates on Q.
The transverse Hessian of xr over q is invertible. Formal Morse
over q yields XY=q^{k_p}, after a unit change preserving q=0 and
the two branches modulo q. The critical value has finite order k_p
by normality (identically zero would give a nonnormal completed ring);
k_p=1 precisely at a smooth point. Here C=(X,q), R=(Y,q).
In the cyclic cover X=u^{k_p},Y=v^{k_p},q=uv symbolic order along
C is u-order. Modulo q the (n+1)-st symbolic ideal is generated
by X^{ceil((n+1)/k_p)}. Dividing by X gives the equality of schemes
on R (smooth at D)
\[
 Z_n=\sum_{p\in D}\lfloor n/k_p\rfloor p,\qquad \lambda=\sum_{p\in D}1/k_p.
\]
The k_p are the actual local Cartier indices. They need not be
independent for different p on a global carrier.

For smooth R with reduced D, a>=5, choose a first derivative
singular at just one contact p. Each integer 2<=k_p<=a-2 occurs
with this derivative fixed. Choose a linear form M nonzero at p
and L vanishing at p whose differential in the affine chart equals
a nonzero multiple of dq at p. In increasing order j=2,...,a-2
add a scalar multiple of q^2 L^{j-2} M^{a-j-2}.
Along the critical section over q the leading L-order is one.
The critical value in degree j changes by a nonzero scalar multiple;
lower coefficients are preserved. For j>=3 the shift of the
section is O(q^{j-1}), and the resulting change of the value beyond
evaluation on the old section has order >=2j-2>j. For j=2 its
leading perturbation is constant in the transverse variables.
Cancel successively before the desired order and make that one
nonzero. Smoothness on Q off p follows from the fixed section and
derivative; p is an isolated A singularity. Every projective
singular curve would meet Q, so the carrier is normal integral.
Thus for a>=m+4, indices m+1 and m+2 give the same
Z_1,...,Z_m but different slopes. No degree-independent finite
prefix determines the slope, even with fixed section and derivative.

## Scope and sources

The companion target and index are already R-0113; the local ADE
correction and index are classical; the [saturated flag](symbolic_flag_cartier_index.md)
and [quasiprimitive residual cycles](../../results/quasiprimitive_residual_cycles.md)
already give the underlying multiplication defect. The fixed-section
comparison, exact visible-contact and finite-prefix statements are
the additional deductions. See the [all-normal-lift exclusion](fixed_quadric_residual_jacobian.md)
for a distinct global consequence. The minimum slope and simultaneous
index realization over arbitrary special R are not determined. No
conclusion about nonnormal carriers or a quadric section containing
multiple copies of C follows. Source: December 18, 2026 chat research
note “What does the quadric section determine?” (STCI-fixed-residual-growth.tex);
no priority claim.
