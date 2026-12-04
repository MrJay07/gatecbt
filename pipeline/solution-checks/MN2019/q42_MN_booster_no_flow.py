# GATE 2019 MN Q42: main fan P = 1700 - 10Q; parallel splits A (30) and B (40 m^3/s) with 400 Pa drop.
# Booster in A makes flow in B zero -> no pressure difference across the split junctions.
import math
QA, QB, dp = 30.0, 40.0, 400.0
Q0 = QA + QB
P0 = 1700 - 10*Q0                 # original main fan pressure
RA = dp / QA**2; RB = dp / QB**2
Rs = (P0 - dp) / Q0**2            # resistance of the rest of the circuit (shafts, common airways)
print(f"original: Q = {Q0} m^3/s, fan P = {P0} Pa, R_A = {RA:.5f}, R_B = {RB:.5f}, R_rest = {Rs:.6f} (= 6/49 = {6/49:.6f})")
# new: fan works only against R_rest:  Rs Q^2 = 1700 - 10 Q
a, b, c = Rs, 10.0, -1700.0
Q = (-b + math.sqrt(b*b - 4*a*c)) / (2*a)
P = 1700 - 10*Q
print(f"new fan quantity Q = {Q:.4f} m^3/s ; fan pressure P = {P:.4f} Pa -> {P:.2f}")
print(f"check R_rest*Q^2 = {Rs*Q*Q:.4f} Pa")
print(f"booster pressure needed in A = R_A*Q^2 = {RA*Q*Q:.1f} Pa (junction dp = 0)")
# mistakes
print(f"mistake: keep original operating point: {P0:.2f} Pa")
print(f"mistake: fan quantity = 30 (A only, original): {1700-10*QA:.2f} Pa")
