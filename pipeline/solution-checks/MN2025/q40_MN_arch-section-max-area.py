# GATE 2025 MN Q40 - rectangle + semicircle section, perimeter 20 m, maximise area
import math
P = 20.0
def area(r):
    h = (P - 2 * r - math.pi * r) / 2
    return 2 * r * h + math.pi * r**2 / 2
r_opt = 20 / (4 + math.pi)
print("r = 20/(4+pi) =", round(r_opt, 5))
h = (P - 2 * r_opt - math.pi * r_opt) / 2
print("wall height h =", round(h, 5))
print("A(r_opt) =", round(area(r_opt), 5))
# numeric scan
best = max((area(i / 100000), i / 100000) for i in range(1, 388900))
print("numeric max at r =", round(best[1], 4), " A =", round(best[0], 5))
for lab, r in {"A": 20/(4+math.pi), "B": 40/(4+math.pi), "C": 20/(4-math.pi), "D": 40/(4-math.pi)}.items():
    hh = (P - 2 * r - math.pi * r) / 2
    print(lab, "r =", round(r, 3), " h =", round(hh, 3))
