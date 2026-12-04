# GATE 2024 MN Q40: Simpson 1/3 rule on x^3+6 over [1,3], h = 1
f = lambda x: x**3 + 6
h = 1.0
S = h / 3 * (f(1) + 4 * f(2) + f(3))
exact = (3**4 / 4 + 6 * 3) - (1**4 / 4 + 6 * 1)
print(f"f(1),f(2),f(3) = {f(1)}, {f(2)}, {f(3)}")
print(f"Simpson = {S}, exact = {exact}, error = {abs(S-exact)}")
T = h / 2 * (f(1) + 2 * f(2) + f(3))
print(f"(trapezoidal for comparison = {T}, error {abs(T-exact)})")
