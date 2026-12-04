# GATE 2017 MN Q34: maximise Z = 6X + 10Y s.t. X<=4, Y<=6, 3X+2Y<=18, X,Y>=0
from itertools import combinations
lines = [(1, 0, 4), (0, 1, 6), (3, 2, 18), (1, 0, 0), (0, 1, 0)]  # a X + b Y = c
def feasible(x, y):
    e = 1e-9
    return x <= 4 + e and y <= 6 + e and 3*x + 2*y <= 18 + e and x >= -e and y >= -e
pts = set()
for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
    d = a1*b2 - a2*b1
    if abs(d) < 1e-12: continue
    x = (c1*b2 - c2*b1) / d; y = (a1*c2 - a2*c1) / d
    if feasible(x, y): pts.add((round(x, 6), round(y, 6)))
for x, y in sorted(pts):
    print(f"vertex ({x}, {y}): Z = {6*x + 10*y}")
print("max Z =", max(6*x + 10*y for x, y in pts))
