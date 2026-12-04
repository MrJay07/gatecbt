# GATE 2013 MN Q42: roots of the auxiliary equation m^2 + 7m + 12 = 0
import math
a, b, c = 1, 7, 12
d = b * b - 4 * a * c
r1 = (-b + math.sqrt(d)) / (2 * a)
r2 = (-b - math.sqrt(d)) / (2 * a)
print(f"discriminant = {d}, roots = {r1}, {r2}")
# check y = e^{-3x} and y = e^{-4x} satisfy the ODE: m^2 + 7m + 12 = 0
for m in (r1, r2, 3, 4):
    print(f"m={m:>5}: m^2+7m+12 = {m*m + 7*m + 12}")
