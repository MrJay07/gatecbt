# GATE 2013 MN Q47: split wire into circle + equilateral triangle, minimise total area
import math
L = 1.0
def area(x):  # x = length used for circle
    return x * x / (4 * math.pi) + math.sqrt(3) / 36 * (L - x) ** 2
xA = math.sqrt(3) * math.pi * L / (9 + math.sqrt(3) * math.pi)
xB = 9 * L / (9 + math.sqrt(3) * math.pi)
# brute-force minimum
best = min((area(i / 1e6), i / 1e6) for i in range(0, 1000001))
print(f"numerical minimiser x/L = {best[1]:.6f}, area = {best[0]:.8f}")
print(f"option A: sqrt3*pi/(9+sqrt3*pi) = {xA:.6f}")
print(f"option B: 9/(9+sqrt3*pi)        = {xB:.6f}  (this is the triangle's share)")
print(f"option C: 0.5, option D: 18/(9-sqrt3*pi) = {18/(9-math.sqrt(3)*math.pi):.6f}")
