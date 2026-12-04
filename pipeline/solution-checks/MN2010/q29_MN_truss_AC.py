# GATE 2010 MN Q29: truss ABC, AC = 10 m, angle A = 30 deg, angle C = 60 deg, 100 N down at B
import math
L, P = 10.0, 100.0
A, C = math.radians(30), math.radians(60)
AB = L * math.cos(A)           # angle B = 90 deg
xB = AB * math.cos(A)
yB = AB * math.sin(A)
RC = P * xB / L
RA = P - RC
F_AB = -RA / math.sin(A)       # tension positive
F_AC = -F_AB * math.cos(A)
F_CB = -RC / math.sin(C)
print(f"AB = {AB:.3f} m, B at x = {xB:.3f} m, y = {yB:.3f} m")
print(f"R_A = {RA:.2f} N, R_C = {RC:.2f} N")
print(f"F_AB = {F_AB:.2f} N, F_CB = {F_CB:.2f} N, F_AC = {F_AC:.2f} N (+ = tension)")
print(f"check at C: -F_CB cos60 = {-F_CB*math.cos(C):.2f} N")
