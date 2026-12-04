# GATE 2008 MN Q25 (review): height H of a shaft inset for a 15 m object, shaft width D = 7 m, object at 45 deg.
# Figure: object lies on the 45 deg chamfer of the left inset, lower end on the inset floor, passes the chamfer
# top at the near shaft wall (height H, the same level as the H marked on the right inset), upper end on the far wall.
import math

L, D = 15.0, 7.0
s = math.sin(math.radians(45))

# 1. Geometry as drawn: lower end (-H, 0), chamfer top (0, H), upper end (D, H + D); length sqrt(2) (H + D) = L
H45 = L * s - D
print("as drawn, object at 45 deg: H = L sin45 - D tan45 = %.4f - %.4f = %.4f m" % (L * s, D, H45))
print("  check length: sqrt(2)*(H + D) = %.4f m" % (math.sqrt(2) * (H45 + D)))
print("  height of the upper end on the far wall = H + D = %.4f m (= L sin45)" % (H45 + D))

# 2. Worst angle when the object is turned (touching inset floor, top corner at near wall, far wall)
best = max((L * math.sin(t) - D * math.tan(t), math.degrees(t)) for t in [i * 1e-5 for i in range(1, 157079)])
print("worst angle %.2f deg: H = %.4f m; closed form (L^(2/3) - D^(2/3))^(3/2) = %.4f m"
      % (best[1], best[0], (L ** (2 / 3) - D ** (2 / 3)) ** 1.5))

# 3. What each printed option corresponds to
Hdiag = (-2 * D + math.sqrt(4 * D * D + 8 * (L * L - D * D))) / 4
print("rise of the 45 deg object across the shaft, D tan45 = %.4f m  (option B 7.0, the key)" % (D * 1.0))
print("full vertical projection L sin45 = %.4f m  (option A 10.5)" % (L * s))
print("diagonal construction H^2 + (H + D)^2 = L^2 -> H = %.4f m  (option C 6.5)" % Hdiag)
print("(L - D) sin45 = %.4f m  (nearest simple value to option D 5.9)" % ((L - D) * s))

# no consistent geometry of the figure gives 7.0: H = 7 would need L = sqrt(2)*(7 + 7) = 19.80 m at 45 deg
print("object length that would make H = 7.0 m at 45 deg: %.2f m" % (math.sqrt(2) * (7.0 + D)))
