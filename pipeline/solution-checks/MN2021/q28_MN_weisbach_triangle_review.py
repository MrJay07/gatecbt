# GATE 2021 MN Q28 - review check: Weisbach triangle by coordinates
from math import radians, degrees, sin, cos, asin, atan2, sqrt
CD, DE, E_ang = 4.64, 5.46, radians(40 / 3600)
C_ang = asin(DE * sin(E_ang) / CD)            # sine rule
D_ang = radians(180) - C_ang - E_ang
CE = sqrt(CD**2 + DE**2 - 2 * CD * DE * cos(D_ang))
print("angle C = %.4f sec, angle D = %.6f deg, CE = %.5f m" % (degrees(C_ang) * 3600, degrees(D_ang), CE))
b_CD = radians(286)
b_CE = b_CD - C_ang                           # E on the left of C->D (as in the sketch)
C = (0.0, 0.0)
D = (CD * sin(b_CD), CD * cos(b_CD))          # (east, north)
E = (CE * sin(b_CE), CE * cos(b_CE))
print("check |DE| = %.5f m" % sqrt((E[0] - D[0])**2 + (E[1] - D[1])**2))
v1 = (C[0] - E[0], C[1] - E[1]); v2 = (D[0] - E[0], D[1] - E[1])
ang = abs(atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]))
print("check angle CED = %.3f sec" % (degrees(ang) * 3600))
# side of E relative to C->D: cross product in (east, north) frame; > 0 means left (anticlockwise)
cross = D[0] * E[1] - D[1] * E[0]
print("E is on the %s of C->D" % ("left" if cross > 0 else "right"))
s = degrees(b_CE) * 3600
d = int(s // 3600); m = int((s - d * 3600) // 60); sec = s - d * 3600 - m * 60
print("bearing CE = %d deg %02d' %.2f\"" % (d, m, sec))
