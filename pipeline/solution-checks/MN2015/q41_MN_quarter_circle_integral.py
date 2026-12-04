# GATE 2015 MN Q41: integral of sqrt(16 - x^2) from 0 to 4
import math
exact = math.pi * 16 / 4
n = 200000
h = 4 / n
num = sum(math.sqrt(max(16 - ((k + 0.5) * h) ** 2, 0)) for k in range(n)) * h
print("exact 4*pi =", round(exact, 5))
print("numerical (midpoint) =", round(num, 5))
print("full circle area 16*pi =", round(16 * math.pi, 3), " half circle 8*pi =", round(8 * math.pi, 3))
