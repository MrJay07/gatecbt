# GATE 2009 MN Q56: suction and delivery pipe diameters
import math
Q = 2100 / 1000 / 60
for name, v in (("suction", 1.8), ("delivery", 2.5)):
    d = math.sqrt(4 * Q / (math.pi * v))
    print("%s: v = %.1f m/s, A = %.5f m2, d = %.4f m = %.2f cm" % (name, v, Q / v, d, 100 * d))
    print("   mistake: radius instead of diameter -> %.2f cm" % (50 * d))
for ds, dd in ((15.73, 13.35), (7.86, 6.67), (5.78, 6.02), (4.97, 4.22)):
    qs = math.pi / 4 * (ds / 100)**2 * 1.8 * 60000
    qd = math.pi / 4 * (dd / 100)**2 * 2.5 * 60000
    print("option %.2f/%.2f cm -> flows %.0f / %.0f L/min" % (ds, dd, qs, qd))
