# GATE 2010 MN Q50: simple curve R = 400 m, deflection angle 60 deg
import math
R, d = 400.0, 60.0
T = R * math.tan(math.radians(d / 2))
print("tangent length T = R tan(D/2) =", round(T, 2), "m")
print("external distance =", round(R * (1 / math.cos(math.radians(d / 2)) - 1), 2), "; curve length =", round(R * math.radians(d), 2))
print("using 60 deg as half angle: R tan 60 =", round(R * math.tan(math.radians(60)), 2))
