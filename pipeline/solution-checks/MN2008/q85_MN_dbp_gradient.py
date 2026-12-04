# GATE 2008 MN Q85: draw-bar pull on a 5 deg up-gradient, linked to Q84
import math
m, mu, rr, g, th = 10000.0, 0.25, 0.10, 9.81, math.radians(5)
W = m * g
dbp_level = (mu - rr) * W
G = W * math.sin(th)
print(f"DBP(level, Q84) = {dbp_level/1000:.3f} kN; grade resistance W sin5 = {G/1000:.3f} kN")
print(f"DBP(5 deg) = {(dbp_level - G)/1000:.3f} kN")
strict = mu * W * math.cos(th) - rr * W * math.cos(th) - G
print(f"(with normal load W cos5 for adhesion and rolling: {strict/1000:.3f} kN)")
print(f"(grade taken as W tan5: {(dbp_level - W*math.tan(th))/1000:.3f} kN)")
for opt, v in (("B", 7.9), ("C", 9.5), ("D", 11.5)):
    print(f"option {opt} {v} kN implies a grade deduction of {dbp_level/1000 - v:.2f} kN (correct {G/1000:.2f})")
