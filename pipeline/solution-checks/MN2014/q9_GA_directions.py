# GATE 2014 GA Q9: coordinates with Z at origin, x east, y north
import math
s = 1 / math.sqrt(2)
Z = (0.0, 0.0)
Y = (Z[0] + s, Z[1] - s)      # 1 km SE of Z
X = (Y[0] + s, Y[1] + s)      # 1 km NE of Y
W = (Z[0] - 1, Z[1])          # 1 km W of Z
P = (W[0], W[1] - 1)          # 1 km S of W
Q = (P[0] + 1, P[1])          # 1 km E of P
for n, v in zip("ZYXWPQ", (Z, Y, X, W, P, Q)):
    print(n, tuple(round(c, 4) for c in v))
d = math.dist(X, Q)
print("XQ =", round(d, 6), " sqrt3 =", round(math.sqrt(3), 6))
