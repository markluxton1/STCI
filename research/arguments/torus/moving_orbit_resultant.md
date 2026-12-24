# Recovering the cycle with the moving orbit resultant

**Scope.** Over an algebraically closed field of characteristic zero, proper homogeneous pair \(F_a,G_b\) whose entire reduced support consists of the translated smooth quartics with homogeneous marks \([w_i:u_i:v_i]\), \(w_i u_i v_i\ne0\). Write \([Y]=\sum_i n_i[C_i]\) and \(m=\sum_i n_i=ab/4\). The recovered homogeneous object is the existing intermediate-plane Chow form
\[
 \mathcal C_Y(X,Y',W)=\prod_i(w_i X+u_iY'+v_iW)^{n_i}.
\]
We work on the affine trivialization \(w_i=1\) to calculate a polynomial resultant in the quotient plane and its affine shears; this is an exact local model including its coordinate axes, not an identification of this plane with the full compactified Chow quotient. We recover multiplicities of the cycle, not arbitrary primary structures. The [normal degree comparison and vertical cost](normal_direction_contact_cost.md) concern the other, ambient blowup.

## Existing theory

The [orbit endpoint interpolation proof](orbit_endpoint_interpolation.md) already identifies the endpoint components in the scalar determinant and finds multiplicities through interpolation on the endpoint schemes. [D’Andrea–Sombra, Theorems 1.1 and 1.4](https://www.maia.ub.edu/~sombra/publications/SparseResultants/SparseResultants.pdf) supply the sparse Poisson and hidden-variable product formulas under nonvanishing of the directional resultants; [D’Andrea–Jeronimo–Sombra, Theorem 3.12](https://arxiv.org/abs/2004.14622) gives an initial-part factorization for the universal sparse resultant. The specialized system here has prescribed positive-dimensional components. We use the elementary DVR determinant and the intersection proof below to retain endpoint boundary divisors and the new pole factor. There is no claim of novelty for the elimination principles or for the [intermediate-plane Chow polynomial](chow_section_spectral_geometry.md#the-intermediate-plane-zero-cycle-chow-form) itself.

## Arbitrary equations before the whole-support hypothesis

The December 24, 00:02–00:19 UTC chat asked which translates a general
surface contains, and how to separate a common surface factor from an
intersection supported on an arrangement. The recovered coefficient
formula uses the same local chart as above. For a form of ordinary degree
\(d\), write
\[
 F(1,t,ut^3,vt^4)=\sum_{w=0}^{4d}t^w P_w(u,v),\qquad
 P_w=\sum_{i+j+k+l=d,\ j+3k+4l=w}c_{ijkl}u^kv^l.
\]
On the dense projective torus a translate is the entire parameter
fiber over \((u,v)\in(k^*)^2\). Its closure is contained in \(V(F)\)
exactly when all these coefficients vanish there. This is simply the
coefficient version of the existing
[weight-space evaluation](single_orbit_hilbert_surface.md#two-plane-charts-and-multiplication-of-weight-spaces);
it is not a new bound on generator degrees.

For an arbitrary pair put \(R=k[u^{\pm1},v^{\pm1}]\),
\(K=\operatorname{Frac}(R)\), \(I=(F|_T,G|_T)\subset R[t^{\pm1}]\)
and \(J=(P_w,Q_{w'})\subset R\). The notation \(F|_T\) means the
above dehomogenized Laurent polynomial, not an invariant equation.
The standard UFD and Gauss-lemma tests distinguish two kinds of common
divisorial component *on the torus*: a common nonunit irreducible factor
of all coefficients of both rows is invariant; a nonunit common gcd
over \(K[t^{\pm1}]\) gives a component dominating the mark torus.
Neither test includes a shared coordinate-plane factor in projective
space. Checking \(\gcd(F,G)=1\) in the homogeneous ring includes those
factors as well.

For \(E=I\cap R\), the classical
[Closure Theorem (Cox–Little–O'Shea, Ch. 4, §7)](https://www-users.cse.umn.edu/~reiner/REU/REU2018notes/CoxLittleOSheaIVT_Chap4.pdf)
identifies \(V(E)\) with the closure of the projection of the intersection;
one applies it to the affine torus using inverse-coordinate equations.
When the projective pair is proper, its intersection is pure of
dimension one. Thus a finite \(V(E)\) (possibly empty) means every
nonempty torus component is a whole parameter fiber: a closed curve in
a one-dimensional torus is the entire fiber. In that case
\(\sqrt E=\sqrt J\). Conversely under properness \(V(J)\) must be
finite (an invariant family over a positive-dimensional base would
give a surface component), so equality of radicals implies finiteness.
The chat's reported equivalence must retain properness. Projection
closure is not in general the projected set, and finite projection is
not an assertion about lengths or reconstruction of embedded ideals.

One must **separately** check that the projective intersection has no
curve contained in the coordinate boundary (restrict to each of the four
coordinate planes). With properness and this check, purity identifies
the whole support with the closures of the torus fibers. Without it, the
explicit [quadric–middle-cubic control](single_orbit_hilbert_surface.md#the-six-systems-and-the-hilbert-fan)
has a single torus mark but two extra boundary lines. This is why the
whole-support premise used below is not equivalent to the torus
coefficient test alone.

The reported endpoint resultant necessary condition belongs to the
binary normalized rows below: in the whole-support case there can be
no projected height-one component from an interior root, so only
endpoint divisors supply the scalar resultant. This necessary support
condition alone says nothing about all isolated projected marks or
ambient boundary curves. The exact moving formula below supplies
multiplicity only with the stronger whole-support hypotheses.
The original chat's full endpoint-resultant formula was not recovered;
the existing determinant proof is retained rather than inferring
a more general converse from the excerpt.

## The scalar determinant, its exceptional coefficient, and a moving direction test

The [fixed toric blowups](chow_quotient_fan_and_blowup_comparison.md) resolving the spectral character leave an interior mark untouched. For a chosen mark its ordinary quotient-plane blowup sees the first normal directions; over the punctured parameter line it agrees with the ambient orbit blowup, but at the ends their frames differ.

In the affine chart use \(p=(u,v)\). Evaluate each equation on \([1:t:ut^3:vt^4]\), remove its own least power of \(t\), and homogenize in the parameter \([s:t]\), using its weight width \(d\), respectively \(e\). Call the resulting binary rows \(f(p;s,t),g(p;s,t)\). Keep their actual polynomial coefficients in \(k[u,v]\), without extra coordinate factors or Laurent rescalings. Define
\[
 R(p)=\operatorname{Res}_t(f,g).
\]
For one constant binary row use the constant-power convention; both widths zero gives the empty determinant \(1\).

In \(\mathbf A^2_p\times\mathbf P^1_t\) this pair has no common divisor: over \(st\ne0\) the substitution is the isomorphism onto the chart \(z=1,x\ne0\), including \(u=0\) or \(v=0\), and by the whole-support hypothesis there are only the lines over the actual marks. Each normalized row has nonzero initial/terminal coefficient polynomial, so no full endpoint surface can be a component. The incidence is a pure complete-intersection curve with the entire parameter lines above \(p_i\) and possibly components lying in the two endpoint surfaces. Define the polynomials \(R_0,R_\infty\) by pushing forward those endpoint curve cycles to \(\mathbf A^2_p\), retaining their generic intersection weights, including any components in the coordinate boundary. Empty cycles give \(1\); polynomial equations are defined up to scalar.

Then \(R\doteq R_0R_\infty\), where \(\doteq\) denotes equality up to nonzero scalar. Indeed, over a height-one DVR in \(k[u,v]\), the incidence is finite over the base and only the endpoint components can contribute. The Koszul sequence twisted by \(d+e-1\) has left term \(\mathcal O(-1)\) with vanishing cohomology; its pushforward presents the finite module of the intersection by the Sylvester matrix. The order of its determinant equals the module length, giving the summed pushforward weights. The argument also works when one width is zero. For both widths zero the two coefficient equations cut a finite zero-cycle in the affine plane times the parameter, and no endpoint curves occur. Orders of \(R\) are not merely first-row gcd orders.

### Blow up a single interior mark

Let \(p\) be an actual mark, with orders \(r,s\) and length \(n_p\). In this paragraph the symbol \(s\) for the second order is independent of the homogeneous parameter coordinate. Over the blowup of \(p\) in the quotient plane, pull back the two binary rows and divide each by its own exceptional factor of order \(r,s\). These orders are the minimum coefficient orders, since over the punctured parameter line the family agrees with the ambient torus. Thus the scalar determinant loses \(re+sd\) powers of a local exceptional parameter, and the remaining exceptional order of the determinant is
\[
 \lambda=\operatorname{ord}_p R-re-sd .
\]
The divided pair is proper: no component of the product exceptional divisor belongs to both equations, by the definition of the separate generic orders, and there was no common divisor away from it.

The strict intersection's exceptional cycle in \(\mathbf P^1_t\times\mathbf P^1_{\rm dir}\) has the two degrees \((\lambda,n_p-rs)\), measured by projection to the direction and base of the graph respectively. To see the first, localize the quotient blowup at the generic point of its exceptional divisor and use the same height-one Sylvester/determinant length calculation. Its fiber is finite (at least one divided row is not identically zero in the parameter there). Nonexceptional components meet the divisor only in a proper closed set, so this length counts precisely the weight times the direction degree. To see the second, use the plane blowup intersection formula at a general orbit parameter: the full plane intersection at the mark has length \(n_p\), the product of normal orders is \(rs\), and the remaining strict intersection lies in the direction projective line. Counting at a general parameter includes each horizontal component with multiplicity and excludes the finitely many vertical components. For \(r=s=1,\ n_p>1\), a unique graph of degree \(\delta\) occurs with weight \(n_p-1\) and
\[
 \lambda=(n_p-1)\delta+\widetilde v .
\]
Here \(\widetilde v\) is the actual vertical weight in the quotient-product model, not that in the ambient model at the endpoints. For \(\delta>0\), \(n_p\le1+\lfloor\lambda/\delta\rfloor\); for \(\delta=0\) the graph is contracted by projection to the direction and invisible to this term of the scalar determinant.

A general test graph of degree \(k\) on this product is represented by a basepoint-free pair of binary forms of degree \(k\). It has intersection with the exceptional cycle
\[
 L_k=\lambda+k(n_p-rs).
\]
Indeed a component of direction degree \(\lambda_i\) and base degree \(b_i\) meets the graph in \(\lambda_i+kb_i\), by the equation of the graph of bidegree \((k,1)\) in base/direction order. Realize the graph locally by pulling the divided equations to the total space of \(\mathcal O(-k)\) using the given direction vector. Count the local lengths on the zero section. Generality avoids the finitely many nonexceptional attachments and singular points of the exceptional components, and does not coincide with a component; for \(k=0,1\) the family is basepoint-free and generic intersections with components not contracted by its ruling have the indicated multiplicities. Since the proper strict complete intersection is Cohen--Macaulay, the local cuts compute its weighted cycle. Therefore
\[
 \boxed{n_p=rs+L_1-L_0.}\tag{3}
\]
A fixed direction can count variation, but a degree-one moving direction also counts a constant graph.

The fixed-quadric comparison uses a smooth local arc \(p(h)\) not contained in \(R=0\). Remove the smaller order \(c\) along the arc from **both** rows, so at least one row has nonzero specialized binary polynomial. The resulting incidence is finite over the arc near \(h=0\); the scalar scaling rule and DVR calculation give finite length \(\operatorname{ord}_h R(p(h))-c(d+e)\). This applies to a \(q=\text{constant}\) arc wherever it meets that hypothesis. It is not the cycle multiplicity of the other projective translates and does not apply to an entire arc within the endpoint divisor.

## One moving resultant without knowing the marks

Choose an affine coordinate \(x\) on the parameter line with pole at a general **interior** value \(t_*\). In this section \(x\) denotes that parameter coordinate, not an ambient coordinate. Denote the finite positions of the old endpoints by \(x_0,x_\infty\). Transform the rows as binary forms of their original widths \(d,e\), then dehomogenize in the new \(x\)-chart. Set \(A_f=\deg_{u,v}f,\ A_g=\deg_{u,v}g\) using total degree. The coordinate change is invertible on each binary width and does not change these quotient total degrees. For constant \(P,Q\in k^2\), put
\[
 R_h(p)=\operatorname{Res}_x\bigl(f(p+h(P+xQ),x),\,
                                 g(p+h(P+xQ),x)\bigr)
\]
in expanded degrees \(d+A_f,e+A_g\). These degrees, not just the old ones, are required. A generic \(t_*\) and generic nonzero \(Q\) give nonvanishing top quotient forms of both rows at \(t_*\) evaluated in direction \(Q\): the top degrees are nonzero coefficient binary forms before this coordinate change. A generic interior slice has finite intersection exactly at the actual marks by the entire-support hypothesis.

The exact factorization, up to a scalar depending on the fixed coordinate change, row normalizations and \(Q\), is
\[
 \boxed{\begin{aligned}
 h^{-A_fA_g}R_h(p)={}&c(Q)\,
 R_0(p+h(P+x_0Q))R_\infty(p+h(P+x_\infty Q))\\
 &{}\cdot\prod_i \det(Q,p+hP-p_i)^{n_i},\qquad c(Q)\ne0.
 \end{aligned}}\tag{4}
\]

**Away from \(h=0\).** For fixed allowed \(Q\), at \(x=\infty\) the two leading coefficients in the enlarged binary degrees are nonzero scalars times \(h^{A_f},h^{A_g}\), independent of \(p,P\). They are units over \(k[p,h,h^{-1}]\), so there is no infinity root. At finite \(x\) the substitution is an automorphism of the affine incidence ambient space over \(h\ne0\), with inverse given by subtraction. At each old endpoint it translates the corresponding endpoint component by the same vector \(h(P+x_iQ)\) and preserves its projection multiplicity, including coordinate-boundary factors. The line over an actual mark \(p_i\) now maps isomorphically to the moving affine line \(p_i-hP-hxQ\), with generic length \(n_i\) unchanged; its equation is \(\det(Q,p+hP-p_i)=0\). If lines coincide their weights add. Over the generic point of each projected height-one component the DVR determinant argument counts these exact weights. There are no other factors. The residual unit in \(k[p,h,h^{-1}]\) has form \(c\,h^\nu\).

**At \(h=0\): the pole correction.** Take general \(p\), including the conditions that \(R(p)\ne0\), the test line \(p+zQ\) misses the finite slice support at \(t_*\), and \(\det(Q,p-p_i)\ne0\) for every mark. Specialization \(h=0\) in the enlarged degrees appends \(A_f,A_g\) powers of the local infinity parameter to the original binary rows. Therefore only \(x=\infty\) can support an intersection at \(h=0\). In \(y=1/x\), the lowest homogeneous forms of the pulled rows at \(y=h=0\) are
\[
 y^{A_f}f(p+(h/y)Q,t_*),\qquad
 y^{A_g}g(p+(h/y)Q,t_*),
\]
where evaluation at \(t_*\) uses the leading coefficient of each transformed original binary form. To check the leading forms, multiply the affine rows by \(y^{d+A_f},y^{e+A_g}\): terms of lower degree in the transformed \(x\) variable have extra \(y\)-powers, and \(hP\) raises the total local order. The displayed initial forms, homogeneous of degrees \(A_f,A_g\), have no common factor. For \(y\ne0\) this follows from the chosen line missing the finite slice intersection; at \(y=0\) the two top quotient forms at direction \(Q\) are nonzero. They therefore form a regular sequence and the local intersection length is \(A_f A_g\) (the Hilbert series of the associated graded gives this product). The augmented degree resultant computes that length by the same DVR argument over \(k[[h]]\), so \(\nu=A_f A_g\). Finally replacing \(p\) by \(p+hP\) in the case \(P=0\) accounts for all dependence on \(P\), proving (4). The entire pole factor is present even at general \(p\) with no actual mark and no endpoint contribution.

### Extracting one mark, all marks, and endpoint divisors

For a fixed test point \(p\) in the affine plane, choose \(P,Q\) general so that the two endpoint translations avoid the respective initial tangent cones at \(p\) and every determinant line for \(p_i\ne p\) has nonzero value there at \(h=0\). Also \(\det(Q,P)\ne0\). Formula (4) implies
\[
 \boxed{n_p=\operatorname{ord}_h R_h(p)-\operatorname{ord}_pR-A_fA_g,}\tag{5}
\]
with \(n_p=0\) off the actual support. In particular one must count both endpoint contributions when a false candidate lies on both divisors, and must not forget the pole correction for a general candidate. A nongeneric \(P,Q\) can increase the test orders.

For all marks at once, keep \(p\) variable and first divide in the polynomial ring before specializing. Formula (4) yields
\[
 \frac{[h^{A_fA_g}]R_h(p)}{R(p)}
   \doteq_Q\prod_i\det(Q,p-p_i)^{n_i}.
\]
The division holds coefficientwise in the direction variables: divide the numerator polynomial by the fixed polynomial \(R(p)\) using a monomial order on the two \(p\)-variables and its constant nonzero leading coefficient. The remainder specializes to zero for a dense open set of \(Q\) by (4), so every remainder coefficient vanishes. The quotient is consequently polynomial in \(p,Q\), before any specialization. Choose the affine line of direction representatives \(Q=(T,1)\) and then \(p=(-S,0)\). In the normalized chart \(w_i=1\) the right-hand factors are \(S+u_i-v_iT\). The omitted scalar depends only on \(Q\). After specializing it to this direction chart, the quotient is polynomial in \(S,T\); comparison of the coefficient of \(S^m\), which is 1 in the product of lines, shows that the omitted factor is itself polynomial in \(T\). Remove the content in \(T\) common to the coefficients in \(S\). This removes exactly the unwanted direction factor, since the product of lines is primitive over \(k[T]\) by its leading coefficient. Make the remainder monic in \(T\):
\[
 \mathcal P(S,T)=\prod_i(T-u_i/v_i-S/v_i)^{n_i}.
\]
Homogeneously the recovered polynomial is exactly \(\mathcal C_Y(X,Y',W)\) above: \(\mathcal P\) is proportional to \(\mathcal C_Y(-S,-1,T)\), and homogenization restores its degree \(m\). This identifies the extraction with the canonical intermediate-plane Chow form, rather than introducing an independent cycle parameter space. One can also obtain it by eliminating \(z\) on the single slice \(t_*\) along \(p+zQ\) and removing the direction-only content: for a generic direction the slice has exactly the finite zero-cycle of the marks, and a line projects its length with the same determinant argument. This often costs less than the full moving determinant, while (4) relates the extracted factors to the original endpoint divisors.

To remove the whole primary cycle at a chosen mark, divide the homogeneous Chow form by its full line power; the residual degree is \(m-n_p\). For the resulting nonempty cycle, let \(N\) be the number of distinct factors, \(j\) the number of distinct spectral points of \(\mathcal H(A,B)=\mathcal C(0,-B,A)\). The [existing stable log-zero cutoff](weighted_endpoint_conductor_cutoffs.md#multiplicity-and-stable-log-zero-cutoffs) and [stable marked log differential](marked_character_and_residual_tests.md#1-the-first-jet-couples-the-exceptional-curves) give \(j-1\) ordinary logarithmic zeros and \(N-j\) exceptional zeros, counted with multiplicity. Explicitly in the comparison chart its logarithmic differential is \(\sum_i n_i\,dT/(T-q_i-S/v_i)\) with \(q_i=u_i/v_i\). Each group of equal \(q_i=c\) gives the exceptional coordinate \(\xi=(T-c)/S\); remove the common \(S\)-power in the grouped polynomial and differentiate logarithmically in \(\xi\). A group of size \(r\) has \(r-1\) exceptional zeros because its numerator has that degree and its pole and infinity residues are nonzero signed sums of positive weights. On the ordinary component the same argument gives \(j-1\) with residues grouped by spectral point. If a component has only two punctures, its log zero count is zero; if all spectral labels collide, interpret the main two-puncture component by the same rule (or contract it in the stable model). The empty residual has no zeros and is not included in the formulas \(j-1,N-j\). These exceptional test lines in the dual test plane are not the normal direction lines over a quotient mark.

For the endpoint separation take \(P=0\) and \(\widehat R_h=h^{-A_fA_g}R_h\). At general \(p\), logarithmic differentiation of (4) at \(h=0\) gives
\[
 \left.\partial_h\log\widehat R_h\right|_{h=0}
   = x_0\partial_Q\log R_0+x_\infty\partial_Q\log R_\infty .
\]
Together with \(\partial_Q\log R=\partial_Q\log R_0+\partial_Q\log R_\infty\) and \(x_0\ne x_\infty\), these determine the two directional derivatives separately. This retains divisor weights but does not reconstruct all endpoint scheme structures.

## Actual-pair controls and exact replay

### Identical scalar resultant and first rows at one mark, different Chow zero counts

Let \(b=12j,\ j\ge1,\ l=b/3,\ N=3b/4,\ D=b-3\). Use the cubic \(U=z^2y-x^3\) and the [monomial mate lifts](normal_direction_contact_cost.md#a-pure-constant-direction-with-one-unit-elsewhere) of
\[
 P_1=(1-v)^{N-1}(1+(N-1)v),\qquad
 P_2=(1-v)^2(1+2v)(1+v^{N-3}).
\]
Both have nonzero constant and leading coefficients and \(P_i'(0)=0\). Adjust each lift by subtracting a scalar multiple of \(Uy^{b-9}w^6\) so its normalized \(u\)-derivative vanishes at \((1,1)\); the normalized added term \((u-1)u^{b-9}v^6\) has derivative \(1\) there. Its \(v\)-derivative was already zero (a multiple root). Write \(H\) for the adjusted weight-\(3b\) lift of degree \(b\) and use
\[
 F=H+(z^D+w^D)U,\qquad G=F+U^l .
\]
The ideal equals \((F,U^l)\). Each root gives \(l\) times its multiplicity as the generic transverse length; the lengths exhaust \(b^2/4\) and there are no additional components. At \((1,1)\) the first rows of both pairs agree exactly and are nonzero generically, supplied by \((z^D+w^D)U\). They have constant kernel. The normalized binary equations in the \(t\)-chart are
\[
 f=(u-1)(1+t^{4D}v^D)+t^{3b-3}H(1,1,u,v),\qquad
 g=f+t^D(u-1)^l.
\]
The middle exponent \(3b-3<4D\) for \(b\ge12\). Both widths are \(4D\). Let \(a_{\rm top}=(u-1)v^D\). Over \(k(u,v)\), evaluate the second at the roots of the first:
\[
 R=a_{\rm top}^{4D}(u-1)^{4Dl}
       \Big(\prod_{\alpha:f(\alpha)=0}\alpha\Big)^D
   =(u-1)^{4D(l+1)}v^{3D^2}
\]
up to a nonzero constant, since \(\prod\alpha=v^{-D}\). Thus the scalar determinant, its quotient blowup pullback and its divided exceptional order for \(r=s=1\) coincide for the two pairs. But \(P_1\) has two distinct roots while \(P_2\) has \(N-1\): its other simple roots are \(-1/2\) and the \(N-3\) roots of \(1+v^{N-3}\), all distinct from each other and from \(1\) in characteristic zero. These are all on \(u=1\), so their spectral points are distinct. The ordinary log zero counts of the full cycles are respectively \(1\) and \(N-2\), in particular one and seven at \(b=12\). Both moments vanish. This demonstrates that even the scalar resultant and the common first rows at \((1,1)\) together need not determine the cycle or the zero count. It does not show failure of the stronger existing endpoint-scheme interpolation.

### Quartic–quintic check

Use the [known actual pair and endpoint calculation](orbit_endpoint_examples.md#the-quartic-and-quintic). With \(\tau=t^5\), the two rows are
\[
 \begin{aligned}
 f&=u-1+(u^2-v^2)\tau-v(u^3-v^2)\tau^2,\\
 g&=(1+\tau uv)(u-1)+\tau(1+\tau u^2)(u^3-v^2).
 \end{aligned}
\]
The widths in the orbit parameter \(t\) are ten (do not replace them by two in the moving construction). The existing scalar computation is \(R=(u-1)^{15}(u^3-v^2)^{15}\), and \(A_fA_g=4\cdot5=20\). Take \(t=2+1/x,\ P=(2,5),Q=(7,3)\). The exact replay gives

| Test point | \(\operatorname{ord}_p R\) | \(\operatorname{ord}_h R_h(p)\) | \(n_p\) by (5) |
|---|---:|---:|---:|
| \((1,1)\) | 30 | 53 | 3 |
| \((1,-1)\) | 30 | 52 | 2 |
| \((1,2)\) | 15 | 35 | 0 |
| \((2,3)\) | 0 | 20 | 0 |

The first two exhaust \(ab/4=5\), agreeing with the [independent weighted conductor recovery](weighted_endpoint_curve_contact.md). The line resultant on the \(t_*=2\) slice is \(-2^{45}T^{15}(S-T+1)^3(S+T+1)^2\). Removing direction content and normalizing gives
\[
 \mathcal P(S,T)=(T-1-S)^3(T+1+S)^2 .
\]
Its ordinary logarithmic zero is \(T=-1/5\), from \(3/(T-1)+2/(T+1)\).

Run `python research/computations/verify_moving_orbit_resultant.py` from the repository root with SymPy. This [supporting exact script](../../computations/verify_moving_orbit_resultant.py) checks the factorization as a polynomial in \(h\) at the four displayed points, the line projection, cubic lifts through degree twelve and the equal-degree control at degree twelve (the scalar formula at two specializations). These are finite exact checks, not a substitute for the general proof above.

## Limit of the recovery statement

The ordinary scalar determinant contracts the actual mark lines; the pole-corrected moving determinant projects them onto divisors and recovers their full weights, with all coordinate-boundary endpoint contributions retained. It does not recover primary scheme structure or by itself exclude a singleton. For a proposed singleton the condition in (4), after separating the endpoint contributions, is that all moving factors coincide to weight \(ab/4\), equivalently that the recovered homogeneous Chow form be one line to that power. Proving this impossible in all degrees remains open here; direction controls with vanishing first moment do not settle the nonzero-moment case.
