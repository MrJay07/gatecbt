# GATE 2020 MN Q50 (review): mid-ordinate by coordinates, 120 deg marked between AP produced and PB
import math
R = 500.0
for label, defl in (("120 deg = deflection angle (as marked)", 120.0), ("120 deg taken as intersection angle", 60.0)):
    half = math.radians(defl/2)
    O = (0.0, 0.0)
    A = (-R*math.sin(half), R*math.cos(half)); B = (R*math.sin(half), R*math.cos(half))
    D = (0.0, R)                                    # mid-point of the arc
    C = ((A[0]+B[0])/2, (A[1]+B[1])/2)              # mid-point of the long chord
    P = (0.0, R/math.cos(half))                     # intersection of the tangents
    # angle between AP produced and PB
    u = (P[0]-A[0], P[1]-A[1]); w = (B[0]-P[0], B[1]-P[1])
    ang = math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
    M = D[1]-C[1]
    print(f"{label}: deflection check {ang:.1f} deg, angle APB {180-ang:.1f} deg, M = CD = {M:.4f} -> {M:.1f}, apex PD = {P[1]-D[1]:.2f}, long chord = {B[0]-A[0]:.2f}")
print("key 248-252 accepts 250.0:", 248 <= 250.0 <= 252, "; 67.0:", 248 <= 67.0 <= 252)
print(f"mistake cos(Delta): {R*(1-math.cos(math.radians(120))):.1f}")
