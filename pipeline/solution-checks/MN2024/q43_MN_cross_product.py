# GATE 2024 MN Q43: area of triangle and unit normal
import math
a = (2, 3, -4); b = (4, 2, 3)
c = (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
m = math.sqrt(sum(x*x for x in c))
print("a x b =", c, f"|a x b| = {m:.4f}")
print(f"triangle area = {m/2:.4f}")
print("unit normal =", tuple(round(x/m, 4) for x in c))
