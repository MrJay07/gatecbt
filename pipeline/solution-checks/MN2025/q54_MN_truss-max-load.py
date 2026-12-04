# GATE 2025 MN Q54 - five-member truss, max P with |F_CD|<=50 kN and |F_BC|<=30 kN
import math
r3 = math.sqrt(3)
A = (0.0, 0.0); B = (2.0, 0.0); C = (1.0, r3); D = (3.0, r3)
def unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy); return dx / L, dy / L
P = 1.0
# joint D: members DC, DB ; load (0,-P). tension positive
uDC = unit(D, C); uDB = unit(D, B)
det = uDC[0] * uDB[1] - uDC[1] * uDB[0]
# equilibrium: FDC*uDC + FDB*uDB + (0,-P) = 0  ->  FDC*uDC + FDB*uDB = (0, P)
FDC = (0 * uDB[1] - P * uDB[0]) / det
FDB = (uDC[0] * P - uDC[1] * 0) / det
print("check joint D:", round(FDC * uDC[0] + FDB * uDB[0], 9), round(FDC * uDC[1] + FDB * uDB[1] - P, 9))
# joint C: members CA, CB, CD(known)
uCA = unit(C, A); uCB = unit(C, B); uCD = unit(C, D)
rx, ry = -FDC * uCD[0], -FDC * uCD[1]
det2 = uCA[0] * uCB[1] - uCA[1] * uCB[0]
FCA = (rx * uCB[1] - ry * uCB[0]) / det2
FCB = (uCA[0] * ry - uCA[1] * rx) / det2
print("per unit P: F_CD =", round(FDC, 5), " F_DB =", round(FDB, 5), " F_CB =", round(FCB, 5), " F_CA =", round(FCA, 5))
P_CD = 50 / abs(FDC); P_BC = 30 / abs(FCB)
print("P limit from CD =", round(P_CD, 4), " from BC =", round(P_BC, 4))
print("P max =", round(min(P_CD, P_BC), 4), " (30*sqrt3 =", round(30 * r3, 4), ")")
print("mistake: using the larger limit:", round(max(P_CD, P_BC), 4))
