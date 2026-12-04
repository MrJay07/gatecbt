# GATE 2010 MN Q45: block caving draw cone; draw points 20 m c/c, pillar 3.5 m, phi = 35 deg
import math
phi = 35.0
half_angle = 45 - phi / 2                 # from vertical, (pi/4 - phi/2)
half_base = (20 - 3.5) / 2
h = half_base / math.tan(math.radians(half_angle))
print("cone half-angle from vertical =", half_angle, "deg; half base =", half_base, "m")
print("h =", round(h, 3), "m  (= half_base * tan(45+phi/2) =", round(half_base * math.tan(math.radians(45 + phi / 2)), 3), ")")
print("using full 20/2 = 10 m:", round(10 / math.tan(math.radians(half_angle)), 2))
print("using angle from horizontal:", round(half_base * math.tan(math.radians(half_angle)), 2))
