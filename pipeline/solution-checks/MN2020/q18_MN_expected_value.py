# GATE 2020 MN Q18: E[X] for the given pmf
from fractions import Fraction as F
x = [3, 6, 8, 12]
f = [F(1, 2), F(1, 4), F(1, 8), F(1, 8)]
print("sum f =", sum(f))
E = sum(a * b for a, b in zip(x, f))
print("terms:", [str(a * b) for a, b in zip(x, f)], " E[X] =", E, "=", float(E))
print("slip: plain mean of x values =", sum(x) / 4)
