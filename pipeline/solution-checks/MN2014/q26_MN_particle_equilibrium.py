# GATE 2014 MN Q26 - concurrent forces on a particle in equilibrium
import math
# 150 kN along -x; 200 kN at 30 deg from the -y axis towards +x
f1 = (-150.0, 0.0)
f2 = (200 * math.sin(math.radians(30)), -200 * math.cos(math.radians(30)))
print("200 kN components (x, y) =", tuple(round(c, 4) for c in f2))
Fx = -(f1[0] + f2[0]); Fy = -(f1[1] + f2[1])
F = math.hypot(Fx, Fy); th = math.degrees(math.atan2(Fy, Fx))
print("F components =", round(Fx, 4), round(Fy, 4))
print("|F| (kN) =", round(F, 2), " theta (deg from +x) =", round(th, 2))
# option checks
for lab, m, a in [("A", 52.1, 16.1), ("B", 221.2, 23.2), ("C", 102.3, 53.4), ("D", 180.3, 73.9)]:
    rx = -150 + f2[0] + m * math.cos(math.radians(a)); ry = f2[1] + m * math.sin(math.radians(a))
    print(lab, "residual (kN) =", round(rx, 2), round(ry, 2))
