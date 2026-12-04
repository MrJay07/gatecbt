# GATE 2024 MN Q19: M/M/1, lambda = 9/h, mu = 12/h; P(n = 1) = (1 - rho) rho
from fractions import Fraction
lam, mu = 9, 12
rho = Fraction(lam, mu)
P0 = 1 - rho
P1 = P0 * rho
print("rho =", rho, " P0 =", P0, " P1 =", P1, "=", float(P1))
print("P(n>=1) =", rho, "  P(n>=2) =", rho**2)
