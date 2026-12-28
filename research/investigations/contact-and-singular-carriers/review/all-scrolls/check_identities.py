"""Exact algebra for the line-scroll proof. Run with python3 -B and SymPy."""

from sympy import Matrix, diff, expand, resultant, symbols


def check(expr):
    assert expand(expr) == 0, expr


x, y, u, v, s, t, c, a, z, d, j, T = symbols("x y u v s t c a z d j T")
alpha, beta, h, h1, h2, vk, vl, vl1, delta = symbols("alpha beta h h1 h2 vk vl vl1 delta")


def mark(x):
    return Matrix([1, x, x**3, x**4])


def tangent_frame(x, a, b):
    return mark(x).diff(x) + Matrix([0, 0, a, b])


def chord(x, y):
    return Matrix([0, 1, x**2 + x*y + y**2, x**3 + x**2*y + x*y**2 + y**3])


def project(V, x, y):
    W = V - V[0]*mark(x) - (V[1] - x*V[0])*chord(x, y)
    return W[2:, :]


def determinant(*vectors):
    return Matrix.hstack(*vectors).det(method="berkowitz")


U = mark(x)
check(determinant(U, U.diff(x), U.diff(x, 2), U.diff(x, 3)) - 72*x**2)
for entry in (mark(y) - U - (y-x)*chord(x, y)):
    check(entry)

p = u**3
J = v**3
D = u*v*(s*v+t*u)
check(s**3*p*J**2 + 3*s*t*p*J*D + t**3*p**2*J - D**3)
check(resultant(y**2 + x*y - d, j-y**3, y) - (j**2 + 3*x*j*d + x**3*j - d**3))
P = alpha - 3*x*u - u**2
Q = beta - 6*x**2*u - 4*x*u**2 - u**3
qvec = project(tangent_frame(x, alpha, beta), x, x+u)
check(qvec[0] - P)
check(qvec[1] - Q)
check(x**3 + beta - x*alpha - (x+u)**3 - (Q-x*P))

K = 6*x**2 - 3*x*h
N = Matrix([0, 0, 1, h])
Vk = N + vk*U.diff(x)
Vl = N + Matrix([0, 0, 0, h1*delta+h2*delta**2/2]) + (vl+vl1*delta)*U.diff(x).subs(x, x+delta)
det = expand(determinant(U, Vk, mark(x+delta), Vl))
check(det.coeff(delta, 1))
check(det.coeff(delta, 2) + h1 + K*(vk+vl))
check(det.coeff(delta, 3) + h2/2 + K*vl1 - (3*x*h1-4*x+h)*vk + 2*(4*x-h)*vl)

e, f = symbols("e f")
Pt = project(chord(x, u) + Matrix([0, 0, 0, e]), x, y)
Pc = project(chord(y, v) + Matrix([0, 0, 0, f]), x, y)
J = (x+y+u)*(x+y+v) - (x**2+x*y+y**2)
check(determinant(Pt, Pc) - (u-y)*(v-x)*(v-u)*J - Pt[0]*f + Pc[0]*e)

# A diagnostic without a mate. The parameters t,c have ramification 2 and 4.
# The equal-mark factor occurs once and two unequal-mark arcs have nonunit ratio.
Pt = project(tangent_frame(x, t, t), x, y).subs({x: t**2, y: c**4})
Pc = project(tangent_frame(y, c, c), x, y).subs({x: t**2, y: c**4})
remainder = (determinant(Pt, Pc)/(t**2-c**4)).cancel()
assert remainder.as_numer_denom()[1] == 1
for sign in [1, -1]:
    assert expand(remainder.subs(t, sign*c**2)).coeff(c, 5) == 3
check((remainder.subs(t, z*c**2)/c**5).cancel().subs(c, 0) - (2*z**2+1))
check((Pt[0].subs(t, z*c**2)/c**2).cancel().subs(c, 0) - z)
check((Pc[0].subs(t, z*c**2)/c).cancel().subs(c, 0) - 1)

# Optional elementary completion.
V = tangent_frame(x, -2*x*(x-a), -(3*x+a)*x*(x-a))
for entry in V - Matrix([0, 1, x**2+2*a*x, x*(x+a)**2]):
    check(entry)
for entry in diff(U + (T-x)*V, x) - Matrix([0, 0, 2, 3*x+a])*(T*(x+a)-2*a*x):
    check(entry)

print("All polynomial identities and the ramified diagnostic passed.")
