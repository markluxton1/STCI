# How the two endpoints constrain a mate on a quintic

Let \(k\) be algebraically closed of characteristic different from two and put
\(C_\pm=[s^4:s^3t:st^3:\pm t^4]\). On the quintics \(G+LF\) of
[the quartic–quintic example](../../results/quartic_quintic_nonzero_first_moment.md),
the two curves stay tangent long enough to rule out a mate supported on
either one alone. The argument also gives linear conditions on any quintic
through both curves that could admit such a mate.

## Contact and the degree of a restriction

Suppose a proper mate of degree \(d\) cuts \(mC_+\) on a surface of
degree \(a\) containing both curves. Bézout gives \(ad=4m\). Restriction
to \(C_-\simeq\mathbf P^1\) gives a nonzero section of degree
\(4d=16m/a\). Consider a modification which is an isomorphism away from
the endpoints. If the strict surface is smooth at a common point of the
strict curves over an endpoint, and their contact length there is \(h\),
the restricted section vanishes to order at least \(mh\). Indeed the
pulled-back mate is divisible in the regular local ring by the \(m\)-th
power of the equation of the strict \(C_+\). The parameter on the strict
\(C_-\) is the original parameter. Thus the sum of these endpoint contacts
is at most \(16/a\). Interchanging the signs gives the same bound.

On a normal complex surface, this is the strict-curve contribution to
Mumford's intersection pairing on a resolution. Restricting the actual
mate uses just the smooth points of the partial modification and also
applies when the carrier is nonnormal elsewhere.
[Mumford, §II(b), pp. 17–18](https://www.numdam.org/item/10.1007/BF02698717.pdf#page=14)

## Two blowups for every quintic generator

The calculation works for the larger family
\[
 H=G_\kappa+LF,\qquad G_\kappa=(x^2+\kappa yw)H_U+(y^2+zx)H_h,
 \qquad L=\alpha z+\beta x+\gamma y+\delta w.
\]
The original generator family is \(\kappa=1\). At \(O=[1:0:0:0]\)
the branches are \(x=t,\ y=t^3,\ w=\pm t^4\). Blow up \(O\) and then
the common point of their strict transforms. The successive \(x\)-charts
give \(x=t,\ y=t^2Y,\ w=t^2W\). Here \(H_U=t^2(Y-t)\) and
\(H_h=t^5(tY^3-W^2)\), so \(F/t^2\) and \(G_\kappa/t^4\) both
reduce to \(Y\) at \(t=0\). Dividing \(H\) by its exact exceptional
power gives the following strict equations on \(t=0\).

| Conditions | Power removed | Strict equation modulo \(t\) |
| --- | --- | --- |
| \(\alpha\ne0\) | \(t^2\) | \(\alpha Y\) |
| \(\alpha=0,\ \beta\ne0\) | \(t^3\) | \(\beta Y\) |
| \(\alpha=\beta=0\) | \(t^4\) | \((1+\gamma Y+\delta W)Y\) |

Each has nonzero \(Y\)-derivative at the marked origin. The strict
surface is smooth there with local parameters \(t,W\). Its strict
branches have \(Y=t,\ W=\pm t^2\), so their intersection has length
two. At \(P=[0:0:0:1]\) use \(y=t,\ x=t^2X,\ z=t^2Z\) in \(w=1\).
Now \(H_h=t^2(t-X)\), \(H_U=t^5(Z^2-tX^3)\), and \(F/t^2,\ G_\kappa/t^4\)
reduce to \(X,-X\). The leading coefficients are \(\delta,\gamma,-1\)
in the corresponding cases, again giving a smooth chart with branches
\(X=t,\ Z=\pm t^2\). The chart calculation takes the closure away from
\(t=0\) by removing the full common power of \(t\).
[Affine blowup charts](https://stacks.math.columbia.edu/tag/01OF) ·
[Strict transforms](https://stacks.math.columbia.edu/tag/080C)

The contacts total \(2+2=4>16/5\). This excludes a mate supported only
on \(C_+\) or only on \(C_-\) for every \(\kappa,L\), in every degree.
The smooth charts also give regularity at the generic points of both
marked curves. On an integral member,
[section division](fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier)
therefore permits at most one direction of mate weights supported on
the pair. For \(\kappa=1\) the existing mate \(F\) determines the
[exact equations and weights](quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection).

## A necessary condition in the full quintic linear system

For an arbitrary quintic \(H\) through \(C_+\cup C_-\), set
\(t=x,\ u=y-t^3,\ v=w\) at \(O\), and reverse coordinates at \(P\).
The union has local ideal \((u,v^2-t^8)\), the intersection of the two
branch ideals \((u,v\mp t^4)\). Write
\[
 H=uA+(v^2-t^8)B,\qquad r=\min\{4,\operatorname{ord}_t A(t,0,0)\}.
\]
Changing the decomposition changes \(A\) by a multiple of \(v^2-t^8\),
so the first four coefficients on the axis are intrinsic to this
calculation. They also equal those of \(\partial_u H(t,0,0)\).

For \(0\le r<4\), take \(r\) successive marked charts
\(u=t^rU,\ v=t^rV\), using the original chart at \(r=0\).
The strict equation after division by \(t^{2r}\) is
\[
 U\,\frac{A(t,t^rU,t^rV)}{t^r}
 +(V^2-t^{8-2r})B(t,t^rU,t^rV)=0 .
\]
The coefficient of \(U\) at the origin is nonzero. The two branches
have \(U=0,\ V=\pm t^{4-r}\) on the smooth surface and retain contact
\(4-r\). For \(r=4\) take the lower bound zero. The restriction bound
at the two endpoints of a quintic now reads
\[
 (4-r_O)+(4-r_P)\le16/5,\qquad r_O+r_P\ge5 .
\]

Consequently quintics through the marked pair admitting a singleton
mate lie in the union of the four linear spaces
\(r_O\ge i,\ r_P\ge5-i\), \(1\le i\le4\). Each has codimension five
in this full quintic linear system. Indeed \(H_U\) times
\(z^2,zx,x^2,zy\) gives the four jets \(1,t,t^2,t^3\) at \(O\) and
zero jets at \(P\). At \(P\), \(\partial_x H_U=-3x^2\) has order
at least six on the axis, and \(H_U\) itself has order nine. The
reversed products of \(H_h\) give the four independent jets at \(P\),
up to sign, and vanish to the required order at \(O\). These conditions
are necessary for a mate on one marked quartic alone. A carrier with a
single realized two-component weight ratio can lie outside the union.
