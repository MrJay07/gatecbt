# GATE 2008 MN Q44: respirable fraction from cumulative size distribution
C = 20.0  # mg/m3
cum = {1: 1, 5: 5, 10: 10, 20: 20, 50: 50}
for d, p in cum.items():
    print("finer than %2d um: %3d%% -> %.2f mg/m3" % (d, p, C * p / 100))
print("respirable (< 5 um) = %.2f mg/m3" % (C * cum[5] / 100))
