# GATE 2008 MN Q55: unit normal / gradient direction of S = x^2 + y^2 - z at (1,1,2)
import math
x, y, z = 1, 1, 2
g = (2 * x, 2 * y, -1)
m = math.sqrt(sum(c * c for c in g))
print("grad S =", g, " |grad| =", m)
print("unit vector =", tuple(round(c / m, 4) for c in g))
