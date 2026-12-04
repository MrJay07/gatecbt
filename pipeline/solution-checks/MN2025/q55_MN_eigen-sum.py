# GATE 2025 MN Q55 - sum of the other two eigenvalues of A with f(x) = x^3 - 6x^2 + 11x - 6
coef = [1, -6, 11, -6]
f = lambda x: x**3 - 6 * x**2 + 11 * x - 6
roots = [r for r in range(-10, 11) if f(r) == 0]
print("integer roots:", roots)
print("trace = sum of eigenvalues =", -coef[1], "; product =", -coef[3])
print("sum of other two =", -coef[1] - 1)
