# GATE 2011 MN Q42 - spherical surface subtended by a beam at 5 m
import math
r = 5.0
for half in (30.0, 15.0):
    om = 2 * math.pi * (1 - math.cos(math.radians(half)))
    print(f"half-angle {half}: solid angle = {om:.5f} sr, cap area = {om*r*r:.4f} m2")
print("flat disc, half-angle 30:", round(math.pi * (r * math.tan(math.radians(30)))**2, 4))
for A in (7.5, 15, 21, 25):
    om = A / r**2
    th = math.degrees(math.acos(1 - om / (2 * math.pi)))
    print(f"area {A}: solid angle {om:.3f} sr, semi-angle {th:.2f} deg")
