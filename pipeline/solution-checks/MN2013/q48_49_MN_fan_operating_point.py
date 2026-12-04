# GATE 2013 MN Q48-49: fan operating point, single fan and two identical fans in series
import math
a, P0, R = 0.06, 400.0, 0.19
Q1 = math.sqrt(P0 / (R + a))
print(f"Q48: single fan: Q = sqrt(400/0.25) = {Q1:.4f} m3/s, p = {R*Q1**2:.2f} Pa")
# series: pressures add at the same Q
Q2 = math.sqrt(2 * P0 / (R + 2 * a))
print(f"Q49: two fans in series: Q = sqrt(800/0.31) = {Q2:.4f} m3/s, p = {R*Q2**2:.2f} Pa")
# distractors
print(f"mistake (parallel fans): Q = {math.sqrt(P0/(R + a/4)):.4f}")
print(f"mistake (double the single-fan Q): {2*Q1:.4f}")
print(f"mistake (fan pressure ignored, 400 = 0.19Q^2): {math.sqrt(P0/R):.4f}")
print(f"mistake (sqrt2 * Q1): {math.sqrt(2)*Q1:.4f}")
# check the printed options against the two curves
for Q in (160.0, 53.5, 45.9, 40.0):
    print(f"Q48 option {Q}: fan p = {P0 - a*Q*Q:8.1f} Pa, mine p = {R*Q*Q:8.1f} Pa")
for Q in (75.6, 56.7, 50.8, 30.2):
    print(f"Q49 option {Q}: two fans p = {2*(P0 - a*Q*Q):8.1f} Pa, mine p = {R*Q*Q:8.1f} Pa")
