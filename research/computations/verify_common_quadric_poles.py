"""Exact arithmetic controls for common-quadric higher cancellation.
This checks the displayed numerical examples, not the geometric proofs.
"""

# Partial pole example (36,17).
a, b = 36, 17
m, d = a * b // 4, a + b - 2
y1, y2 = 34 * 3, 34 * 12
assert (y1, y2) == (m - d, 3 * m - d)
assert 46 * 2 <= y1 <= 46 * 3 and 46 <= y2 <= 46 * 12
assert all(45 - j >= 34 or j >= 12 for j in range(46))
assert min(y2 - N - 11 * (N // 2) for N in range(1, y1 // 2 + 1)) == 82

# Order seven: arithmetic proof in text reduces b to 8, 6 <= a <= 8.
possibilities = [(a, 8) for a in range(6, 9) if (5*a-6) % 6 == 0]
assert possibilities == [(6, 8)]
a, b = possibilities[0]
m, d = a*b//4, a+b-2
assert (m-d, 3*m-d) == (0, 24)

# Full poles: class test passes, pointwise mark test fails.
a, b, N = 8, 30, 24
m, d = a*b//4, a+b-2
assert (m-d, 3*m-d) == (N, 6*N)
marks = 6+3
assert marks * ((m-(N+1)+N)//(N+1)) == 18
assert 2*6+5 == 17

# Simultaneous disappearance family: symbolic identity sampled in integers.
for s in range(2, 10):
    for l in range(2, 10):
        for p in range(1, 2*s-2):
            e = 2*s-2-p
            N = s*l-1
            y = (l-1)*(e+p)+p*l*(s-1)
            assert y == N*p+(l-1)*e
            assert N*p <= y <= N*p+(N//2)*e
# Grid: count exceptional nonpole lines and required singular crossings.
a, b = 8, 24
l, m, d = a-2, a*b//4, a+b-2
N = (3*m-d)//l
assert N*l == 3*m-d and N == 19
J0 = N//2
T = (l*J0-(m-d)+J0-2)//(J0-1)
assert (J0, T, T-2, l*(T-2)) == (9, 5, 3, 18)
print("Common-quadric numerical controls passed")
