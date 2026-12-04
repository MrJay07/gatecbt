# GATE 2018 MN Q35: 20 + 2X = 5 + X^2
import math
a, b, c = 1, -2, -15
disc = b*b - 4*a*c
r1 = (-b + math.sqrt(disc)) / (2*a); r2 = (-b - math.sqrt(disc)) / (2*a)
print("roots:", r1, r2)
print("check cost at X=5: M1 =", 20 + 2*5, " M2 =", 5 + 5**2)
