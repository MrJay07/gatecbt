# GATE 2025 MN Q58 - area between y = sqrt(x) and y = 8x^2
from fractions import Fraction as Fr
x1 = Fr(1, 4)          # sqrt(x) = 8x^2 -> x^(3/2) = 1/8 -> x = 1/4
A = Fr(2, 3) * Fr(1, 8) - Fr(8, 3) * x1**3   # (2/3)x^(3/2) - (8/3)x^3 at x = 1/4 ; (1/4)^(3/2) = 1/8
print("intersection x =", x1)
print("area =", A, "=", round(float(A), 6))
# numeric check (Simpson)
import math
n = 20000; h = float(x1) / n
s = 0
for i in range(n + 1):
    xx = i * h; fx = math.sqrt(xx) - 8 * xx**2
    s += fx * (1 if i in (0, n) else (4 if i % 2 else 2))
print("Simpson check =", round(s * h / 3, 6))
xm = Fr(1, 8)
print("mistake: upper limit 1/8 ->", round((2/3) * float(xm)**1.5 - (8/3) * float(xm)**3, 6))
