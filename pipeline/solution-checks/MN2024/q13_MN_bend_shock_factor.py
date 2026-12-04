# GATE 2024 MN Q13: shock factor of a 45 deg bend in a 2.0 m (W) x 2.5 m (H) airway, r = 4.0 m
# Empirical bend relation used: X = 0.13 * theta^2 * sqrt(W/r) * sqrt(W/H)   (theta in rad, W in the plane of the bend)
import math
W, H, r = 2.0, 2.5, 4.0
th = math.pi / 4
X = 0.13 * th**2 * math.sqrt(W / r) * math.sqrt(W / H)
print(f"theta = {th:.5f} rad, theta^2 = {th**2:.5f}")
print(f"sqrt(W/r) = {math.sqrt(W/r):.5f}, sqrt(W/H) = {math.sqrt(W/H):.5f}")
print(f"X = {X:.5f} -> {X:.3f}")
# W and H interchanged (height taken as the dimension in the plane of the bend)
Xs = 0.13 * th**2 * math.sqrt(H / r) * math.sqrt(H / W)
print(f"W and H swapped: X = {Xs:.5f} -> {Xs:.3f}")
# cross-checks with other published bend correlations (orders of magnitude only)
weis = (0.131 + 0.1632 * (W / r)**3.5) * (45 / 90)
print(f"Weisbach-type estimate (d = W): {weis:.4f}")
