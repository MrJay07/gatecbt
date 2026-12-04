# GATE 2013 MN Q50-51: closing error of a closed traverse and its bearing
import math
legs = [("AB", 100, 90), ("BC", 173, 180), ("CA", 200, 330)]
sL = sD = 0.0
for name, l, b in legs:
    lat = l * math.cos(math.radians(b)); dep = l * math.sin(math.radians(b))
    sL += lat; sD += dep
    print(f"{name}: lat = {lat:+.4f}, dep = {dep:+.4f}")
print(f"sum lat = {sL:+.5f} m, sum dep = {sD:+.2e} m")
e = math.hypot(sL, sD)
print(f"Q50: closing error = {e:.5f} m = {e*1000:.1f} mm")
rb = math.degrees(math.atan2(abs(sD), abs(sL)))
print(f"Q51: reduced bearing of error = {rb:.4f} deg (N {rb:.2f} E)")
print(f"200*cos30 = {200*math.cos(math.radians(30)):.4f}")
