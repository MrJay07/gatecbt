# GATE 2016 GA Q5: window = square of side a with an equilateral triangle on top.
# Perimeter = 3 sides of the square + 2 sides of the triangle = 5a = 6 m
import math
P = 6.0
a = P / 5
sq = a**2
tri = math.sqrt(3) / 4 * a**2
print(f"a = {a:.4f} m")
print(f"square area = {sq:.4f} m2, triangle area = {tri:.4f} m2")
print(f"window area = {sq + tri:.4f} m2 -> {sq + tri:.2f}")
# mistakes
a6 = P / 6   # counting the shared side as part of the perimeter
print(f"if perimeter = 6a: a = {a6:.4f}, area = {a6**2*(1+math.sqrt(3)/4):.4f}")
a7 = P / 7   # counting all 4 square sides + 3 triangle sides
print(f"if perimeter = 7a: a = {a7:.4f}, area = {a7**2*(1+math.sqrt(3)/4):.4f}")
print(f"square only with a = 1.2: {sq:.4f}")
# where the distractors come from (a = 1.2 m)
print(f"triangle taken as (sqrt3/2) a^2 (half missing): {sq + math.sqrt(3)/2*a**2:.4f}")
print(f"triangle taken as a^2 (two squares): {2*sq:.4f}")
