# The actual finite graph and trace at the cusp

The finite graph can be studied without assuming a locally free
pushforward over the cusp. Its actual endpoint algebra has a single
possible gap in its multiplication traces. The two homogeneous equations
have not been shown to remove that gap in general. An explicit actual
family with both generator degrees at least eight does remove it despite
having a nonflat graph algebra: the nonflat directions are nilpotent and
make no contribution to the trace.

**Prior work and review.** The [residual-quadric comparison](quadric_residual_cartier_geometry.md)
owns the finite correspondence and effective Cartier criterion. The
[endpoint-coordinate account](chow_endpoint_coordinate_geometry.md) and
[spectral modules and cores](chow_endpoint_spectral_module_and_cores.md)
already treat finite modifications, generic traces and dualizing frames.
The explicit cusp order and its power-family decomposition below give
the new comparison; they do not reopen the parked duality calculation
as a proof of UM1. Independent reconstruction checked the local rings,
generic lengths, saturation, coefficient decomposition and trace formula.

## The actual graph is smaller than its normalization-base enlargement

Work over an algebraically closed field \(k\) of characteristic zero.
Let \(Z=V(F_a,G_b)\) be an actual proper homogeneous CI
with entire cycle \(\sum_i n_i[C_i]\), and
put \(m=\sum n_i\). Retain the homogeneous spectral marks
\([u_i:v_i]\); write \(q_i=u_i/v_i\) only on the interior chart.
At the endpoint \(w=1\), set
\[
 A=k[[z,x,y]]/(F,G),\qquad s=z/x.
\]
The reduced branches have \((z,x,y)=(a_i r^4,a_i r^3,q_i r)\),
where \(a_i,q_i\ne0\). Purity makes \(x,y\) nonzerodivisors.
Since \(y\) has order one on each branch, \(A\) is finite free
of rank \(m\) over \(k[[y]]\).

In its total quotient algebra, multiplication by \(s\) has
characteristic polynomial \(\prod_i(T-y/q_i)^{n_i}\).
Consequently \(s\) is integral and \(B=A[s]\) is finite over
\(A\). The same relation, rewritten monically in \(y\), makes
\(B\) finite over \(R=k[[s]]\). Purity makes it torsionfree,
hence free of rank \(m\), over this DVR.

The actual graph to \(X^\dagger\) has endpoint ring
\[
 \boxed{B^\dagger=A[s^2,s^3]\subset B=A[s],\qquad
        C=k[[s^2,s^3]]\subset R=k[[s]].}             \tag{G1}
\]
Indeed the target coordinates on its \(w=1\) chart are
\(s^4,s^3,s^2,y\), not \(s\). This distinction is necessary:
\(B^\dagger\) is finite and torsionfree over \(C\), but need
not be free. Moreover
\[
 B=B^\dagger+B^\dagger s,\qquad s^2B\subset B^\dagger.
\]
Thus \(B/B^\dagger\) is supported in the first cusp gap and
annihilated by \((s^2,s^3)\).

Over the regular base \(R\), the actual multiplication operator has
\[
 \chi_y(T)=\prod_i(T-q_i s)^{n_i},\qquad
 \operatorname{Tr}_{B/R}(y)=M_1s.                   \tag{G2}
\]
Every other coefficient of \(\chi_y\) already belongs to \(C\).
In fact there is an exact condition on the whole actual graph order:
\[
 \boxed{\operatorname{Tr}_{B/R}(B^\dagger)\subset C
                      \quad\Longleftrightarrow\quad M_1=0.} \tag{G3}
\]
For any formal expression in \(z,x,y,s^2,s^3\), the only reduced
branch contribution of order one in \(s\) comes from its common
linear-\(y\) coefficient. Its trace is that coefficient times
\(M_1s\). All other monomials contribute order zero or at least two;
generic nilpotent terms have trace zero. Conversely, \(y\) detects
the gap. This proves (G3), with the full weights \(n_i\).

Integral dependence alone does not prove (G3): the base \(C\) is
nonnormal. A monic annihilator over \(C\) need not be the
rank-\(m\) characteristic polynomial over its fraction field.
The condition asks for one coefficient, not flatness of the graph.

## An actual nonflat graph whose traces descend

Take the global pair
\[
 ((x^4-z^3w)^r,\ (y^4-zw^3)^e),\qquad r,e\ge2.    \tag{G4}
\]
It is a proper CI of degrees \((4r,4e)\), with entire cycle
\(re\) times each of the four quartics at \(q^4=1\).
Neither quartic belongs to the ideal as a generator. This uses the
known quartet and its powers, not a new class of balanced cycles.

On \(w=1\), put \(u=x-s^3\), \(v=y^4-s^4-su\). Then
\[
 B=R[u,v,y]/(u^r,v^e,y^4-s^4-su-v),                 \tag{G5}
\]
with the finite-algebra completion understood. It is \(R\)-free on
\(u^iv^jy^k\), where \(i<r,j<e,k<4\). This is the actual pure
graph enlargement: substitution gives
\((x^4-z^3)^r=x^{3r}u^r\), \((y^4-z)^e=v^e\).
The displayed algebra agrees with the graph after inverting \(x\),
and \(x=s^3+u\) is a nonzerodivisor, so saturation gives equality.

Since \(x=s^3+u\) and \(z=s^4+su\), the smaller actual graph is
\[
 B^\dagger=C[u,v,y,su],\qquad
 \boxed{B^\dagger\simeq C^{4e}\oplus R^{4e(r-1)}}  \tag{G6}
\]
as a \(C\)-module. In its unique basis expansion, the coefficients
with \(i=0\) belong to \(C\), while those with \(i\ge1\) may
belong to \(R\). This rule is preserved by
\(y^4=s^4+v+su\), so it defines a subalgebra containing the listed
generators. Conversely \(R=C+Cs\), and \(u,su\) supply every
allowed coefficient on a positive power of \(u\).

Its rank is \(4re\), but its minimal number of \(C\)-generators is
\(4e+8e(r-1)>4re\). Hence it is genuinely nonflat over the cusp
base. Nevertheless, for an element with basis coefficients \(a_{ijk}\),
\[
 \boxed{\operatorname{Tr}_{B/R}(b)=4re\,a_{000}(s)\in C
                    \quad(b\in B^\dagger).}        \tag{G7}
\]
Terms involving \(u\) or \(v\) are nilpotent and have trace zero;
\(y,y^2,y^3\) also have trace zero. The remaining coefficient is
in \(C\) by (G6). Equivalently,
\(\chi_y(T)=(T^4-s^4)^{re}\).

There is a structural reason. The ideal \(uB\subset B^\dagger\)
is nilpotent, and
\[
 B^\dagger/uB=C[v,y]/(v^e,y^4-s^4-v)
\]
is free of rank \(4e\) over \(C\). The \(u\)-filtration of
\(B\) has \(r\) identical generic layers. Its trace is therefore
\(r\) times the quotient trace: the directions responsible for
nonflatness do not affect it. No such filtration has been established
for an arbitrary actual pair.

## What the two-equation argument still has to force

The [crossed plane sections](chow_endpoint_plane_filtrations.md)
already retain both equations before passing to the strict graph:
\(F(sx,x,y,1),G(sx,x,y,1)\) give a plane CI of rank \(4m\).
Saturation by \(x\) selects the rank-\(m\) graph and removes an
endpoint part of rank \(3m\). The latter has nilpotent \(y\), so
it contributes zero to the trace. The full two-equation trace therefore
returns (G2); its Koszul presentation is not a two-equation presentation
of the saturated graph at the central fiber.

Classical nonflat determinantal-image theory supplies a square
presentation with regular determinant under relative perfectness of
grade one: [Kleiman–Lipman–Ulrich, Lemma 2.3](https://www.math.purdue.edu/~jlipman/papers/m-point.pdf).
That hypothesis is distinct from a Gorenstein source or target, and
has not been deduced here. It is a possible stronger method, not the
required conclusion. The relevant scalar target remains (G3).

The general endpoint CI duality over \(k[[y]]\) does not yet force
trace descent over the different base \(C\). The power family shows
how it can happen without cusp-flatness; it does not justify a general
splitting of the nilpotent directions. Thus the arbitrary homogeneous
two-equation implication remains open, with its actual graph and generic
lengths retained throughout.
