# GATE 2007 MN Q70: magnetic bearing after change of declination
def dms(d):
    deg = int(d); m = round((d - deg) * 60)
    return "%d deg %02d min" % (deg, m)
mb1906_wcb = 180 - 43.5          # S43d30'E as whole-circle bearing
true = mb1906_wcb + 2.0          # declination 2 deg E: TB = MB + E
mb2006 = true + 3.0              # declination 3 deg W: MB = TB + W
print("MB 1906 WCB =", dms(mb1906_wcb))
print("True bearing =", dms(true))
print("MB 2006 WCB =", dms(mb2006), "-> S", dms(180 - mb2006), "E")
# distractors
print("(A) 5 deg change applied the wrong way: S", dms(43.5 + 5), "E")
print("(B) 2 deg E added to the quadrant angle: S", dms(43.5 + 2), "E")
print("(C) true bearing only: S", dms(180 - true), "E")
