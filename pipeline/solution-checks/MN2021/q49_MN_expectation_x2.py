# GATE 2021 MN Q49 - E(X^2) of a discrete random variable
from fractions import Fraction as F
dist = {-2: F(1, 3), 3: F(1, 2), 1: F(1, 6)}
EX = sum(x * p for x, p in dist.items())
EX2 = sum(x * x * p for x, p in dist.items())
print("sum p =", sum(dist.values()))
print("E(X) =", EX, " E(X^2) =", EX2, "= %.1f" % float(EX2))
print("Var = %.1f ; mistake [E(X)]^2 = %.1f" % (float(EX2 - EX**2), float(EX**2)))
