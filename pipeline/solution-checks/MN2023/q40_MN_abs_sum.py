# Q40: one-sided derivatives of f(x) = |x| + |x-1|
f = lambda x: abs(x) + abs(x - 1)
h = 1e-7
for x0 in (0.0, 0.5, 1.0):
    left = (f(x0) - f(x0 - h)) / h
    right = (f(x0 + h) - f(x0)) / h
    print("x0 =", x0, " f =", f(x0), " left =", round(left, 4), " right =", round(right, 4))
