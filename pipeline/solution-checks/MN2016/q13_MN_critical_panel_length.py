# GATE 2016 MN Q13: critical panel dimension scales with depth (constant angle of draw)
import math
h1, L1, h2 = 200.0, 150.0, 300.0
L2 = L1 * h2 / h1
gamma = math.degrees(math.atan(L1 / (2 * h1)))
print(f"L/h = {L1/h1:.3f}; implied angle of draw = {gamma:.2f} deg")
print(f"critical length at {h2:.0f} m = {L2:.1f} m")
print(f"check with angle of draw: 2*h2*tan(gamma) = {2*h2*math.tan(math.radians(gamma)):.1f} m")
# mistakes
print(f"area scaling with h^2 at fixed width 120 m: {120*L1*(h2/h1)**2/120:.1f} m")
print(f"inverse scaling: {L1*h1/h2:.1f} m")
