# GATE 2014 MN Q6: length of a simple circular curve, R = 200 m, deflection 65 deg
import math
R, D = 200.0, 65.0
L = math.pi * R * D / 180
print("L = pi R D / 180 =", round(L, 4), "m")
print("tangent length R tan(D/2) =", round(R * math.tan(math.radians(D / 2)), 3))
print("long chord 2R sin(D/2) =", round(2 * R * math.sin(math.radians(D / 2)), 3))
print("arc with D/2 =", round(L / 2, 3), "; arc with 180-65 =", round(math.pi * R * (180 - D) / 180, 3))
for opt in (221, 227, 235, 262):
    print("option", opt, "m -> implied deflection =", round(opt * 180 / (math.pi * R), 2), "deg")
