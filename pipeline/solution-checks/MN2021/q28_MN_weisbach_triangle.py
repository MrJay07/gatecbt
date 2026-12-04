# GATE 2021 MN Q28 - Weisbach triangle, bearing of CE
CD, DE = 4.64, 5.46          # m
E_sec = 40.0                 # angle CED, seconds
C_sec = E_sec * DE / CD      # small-angle sine rule
print("angle DCE = %.3f sec" % C_sec)
def dms(sec_total):
    d = int(sec_total // 3600); r = sec_total - d * 3600
    m = int(r // 60); s = r - m * 60
    return "%d deg %02d' %.2f\"" % (d, m, s)
bCD = 286 * 3600.0
print("bearing CE (E on left of C->D)  =", dms(bCD - C_sec))
print("bearing CE (E on right of C->D) =", dms(bCD + C_sec))
# exact sine-rule check
from math import radians, sin, asin, degrees
Cexact = degrees(asin(DE * sin(radians(E_sec / 3600)) / CD)) * 3600
print("exact sine rule angle C = %.4f sec" % Cexact)
