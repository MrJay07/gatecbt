# GATE 2025 MN Q41 - interior angles of closed traverse PQRS from fore bearings
fb = {"PQ": 60.5, "QR": 105.5, "RS": 220.5, "SP": 310.5}
def bb(x): return (x + 180) % 360
def dms(x):
    d = int(x); m = round((x - d) * 60)
    return "%d deg %02d min" % (d, m)
order = ["PQ", "QR", "RS", "SP"]
tot = 0
for i, line in enumerate(order):
    prev = order[i - 1]                  # line arriving at the station
    stn = line[0]
    back = bb(fb[prev])                  # bearing from station back along previous line
    ang = (back - fb[line]) % 360        # clockwise traverse: interior = BB(prev) - FB(next)
    defl = (fb[line] - fb[prev]) % 360
    tot += ang
    print("station", stn, ": BB of", prev, "=", back, " FB of", line, "=", fb[line], " interior =", dms(ang), " deflection(right) =", dms(defl))
print("sum of interior angles =", tot, " (should be (2n-4)x90 =", (2*4-4)*90, ")")
