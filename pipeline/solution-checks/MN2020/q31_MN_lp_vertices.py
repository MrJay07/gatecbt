# GATE 2020 MN Q31: LP max Z = 3x1 + 5x2 s.t. 2x1 + x2 <= 8, 6x1 + 8x2 <= 30, x >= 0
import itertools
cons = [(2, 1, 8), (6, 8, 30), (-1, 0, 0), (0, -1, 0)]  # a x1 + b x2 <= c
pts = []
for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cons, 2):
    det = a1*b2 - a2*b1
    if abs(det) < 1e-12: continue
    x1 = (c1*b2 - c2*b1) / det; x2 = (a1*c2 - a2*c1) / det
    if all(a*x1 + b*x2 <= c + 1e-9 for a, b, c in cons):
        pts.append((round(x1, 6), round(x2, 6)))
pts = sorted(set(pts))
for p in pts:
    print("vertex", p, "Z =", round(3*p[0] + 5*p[1], 4))
print("objective slope -3/5 =", -3/5, "; constraint slopes:", -2/1, -6/8)
