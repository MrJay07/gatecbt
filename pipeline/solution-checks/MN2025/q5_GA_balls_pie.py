# GATE 2025 GA Q5: Y+2V=50, V+G=50, Y+R=50, V+2R=50
from fractions import Fraction as F
# substitute: Y = 50-R -> 50-R+2V = 50 -> R = 2V ; V + 2(2V) = 50 -> V = 10
V = F(50, 5); R = 2 * V; Y = 50 - R; G = 50 - V
tot = V + Y + R + G
print("V,Y,R,G =", V, Y, R, G, "total", tot)
print("percent V,Y,R,G =", [float(100 * x / tot) for x in (V, Y, R, G)])
eqs = lambda V, Y, R, G: (Y + 2*V, V + G, Y + R, V + 2*R)
for k, (v, y, r, g) in {'A': (10, 30, 20, 40), 'B': (40, 20, 10, 30), 'C': (30, 10, 40, 20), 'D': (20, 40, 30, 10)}.items():
    # proportions only: sums must all be equal (scale-free check)
    print(k, eqs(v, y, r, g))
