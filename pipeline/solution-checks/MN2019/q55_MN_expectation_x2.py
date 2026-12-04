# GATE 2019 MN Q55: E(X^2) for f(x) = 3x^2 on [0,1]
from fractions import Fraction as F
EX2 = F(3, 5)   # integral of x^2 * 3x^2 dx from 0 to 1 = 3/5
EX = F(3, 4)
N = 200000
num = sum(((i + 0.5)/N)**2 * 3*((i + 0.5)/N)**2 for i in range(N)) / N
print(f"E(X^2) = 3/5 = {float(EX2):.4f} -> {float(EX2):.1f} ; numeric = {num:.6f}")
print(f"E(X) = 3/4 = {float(EX)} ; [E(X)]^2 = {float(EX*EX):.4f} ; Var = {float(EX2 - EX*EX):.4f}")
