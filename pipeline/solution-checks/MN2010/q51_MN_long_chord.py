# GATE 2010 MN Q51: long chord of simple curve R = 400 m, deflection angle 60 deg
import math
R, d = 400.0, 60.0
L = 2 * R * math.sin(math.radians(d / 2))
print("long chord = 2R sin(D/2) =", round(L, 2), "m")
print("arc length =", round(R * math.radians(d), 2), "m")
