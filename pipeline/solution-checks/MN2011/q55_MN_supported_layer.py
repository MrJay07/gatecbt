# GATE 2011 MN Q55 - roof thickness carried by one bolt (dead-weight), uses P from Q54
import math
P = 193.35 * math.pi * 22**2 / 4 / 1000
gam, s = 25.0, 1.5
t = P / (gam * s * s)
print("P =", round(P, 4), "kN;  tributary area =", s * s, "m2;  t = P/(gamma s^2) =", round(t, 4), "m")
for lab, PP in (("147.0", 147.0), ("173.5", 173.5), ("294.0", 294.0)):
    print(" with P =", lab, "->", round(PP / (gam * s * s), 4))
