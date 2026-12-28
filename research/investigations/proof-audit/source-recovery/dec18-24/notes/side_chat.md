
Log in
Sign up for free
This is a copy of a shared ChatGPT chat. It won't be added to memory.

Report conversation
Yesterday 11:26 AM
Worked for 1m 22s
I agree with treating the two degenerations separately. In fact, the geometry becomes clearer when we do.

There are three different objects here that we should distinguish: the transverse trajectories, their limiting directions, and the image of the intersection in the quotient.

1. What do the twisted cubic and conic mean?

Recall our parametrization

S
=
{
[
1
:
q
:
q
2
:
q
3
:
q
2
/
η
:
q
2
η
]
}
‾
.
There's a particularly nice geometric interpretation that I missed earlier.

Fix a quadric
Fix
q
=
q
0
 and vary
η
. Clearing denominators gives

[
η
:
q
0
η
:
q
0
2
η
:
q
0
3
η
:
q
0
2
:
q
0
2
η
2
]
.
This is a conic on
S
.

It parametrizes precisely the orbit quartics lying on the quadric

Q
q
0
=
V
(
x
y
−
q
0
z
w
)
.
Fix a cubic
Fix
η
=
η
0
 and vary
q
. We obtain

[
1
:
q
:
q
2
:
q
3
:
q
2
/
η
0
:
q
2
η
0
]
.
This is a twisted cubic on
S
.

It parametrizes precisely the orbit quartics lying on the cubic

K
η
0
=
V
(
z
y
2
−
η
0
x
2
w
)
.
These degrees have a geometric explanation. A Chow hyperplane associated with a general line in
P
3
 detects the orbit curves meeting that line. The line meets the swept-out quadric twice and the swept-out cubic three times. This is the defining incidence interpretation of Chow coordinates.

math.berkeley.edu

We therefore have two families of rational curves on
S
.


On
S
Swept-out surface in
P
3
Parameter
Conic	Quadric
q
Twisted cubic	Cubic
η
Each general conic meets each general twisted cubic in exactly one interior point, representing their common orbit quartic.

What does the blowup mean?
All of these conics pass through
e
4
,
e
5
. All of these twisted cubics pass through
e
0
,
e
3
.

The blowups separate the members of these families at their common boundary points.

In particular, the exceptional twisted cubic over
e
4
 parametrizes the family of conics passing through
e
4
.

That is the distinction between the trajectory and its limiting direction.

Is everything retained?
Almost. Suppose we push toward
e
4
 via

(
u
,
v
)
⟼
(
t
u
,
t
v
)
.
In a suitable blowup chart, our coordinates are simply

(
q
,
v
)
⟼
(
q
,
t
v
)
.
The exceptional point remembers
q
. The transverse velocity remembers
v
, provided we retain the degeneration parameter.

Together they recover

u
=
q
v
.
So the limiting point together with its parametrized normal velocity recovers the original mark, even using just this one degeneration.

This is closely related to the standard deformation-to-the-normal-cone construction.

math.dartmouth.edu

2. What is the meaning of
H
τ
?

Yes, the hyperplane is preserved by our chosen realization of the transverse torus.

We have the two actions

T
C
:
[
z
:
x
:
y
:
w
]
↦
[
z
:
λ
x
:
λ
3
y
:
λ
4
w
]
,
T
⊥
:
[
z
:
x
:
y
:
w
]
↦
[
z
:
x
:
α
y
:
β
w
]
.
Consequently,

T
C
⋅
H
τ
=
H
λ
τ
,
T
⊥
⋅
H
τ
=
H
τ
.
Strictly speaking, realizing the quotient torus as a subgroup requires choosing a splitting, which these coordinates provide.

On the dense torus of
P
3
, we have an actual product decomposition

G
m
3
≃
G
m
,
τ
×
G
m
,
(
u
,
v
)
2
given by

[
1
:
τ
:
τ
3
u
:
τ
4
v
]
.
The plane
H
τ
 is a transverse slice of this product.

Every orbit quartic crosses its open torus exactly once, and every point of that open torus determines an orbit quartic.

In particular, each
H
τ
 provides a copy of the open Chow quotient inside
P
3
.

3. What happens for arbitrary
F
,
G
?

Your expectation is correct. Generally, their intersection projects to a curve in the Chow quotient.

Let

Y
=
V
(
F
,
G
)
,
Y
∘
=
Y
∩
G
m
3
.
We have two projections:

Y
∘
↙
↘
G
m
,
τ
S
∘
The left projection gives the longitudinal parameter. The right gives the orbit containing each point.

The finite scheme
Z
τ
 is a fiber of the left projection, viewed inside the target of the right projection.

As
τ
 varies, these finite schemes generally sweep out a curve in
S
.


Geometry of
Y
Behavior of
Z
τ
General intersection curve	Moving points sweeping out a curve
Curve contained in a quadric of our pencil	Moving points on a fixed conic
Curve contained in a middle cubic	Moving points on a fixed twisted cubic
Arrangement of orbit quartics	Stationary support
Singleton	One stationary support point
The scheme structure can still vary even when the support is stationary.

4. Separate the two questions
I would start with just the quadric degeneration.

Push
Z
τ
 toward
e
4
, blow up, and retain its limiting divisor on the exceptional curve
E
4
.

As
τ
 varies, this gives a correspondence

Γ
q
⊂
P
τ
1
×
E
4
.
There is a very concrete interpretation back in
P
3
. Fixing
τ
 and
q
 defines the line

L
τ
,
q
:
{
x
=
τ
z
,
y
=
(
q
/
τ
)
w
.
Thus
Γ
q
 records precisely which of these lines meet the intersection in the dense torus, followed by taking closure.

Independently, the middle cubic degeneration gives

Γ
η
⊂
P
τ
1
×
E
3
,
where the corresponding fibers in
P
3
 are conics

{
x
=
τ
z
,
y
2
=
η
τ
2
z
w
.
So the two questions have genuinely different geometric content. One is about intersection with a two-parameter family of lines, the other with a two-parameter family of conics.

I'd investigate the line family first. It lets us study a single transverse degeneration using the ordinary Chow form of
F
∩
G
, while retaining the longitudinal parameter. We can understand that geometry on its own before asking what compatibility the conic family imposes.

This content isn’t available in this view.

Sources

# Response annotations:
Each item contains text selected from an earlier Codex response and may include a user comment. Treat items as Annotation 1, Annotation 2, and so on in array order. Use every selection as context and address every comment. For every annotation you address, include `:codex-annotation{index="N" id="ID"}`, where N is its one-based array position and ID is its exact id (omit the id attribute if absent). Do not use unstructured annotation labels.
<response-annotations>
[{"id":"e1a4ba60-d263-4d09-9d95-aad58f14c1e5","text":"Each general conic meets each general twisted cubic in exactly one interior point, representing their common orbit quartic.","annotation":"What about on the boundary of S? If we were in projective space, we'd expect 6 points of intersection, counted with multiplicity. I have a feeling that's important - it would tell us the conic and cubic also have\nBut to ensure I'm following - we've identified the locus of orbits that lie on a given quadric and the locus of orbits that lie on a given cubic. We'd expect that to be a curve of degree 6. If we have the unique orbit from the interior of the Chow quotient, then we should pick up two lines along the boundary.","source":{"bodyOffsets":{"startOffset":1649,"endOffset":1772},"messageId":"8ce38863-9144-5e99-a0c8-62cab8c23715","startOffset":1649,"endOffset":1772}},{"id":"697dc764-ef29-41d1-acfd-0604070142f1","text":"exceptional twisted cubic over \\(e_4\\) parametrizes the family of conics passing through \\(e_4\\).","annotation":"Weird and interesting - for the quadrics, we blow up one of the common points the conics pass through and we get the twisted cubic. But the twisted cubic is parameterizing cubics in P^3. Does the blow up of the other point give you a conic? And why do we choose just one of the two for each pair?\n\nEither way, it sounds like our parameterization spaces are actually the boundary of the chow quotient once we blow up. \n\nAnd that makes me wonder if there's a way to think of the blow up as a quotient of some other space.","source":{"bodyOffsets":{"startOffset":2015,"endOffset":2114},"messageId":"8ce38863-9144-5e99-a0c8-62cab8c23715","startOffset":2015,"endOffset":2114}},{"id":"53e11da6-c835-44fe-bae4-f8683d16c8c3","text":"n particular, each \\(H_\\tau\\) provides a copy of the open Chow quotient inside \\(\\mathbf P^3\\).","annotation":"I wonder if there's a way to make this almost canonical - eg - can we project from a point onto H_tau so that the fibers are T_C?","source":{"bodyOffsets":{"startOffset":3936,"endOffset":4032},"messageId":"8ce38863-9144-5e99-a0c8-62cab8c23715","startOffset":3936,"endOffset":4032}},{"id":"7a54c4c0-77eb-4330-b2f4-8eed2324cb05","text":"Geometry of \\(Y\\)\tBehavior of \\(Z_\\tau\\)","annotation":"And this is where i get confused - for most choices of F, G, we'd expect a curve in S, but in the cases we care about, we get points. I wouldn't expect to have different image dimension if we used a family of general intersection curves. It just seems to violate the upper semi continuity of fiber dimension.","source":{"bodyOffsets":{"startOffset":4708,"endOffset":4746},"messageId":"8ce38863-9144-5e99-a0c8-62cab8c23715","startOffset":4708,"endOffset":4746}}]
</response-annotations>

## My request:
but yeah, let's address those comments and then look at the line family

Worked for 3m 43s
I think this changes our starting point substantially. In particular, I found an existing theorem that gives
S
10
 a much stronger interpretation for our purposes.

S
10
 is the toric Hilbert scheme of our rational quartic.

So we have arrived at a compactification that parametrizes the limiting multigraded ideals of individual orbit quartics, including information that the Chow quotient forgets.

1. Why exactly these ten rays?
Consider the grading matrix

A
=
(
1
1
1
1
0
1
3
4
)
.
The relation lattice
L
=
ker
⁡
Z
(
A
)
 has rank two, with Gale dual

B
=
(
2
3
−
3
−
4
1
0
0
1
)
.
Its rows are precisely the four rays of our original Chow fan.

Now apply three established results:

Maclagan–Thomas, Theorem 1.1. The toric Hilbert scheme of a rank-two lattice is smooth and irreducible.
Their Lemma 3.10. Its Gröbner fan is obtained by inserting the Hilbert basis rays into each chamber of the Gale dual fan.
Stillman–Sturmfels–Thomas, Theorem 4.1. The normalization of the coherent component is the toric variety of the Gröbner fan.

arxiv.org
+2
Computing those Hilbert bases gives exactly your ten rays.

Consequently,

S
10
≃
Hilb
⁡
A
.
The morphism

S
10
⟶
S
4
is therefore the toric Hilbert–Chow morphism.

This explains why resolving our particular linear systems required exactly the minimal resolution.

2. The two green rays recover our missing cubic
Recall

η
=
U
2
V
=
z
y
2
x
2
w
.
The corresponding character has kernel generated by
(
1
,
2
)
.

Thus the two green rays resolve precisely the middle cubic pencil

[
x
2
w
:
z
y
2
]
.
The involution becomes particularly simple in our coordinates:

ι
(
q
,
η
)
=
(
q
,
η
−
1
)
.
We now have six distinguished linear systems rather than five.


System	Degree	Weight	Parameter
Quadric	2	4
q
First cubic	3	3
U
Middle cubic	3	6
η
Opposite cubic	3	9
V
2
/
U
3
First quartic	4	4
[
1
:
U
:
V
]
Opposite quartic	4	12
[
1
:
V
2
/
U
3
:
V
3
/
U
4
]
There is another explanation for this list. These are exactly the six Graver degrees of our grading matrix, as can be checked from its rank-two relation lattice.

Haiman–Sturmfels, Proposition 5.2, proves that the Graver degrees suffice to determine the toric Hilbert scheme through the appropriate compatibility equations.

math.berkeley.edu

So our particular collection of quadrics, cubics and quartics has an intrinsic algebraic justification.

3. What the green rays actually remember
Consider the degeneration

q
⟶
0
,
η
=
λ
≠
0.
Equivalently,

U
=
λ
q
,
V
=
λ
q
2
.
The Chow limit is always
4
L
03
.

But taking the multigraded ideal limit gives

I
λ
=
(
x
y
,

x
3
,

y
3
,

z
y
2
−
λ
x
2
w
)
.
These are distinct fourfold structures supported on the same line.

The original five maps cannot distinguish them. The middle cubic pencil does.

This is particularly relevant to our earlier discussion about how much multiplicity information can reasonably be retained.

The exceptional divisor over
4
L
03
 is recording actual differences between limiting scheme structures.

4. The divisor classes on
S
10
Using
(
q
,
η
)
 as torus coordinates, the ten-ray fan becomes especially convenient.

We can construct
S
10
 from

P
q
1
×
P
η
1
by blowing up its four corners, then two further infinitely near points over the corners with
q
=
0
, along the transforms of
η
=
0
,
∞
.

Write

F
 for the quadric pencil class.
M
 for the middle cubic pencil class.
E
i
j
 for the total exceptional classes over the four corners.
J
0
,
J
∞
 for the last two exceptional classes.
Here the indices are the corresponding values of
(
q
,
η
)
.

The divisor classes of our six systems are


Linear system	Divisor class on
S
10
Quadric
F
Middle cubic
M
First cubic
P
+
F
+
M
−
E
00
−
E
∞
∞
Opposite cubic
P
−
F
+
M
−
E
0
∞
−
E
∞
0
First quartic
N
+
P
+
+
F
−
J
0
Opposite quartic
N
−
P
−
+
F
−
J
∞
Let
H
 denote the pullback of the Chow hyperplane class.

These calculations give two particularly simple identities:

H
=
N
+
+
N
−
−
F
and

H
=
−
K
S
10
+
F
.
The second identity is worth remembering. The Chow embedding is closely related to the anticanonical system of our resolved quotient.

As checks,

H
2
=
6
,
H
⋅
F
=
2
,
H
⋅
M
=
3.
These recover the Chow surface degree, our conics and our twisted cubics respectively.

5. Do multiplication maps recover the higher equations?
We can already see something useful from the first identity:

N
+
+
N
−
=
H
+
F
.
Both sides correspond to degree-eight, weight-sixteen equations upstairs.

But the two multiplication maps behave differently.


Multiplication map	Rank	Target dimension
H
0
(
N
+
)
⊗
H
0
(
N
−
)
8	9
H
0
(
H
)
⊗
H
0
(
F
)
9	9
I checked this directly against the monomial bases.

The product of the two quartic nets misses exactly the monomial

(
x
y
)
3
(
z
w
)
.
The quadric pencil multiplied by our Chow hyperplane system recovers it.

This illustrates why retaining all these systems together is worthwhile. Even when two decompositions give the same divisor class, their multiplication maps can produce different subspaces.

6. The connection to arbitrary-degree arrangements
Here is where the Hilbert scheme interpretation becomes particularly helpful.

Let

R
=
k
[
z
,
x
,
y
,
w
]
with the grading above, and write
R
d
,
ℓ
 for its degree-
d
, weight-
ℓ
 component.

Every occupied bidegree gives a tautological quotient line bundle
L
d
,
ℓ
 on
S
10
.

In this setting, the toric monomial description of global sections gives

R
d
,
ℓ
≃
H
0
(
S
10
,
L
d
,
ℓ
)
.
The relevant polygon is the integer hull of

{
(
j
,
k
)
∈
R
≥
0
2
:
3
j
+
4
k
≤
ℓ
,
2
j
+
3
k
≥
ℓ
−
d
}
.
Its lattice points correspond to the monomials
U
j
V
k
. This is the standard toric global-sections dictionary applied to our grading.

acdc.amherst.edu

Consequently, for a reduced arrangement corresponding to marks
Z
⊂
S
10
∘
,

I
(
C
Z
)
d
,
ℓ
≃
H
0
(
S
10
,
I
Z
⊗
L
d
,
ℓ
)
.
This also works for finite subschemes of the quotient torus when we take their invariant scheme-theoretic inverse images and closures.

It doesn't automatically capture arbitrary non-invariant thickenings of an arrangement.

7. Incorporating this into our two-quotient picture
We now have the following objects.


Space	Information retained
S
4
Orbit cycles
S
6
Quadric markings and both quartic nets
S
8
Both outer cubic markings
S
10
Full multigraded orbit ideals and middle cubic markings
B
Transverse joining lines
X
Incidence between joining lines and points of
P
3
There is also a direct connection to the exceptional multiplicities we calculated in the previous turn.

For a monomial

z
a
x
b
y
j
w
k
of degree
d
, its orders along our two skew lines are

j
+
k
,
d
−
j
−
k
.
These are measured by precisely the two exceptional rays

(
1
,
1
)
,
(
−
1
,
−
1
)
of
S
10
, after accounting for the monomial used to trivialize the relevant line bundle.

So the exceptional contributions in our joining-line construction are already encoded in the divisor geometry of the resolved Chow quotient.

I would now make
S
10
 our primary parameter surface.

The important distinction is that the Hilbert scheme theorem settles why our six systems control the ideals of individual orbit quartics and their toric limits. What remains is to understand how simultaneous vanishing at several marks interacts with multiplication of sections, and how the two original equations of a CI constrain that interpolation.

The natural next object is the collection of vector bundles

f
∗
L
d
,
ℓ
,
f
:
S
10
⟶
P
q
1
.
Their fibers describe how equations restrict to the family of orbit quartics on a fixed quadric. Their splitting should connect directly to the binary forms on the joining-line bundle
X
→
B
.

That would put both descriptions of our intersection problem over the same quadric pencil, in arbitrary degree.


Sources
here's more from a different chat:&#x20;



There is a nice surprise: the two quartic nets do not require any additional blowups beyond those we already introduced for the quadric pencil. The cubic pencils require two more rays.



Moreover, resolving the five maps gives us a fairly natural ruled surface with an interpretation for every exceptional divisor.

## 1. The five maps

Write

\[ U=\frac{x_0^2x_2}{x_1^3},\qquad V=\frac{x_0^3x_3}{x_1^4}. \]

The five maps are

| Linear system         | Map on the dense torus    |
| --------------------- | ------------------------- |
| Quadric pencil        | \([U:V]\)               |
| First cubic pencil    | \([1:U]\)               |
| Opposite cubic pencil | \([1:V^2/U^3]\)         |
| First quartic net     | \([1:U:V]\)             |
| Opposite quartic net  | \([1:V^2/U^3:V^3/U^4]\) |

The standard construction here is the common refinement of the inverse images of the target fans, or equivalently the normalization of the graph closure. This follows from the toric morphism criterion in Cox–Little–Schenck, Toric Varieties, Theorem 3.3.4. The underlying Chow quotient construction is already covered by KSZ theory.&#x20;

math.ucdavis.edu+1



So the construction itself is established mathematics. What we are investigating is the particular geometry obtained from our five linear systems.

## 2. The resulting fan

Original Chow fan

Quadric and quartic refinements

Cubic refinements

We now have eight rays, eight maximal cones, and seventeen toric strata.



Call the resulting surface \(S_8\).

## 3. Why the quartic nets are already resolved

The first quartic net is simply the birational map to \(\mathbb P^2\) with torus coordinates \(U,V\). Its target fan requires the rays

\[ (1,0),\quad(0,1),\quad(-1,-1). \]

The opposite net is obtained by the lattice involution

\[ A= \begin{pmatrix} -3&2\\ -4&3 \end{pmatrix}, \qquad A^2=I. \]

Its fan requires

\[ (-3,-4),\quad(2,3),\quad(1,1). \]

The union of these two fans is exactly our six-ray refinement \(S_6\).



Consequently,

\[ \boxed{ S_6\simeq \overline{\Gamma(\phi_-\circ\phi_+^{-1})}^{\,\nu} } \]

where the graph is taken in \(\mathbb P^2\times\mathbb P^2\).



In other words, the two quartic nets together recover a compactification that dominates the normalized Chow quotient and resolves the quadric pencil automatically.



This is considerably more interesting than an arbitrary resolution of singularities.

## 4. What the exceptional divisors remember

In the two quartic parameter planes, retain the distinguished points

\[ O=[1:0:0],\qquad P=[0:0:1]. \]

The birational transformation between the planes is

\[ [W:U:V]\dashrightarrow[U^4:WUV^2:WV^3]. \]

Its base points are precisely \(O\) and \(P\).



This gives a particularly simple interpretation of the five maps:

- The quadric pencil is the pencil of lines through \(O\) in either quartic plane.
- Each cubic pencil is the pencil of lines through \(P\) in its respective quartic plane.

Thus \(S_8\) is also the common toric refinement of two projective planes, each blown up at its two distinguished points.



The four new divisors have the following interpretations.

| Exceptional ray | Limiting Chow cycle    | Additional marking retained |
| --------------- | ---------------------- | --------------------------- |
| \((1,1)\)     | \(L_{01}+3L_{13}\) | Quadric parameter           |
| \((-1,-1)\)   | \(3L_{02}+L_{23}\) | Quadric parameter           |
| \((0,-1)\)    | \(4L_{03}\)         | First cubic parameter       |
| \((-2,-3)\)   | \(4L_{03}\)         | Opposite cubic parameter    |

Here \(L_{ij}\) denotes the coordinate line joining \(p_i\) and \(p_j\).



In particular, the most degenerate Chow cycle \(4L_{03}\) has two distinct exceptional divisors above it, distinguishing degenerations according to their opposite cubic markings.

## 5. Should we resolve the remaining singularities?

Remarkably, we need only two more rays:

\[ (1,2),\qquad(-1,-2). \]

Green rays resolve the remaining two ordinary A₁ singularities, producing a smooth surface S₁₀.

Every adjacent pair now has determinant one.



In fact, \(S_{10}\) is already the minimal toric resolution of the original normalized Chow quotient. We did not introduce any unnecessary blowups in resolving the five maps.



The two green divisors do not carry any new markings from the five linear systems: all five maps are constant along each of them. This distinguishes their role from that of the red and blue divisors.

## 6. The smooth ruled surface

The quadric pencil gives a morphism

\[ f:S_{10}\longrightarrow\mathbb P^1,\qquad \lambda=U/V. \]

It has two disjoint sections of self-intersection \(-3\) and two reducible fibers.

The numbers indicate self-intersections of the fiber components. Both special fibers are reduced.

The two special fibers are chains of rational curves:

\[ f^{-1}(0):\quad (-1)-(-2)-(-2)-(-2)-(-1), \]

\[ f^{-1}(\infty):\quad (-1)-(-2)-(-1). \]

Our original quadric \(Q\) corresponds to the smooth fiber over \(\lambda=1\).

## 7. The additional rays have a symmetry interpretation

This is perhaps the most interesting part.



The involution exchanging the opposite quartic nets acts by

\[ \iota:(U,V)\longmapsto \left(\frac{V^2}{U^3},\frac{V^3}{U^4}\right). \]

It preserves the quadric parameter and acts on each fiber by

\[ U\longmapsto\frac{1}{\lambda^2U}. \]

It therefore:

- Exchanges the two boundary sections.
- Reverses both chains of special-fiber components.
- Preserves the middle component of each chain.

Those middle components are exactly the two green rays.



Moreover, assuming characteristic zero, the fixed locus on the dense torus consists of two curves

\[ \frac{U^2}{V}=1,\qquad \frac{U^2}{V}=-1. \]

Their closures give two additional sections of the ruling. They meet the middle components of the special fibers at distinct points.



Their degeneration directions are precisely

\[ \pm(1,2). \]

So even the last two rays have an intrinsic geometric justification: they separate the limiting fixed points of the involution exchanging the two quartic nets.

## Where I would go next

We now have the sequence

| Surface       | Geometry retained                                     |
| ------------- | ----------------------------------------------------- |
| \(S_4\)     | Chow cycles                                           |
| \(S_6\)     | Both quartic nets and the quadric pencil              |
| \(S_8\)     | Both cubic pencils as well                            |
| \(S_{10}\) | Smooth geometry and separated symmetry-fixed sections |

I would focus on \(S_{10}\) and study the divisor classes of the five linear systems together.



In particular, the three pencils and two nets give five globally generated line bundles on a single smooth surface. We can ask how their sections and multiplication maps relate to spaces of invariant homogeneous equations in arbitrary degree.



That could give us a geometric way to study the ideals of arrangements on the quotient, without having to reconstruct the equations degree by degree.



The fan calculation and symmetry description are established by the explicit lattice computation above. The proposed connection to arbitrary-degree complete intersections is still to be developed.

I think this gives us a much better way to bring together the two quotients we were discussing.

The ruling on
S
10
 is precisely what relates the orbit quartics to the joining lines. And it gives us a uniform description of the spaces of equations in arbitrary degree.

1. The two quotients have the same Cox coordinates
Write

R
=
k
[
z
,
x
,
y
,
w
]
.
Recall our two surfaces

S
4
, the normalized Chow quotient parametrizing orbit quartics.
B
=
P
1
×
P
1
, parametrizing lines joining
L
01
 and
L
23
.
Something quite useful happens here.


S
4
B
Cox ring
k
[
z
,
x
,
y
,
w
]
k
[
z
,
x
,
y
,
w
]
First grading
(
1
,
1
,
1
,
1
)
(
1
,
1
,
1
,
1
)
Second grading
(
0
,
1
,
3
,
4
)
(
0
,
0
,
1
,
1
)
Irrelevant ideal
(
z
,
x
)
(
y
,
w
)
(
z
,
x
)
(
y
,
w
)
For
S
4
, this follows directly from the four rays of the original fan.

By Cox's homogeneous coordinate ring construction, Proposition 1.1 and Theorem 2.1, both are geometric quotients of the same open set by their respective tori. Both fans are simplicial.

arxiv.org
+1

In particular, putting

Ω
=
P
3
∖
(
L
01
∪
L
23
)
,
we have

S
4
=
Ω
/
T
C
,
B
=
Ω
/
T
L
,
where
T
L
 scales
y
,
w
 together.

Both actions preserve

q
=
x
y
z
w
.
This explains intrinsically why the quadric pencil keeps appearing.

2. The sixth linear system
I would include our middle cubic pencil alongside the five systems from the other chat.

Put

η
=
U
2
V
=
z
y
2
x
2
w
.
Then

U
=
η
q
,
V
=
η
q
2
.
All six systems acquire particularly simple expressions.


System	Coordinates
Quadric
[
1
:
q
]
First cubic
[
1
:
η
/
q
]
Middle cubic
[
1
:
η
]
Opposite cubic
[
1
:
1
/
(
q
η
)
]
First quartic
[
1
:
η
/
q
:
η
/
q
2
]
Opposite quartic
[
1
:
1
/
(
q
η
)
:
1
/
(
q
2
η
)
]
The middle cubic pencil requires precisely the two green rays

(
1
,
2
)
,
(
−
1
,
−
2
)
.
So every exceptional divisor in the minimal resolution has a direct interpretation in terms of our equations.

Moreover,
T
L
 acts on these coordinates by

(
q
,
η
)
⟼
(
q
,
t
η
)
.
The general fibers of the quadric ruling on
S
10
 are exactly the closures of the
T
L
-orbits.

Conversely, the curves

D
q
=
{
b
c
=
q
a
d
}
⊂
B
are closures of
T
C
-orbits on the joining-line quotient.

That is the symmetry I think we should exploit.

3. What happens in arbitrary degree?
The applicable general theory here is Petersen–Süß, Proposition 3.23, which describes sections of invariant Cartier divisors on complexity-one torus varieties using line bundles on the quotient curve.

arxiv.org

Our particular surface makes this explicit.

Let
L
d
,
ℓ
 denote the line bundle on
S
10
 corresponding to degree-
d
, weight-
ℓ
 equations.

Consider the ruling

f
:
S
10
⟶
P
q
1
.
I get the following splitting:

f
∗
L
d
,
ℓ
=
⨁
0
≤
n
≤
d
w
n
≥
0
O
P
1
(
w
n
)
where

w
n
=
min
⁡
{
n
,
d
−
n
,
ℓ
−
3
n
,
d
+
3
n
−
ℓ
}
.
Here
n
 has a geometric meaning. It is the degree in the second pair of coordinates
y
,
w
, hence the weight for the joining-line torus.

Indeed, a monomial with those three gradings necessarily has the form

z
d
−
ℓ
+
2
n
+
k
x
ℓ
−
3
n
−
k
y
n
−
k
w
k
.
The allowable values of
k
 form an interval of length
w
n
.

Moving one step along that interval replaces
x
y
 by
z
w
.

Consequently, each summand is a complete linear system in the quadric pencil.

This gives the following dictionary.


Linear system	Pushforward along
f
Quadric pencil
O
(
1
)
Each cubic pencil
O
⊕
O
Each opposite quartic net
O
⊕
O
(
1
)
Chow hyperplanes,
(
6
,
12
)
O
⊕
O
(
3
)
⊕
O
(
8
,
16
)
O
(
1
)
⊕
O
(
4
)
⊕
O
(
1
)
In particular, the twisted cubic in our original Chow coordinates is explained by that middle
O
(
3
)
 summand.

4. Recovering the arrangement ideal from the two quartic planes
There is also a particularly clean answer to our original question about recovering the ideal.

Let
Z
 be our arrangement of marks, and let
J
+
,
J
−
 be their affine ideals in the two quartic parameter planes.

A weight-
ℓ
 form of degree
d
 admits two expressions on the dense torus:

F
=
z
d
−
ℓ
x
ℓ
P
+
(
U
,
V
)
,
F
=
y
4
d
−
ℓ
w
ℓ
−
3
d
P
−
(
U
′
,
V
′
)
.
The transition between them is

P
−
=
η
−
d
q
ℓ
−
2
d
P
+
.
Consequently, the entire weight component of the arrangement ideal is recovered by imposing

P
+
∈
J
+
,
η
−
d
q
ℓ
−
2
d
P
+
∈
J
−
.
The second membership is interpreted in the opposite plane's coordinates.

Geometrically, the first plane ensures regularity along
y
=
0
,
w
=
0
. The opposite plane ensures regularity along
z
=
0
,
x
=
0
.

Together they check every coordinate divisor.

This works in arbitrary degree, including for a prescribed finite transverse scheme whose invariant closure we want to take.

5. Do the six systems generate everything by multiplication?
There is a subtle obstruction here.

Consider the opposite cubic pencil and first quartic net:

⟨
y
3
,
x
w
2
⟩
⋅
⟨
x
4
,
z
2
x
y
,
z
3
w
⟩
.
These give six independent sections of bidegree
(
7
,
13
)
.

But the full space has dimension seven.

The missing section is

z
x
3
y
2
w
.
Interestingly,

(
z
x
3
y
2
w
)
2
=
(
x
4
y
3
)
(
z
2
x
2
y
w
2
)
.
Thus the associated polygons add correctly, and the divisor classes add correctly, while multiplication misses an interior lattice point.

There is an established theory of this phenomenon called atomic fibers. Maclagan's Corollary 3.6 guarantees finiteness for our nonnegative grading matrix.

arxiv.org

I checked our particular grading computationally. There are 39 indecomposable weight spaces under exact multiplication, including the four coordinate spaces, with the largest occurring in degree 12.

So the six systems resolve the geometry of all the maps. Recovering all their sections requires some additional work.

6. What this gives us for complete intersections
This is where I would return to
F
,
G
.

For a reduced arrangement with marks
Z
, we have

I
d
,
ℓ
=
H
0
(
P
q
1
,
f
∗
(
I
Z
⊗
L
d
,
ℓ
)
)
.
Each mark modifies a completely explicit split vector bundle on the quadric parameter line.

If several marks lie on the same quadric, they impose conditions on the same fiber. If they exhaust its dimension, that quadric becomes a forced factor of the corresponding weight component.

There is also an existing result directly relevant to our singleton problem. Hellus–Hübl, Theorem 1.2, proves in characteristic zero that if two homogeneous equations cut out our rational quartic set-theoretically, both the lowest-weight pair and the highest-weight pair have common divisors containing the quartic.

citeseerx.ist.psu.edu

On
S
10
, those common divisors become two curves through our distinguished mark.

I think that is the next geometric question worth pursuing.

What does the ruling force on those two common curves, given that all the intermediate weight components come from the same two homogeneous equations?

We now have a surface on which to study both curves, a common parameter line, and explicit vector bundles controlling every intermediate component. The remaining difficulty is understanding their compatibility, particularly when the complete-intersection scheme structure varies along the orbit.


Sources
test

I'm here, Mark. I can see the parent conversation and the
S
10
 discussion.


ChatGPT is AI and can make mistakes.

New chat
Images
Shopping
Plugins
See plans and pricing
Help

Deep research
Settings
Get responses tailored to you
Log in to get answers based on saved chats, plus create images and upload files.


Chat with ChatGPT
This conversation is read-only.
