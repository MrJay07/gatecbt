# GATE 2015 MN Q19: bearings AB = 60, BC = 130, CA = 270 deg
WCB = {"AB": 60, "BC": 130, "CA": 270}
rev = lambda b: (b + 180) % 360
def angle(b1, b2):
    d = abs(b1 - b2) % 360
    return min(d, 360 - d)
A = angle(WCB["AB"], rev(WCB["CA"]))   # lines AB and AC leaving A
B = angle(rev(WCB["AB"]), WCB["BC"])   # lines BA and BC leaving B
C = angle(WCB["CA"], rev(WCB["BC"]))   # lines CA and CB leaving C
print("bearing AC =", rev(WCB["CA"]), " BA =", rev(WCB["AB"]), " CB =", rev(WCB["BC"]))
print("A =", A, " B =", B, " C =", C, " sum =", A + B + C)
