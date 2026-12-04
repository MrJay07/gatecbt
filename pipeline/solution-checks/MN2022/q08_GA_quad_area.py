# GATE 2022 MN GA Q8: area of quadrilateral with vertices P(0,1), S(2,-1), Q(0,-3), R(-2,-1) (convex order)
pts = [(0, 1), (2, -1), (0, -3), (-2, -1)]
A = 0.5 * abs(sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4)))
print("shoelace area =", A)
d1 = 1 - (-3); d2 = 2 - (-2)
print("diagonals", d1, d2, " 0.5*d1*d2 =", 0.5 * d1 * d2)
import math
print("side =", math.hypot(2, 2), " options 4*sqrt2 =", 4 * math.sqrt(2), " 8*sqrt2 =", 8 * math.sqrt(2))
