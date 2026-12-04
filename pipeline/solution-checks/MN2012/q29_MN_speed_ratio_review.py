"""Review check, GATE 2012 MN Q.29: ratio of speeds at B and A on a distance-time graph.

1. Stated angles: v = k tan(theta), same k at A and B, so v_B/v_A = tan60/tan45.
2. Drawn tangents read off the grid (points traced from the snapshot's pixels; axes calibrated from the
   grid lines: t = 0 at x = 541 px, t = 6 s at x = 969 px; s = 0 at y = 553 px, s = 35 m at y = 154 px).
3. Search of simple trigonometric readings for anything that reaches the key range 1.35 to 1.40.
"""
import math

import numpy as np

# 1. stated angles
r = math.tan(math.radians(60)) / math.tan(math.radians(45))
print(f"tan60/tan45 = {r:.4f}")

# 2. drawn tangents: pixel points (x, y) on each tangent line, traced from the image
px_per_s = (969 - 541) / 6
px_per_m = (553 - 154) / 35
t = lambda x: (x - 541) / px_per_s
s = lambda y: (553 - y) / px_per_m
A_pts = [(689.5, 545), (709.5, 515), (716.5, 505), (723.5, 495), (764.5, 435), (777.5, 415), (791.5, 395)]
B_pts = [(843.5, 375), (847.5, 365), (851.0, 355), (854.5, 345), (858.5, 335), (866.0, 315), (873.5, 295),
         (881.0, 275), (892.0, 245), (903.5, 215), (910.5, 195)]
def fit(pts):
    T = np.array([t(x) for x, _ in pts]); S = np.array([s(y) for _, y in pts])
    m, c = np.polyfit(T, S, 1)
    return m, c, T, S
mA, cA, TA, SA = fit(A_pts)
mB, cB, TB, SB = fit(B_pts)
print(f"grid: {px_per_s:.2f} px per s, {px_per_m*5:.2f} px per 5 m (cells not square)")
print(f"tangent A: slope {mA:.2f} m/s, meets s = 0 at t = {-cA/mA:.3f} s; s at t = 3.5 s: {mA*3.5+cA:.2f} m")
print(f"tangent B: slope {mB:.2f} m/s; t at s = 15.6 m: {(15.6-cB)/mB:.3f} s, t at s = 31.4 m: {(31.4-cB)/mB:.3f} s")
print(f"ratio from drawn tangents = {mB/mA:.3f}")
print(f"paper angles of the drawn lines: A {math.degrees(math.atan(mA*px_per_m/px_per_s)):.1f} deg, "
      f"B {math.degrees(math.atan(mB*px_per_m/px_per_s)):.1f} deg")

# 3. simple readings near the key
for name, val in [
    ("60/45", 60 / 45),
    ("sin60/sin45", math.sin(math.radians(60)) / math.sin(math.radians(45))),
    ("sec60/sec45", math.cos(math.radians(45)) / math.cos(math.radians(60))),
    ("(1+tan60)/(1+tan45)", (1 + math.sqrt(3)) / 2),
    ("tan(60 grad) = tan54deg", math.tan(math.radians(54))),
    ("tan(60 grad)/tan(45 grad)", math.tan(math.radians(54)) / math.tan(math.radians(40.5))),
]:
    print(f"{name:28s} = {val:.4f}  in 1.35-1.40: {1.35 <= val <= 1.40}")
print(f"reciprocal of 1.38 = {1/1.38:.4f} (option A prints 0.72)")
