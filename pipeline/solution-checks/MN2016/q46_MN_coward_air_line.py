# GATE 2016 MN Q46 - position of each mixture relative to the methane-air line
pts = {"P": (20.5, 2.4), "Q": (19.0, 9.5), "R": (17.0, 19.0), "S": (20.0, 19.5)}
for name, (o2, ch4) in pts.items():
    a21 = 21.0 * (1 - ch4 / 100); a2093 = 20.93 * (1 - ch4 / 100)
    print("%s: O2 = %.2f, CH4 = %.1f -> air-line O2 (21%%) = %.3f, (20.93%%) = %.3f" % (name, o2, ch4, a21, a2093))
