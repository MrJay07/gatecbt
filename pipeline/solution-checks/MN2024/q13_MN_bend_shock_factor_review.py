# GATE 2024 MN Q13 (review): shock factor of a 45 deg rounded bend, airway 2.0 m (W) x 2.5 m (H), r = 4.0 m
# Empirical right-angled-bend relation: X90 = 0.25 / (m^2 * sqrt(a)), m = r/W, a = H/W
# Scaled to the actual deflection by the square of the deflection ratio: X = X90 * (theta / (pi/2))^2
import math
W, H, r = 2.0, 2.5, 4.0
theta = math.pi / 4
m = r / W
a = H / W
X90 = 0.25 / (m**2 * math.sqrt(a))
k = (theta / (math.pi / 2))**2
X = X90 * k
print(f"m = r/W = {m:.3f}, a = H/W = {a:.3f}, sqrt(a) = {math.sqrt(a):.5f}")
print(f"X90 = 0.25/(m^2 sqrt a) = {X90:.5f}")
print(f"angle factor (theta/90deg)^2 = {k:.4f}")
print(f"X = {X:.5f} -> {X:.3f}")
# variants (mistakes / other readings)
print(f"no angle correction: {X90:.4f}")
print(f"linear angle factor theta/90: {X90*0.5:.4f}")
print(f"a taken as W/H: {0.25/(m**2*math.sqrt(W/H))*k:.4f}")
print(f"m not squared: {0.25/(m*math.sqrt(a))*k:.4f}")
print(f"theta^2 in radians instead of (theta/90)^2: {X90*theta**2:.4f}")
