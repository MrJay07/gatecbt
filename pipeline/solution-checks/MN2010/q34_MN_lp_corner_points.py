# GATE 2010 MN Q34: corner points of y<=60, x<=90, x+y<=70, x,y>=0
from itertools import combinations
from fractions import Fraction as F
# lines a*x + b*y = c
lines = {"x=0": (1, 0, 0), "y=0": (0, 1, 0), "y=60": (0, 1, 60), "x=90": (1, 0, 90), "x+y=70": (1, 1, 70)}
def feasible(x, y):
    return x >= 0 and y >= 0 and y <= 60 and x <= 90 and x + y <= 70
pts = set()
for (n1, l1), (n2, l2) in combinations(lines.items(), 2):
    a1, b1, c1 = l1; a2, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        continue
    x = F(c1 * b2 - c2 * b1, det); y = F(a1 * c2 - a2 * c1, det)
    tag = "feasible" if feasible(x, y) else "infeasible"
    print(f"{n1:7s} & {n2:7s} -> ({x}, {y}) {tag}")
    if feasible(x, y):
        pts.add((x, y))
print("distinct feasible corner points:", sorted(pts), "count =", len(pts))
