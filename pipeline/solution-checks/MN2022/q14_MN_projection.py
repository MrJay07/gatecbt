# GATE 2022 MN Q14: vector projection of x on y = (x.y / y.y) y
import numpy as np
x = np.array([3.0, 2.2]); y = np.array([3.4, 0.0])   # roughly as drawn
p = (x @ y) / (y @ y) * y
print("projection (A) =", p, " residual x-p is perpendicular to y:", np.isclose((x - p) @ y, 0))
print("(D) (x.y/x.x) x =", (x @ y) / (x @ x) * x, " (lies along x, not y)")
x3 = np.append(x, 0); y3 = np.append(y, 0)
print("(B) x cross y =", np.cross(x3, y3), " (normal to the plane of x and y)")
