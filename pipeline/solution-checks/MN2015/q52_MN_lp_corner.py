# GATE 2015 MN Q52: corner points of an LP
import itertools, numpy as np
cons = [((2, 1), 6), ((2, 3), 9), ((-1, 0), 0), ((0, -1), 0)]
pts = []
for (a1, b1), (a2, b2) in itertools.combinations(cons, 2):
    A = np.array([a1, a2], float); b = np.array([b1, b2], float)
    if abs(np.linalg.det(A)) < 1e-12: continue
    x = np.linalg.solve(A, b)
    if all(np.dot(a, x) <= bb + 1e-9 for a, bb in cons):
        pts.append(tuple(round(float(v), 4) + 0.0 for v in x))
for p in sorted(set(pts)):
    print("corner", p, " z =", 3 * p[0] + 4 * p[1])
for name, p in {"A": (1.5, 0), "B": (1.25, 1.5), "C": (0.5, 1.0), "D": (2.25, 1.5)}.items():
    s1, s2 = 2 * p[0] + p[1], 2 * p[0] + 3 * p[1]
    print(name, p, "2x1+x2 =", s1, " 2x1+3x2 =", s2, " z =", 3 * p[0] + 4 * p[1])
