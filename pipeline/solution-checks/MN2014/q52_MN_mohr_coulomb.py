# GATE 2014 MN Q52 - c and phi from sigma1 = 50 + 3 sigma3
import math
sc, kp = 50.0, 3.0
phi = 2 * math.degrees(math.atan(math.sqrt(kp))) - 90
c = sc / (2 * math.sqrt(kp))
print("phi (deg) =", round(phi, 4), " c (MPa) =", round(c, 4))
print("check sin(phi) = (kp-1)/(kp+1) =", (kp - 1) / (kp + 1), "->", round(math.degrees(math.asin((kp - 1) / (kp + 1))), 4))
for lab, c_, ph in [("A", 14.43, 30.0), ("B", 14.43, 60.0), ("C", 0.21, 73.9), ("D", 0.21, 16.1)]:
    N = math.tan(math.radians(45 + ph / 2))
    print(lab, "slope tan^2(45+phi/2) =", round(N**2, 3), " sigma_c = 2c tan(45+phi/2) =", round(2 * c_ * N, 3))
