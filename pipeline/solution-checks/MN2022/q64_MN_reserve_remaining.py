# GATE 2022 MN Q64 - reserve left after 15 years: 2 Mt rising 20%/yr, capped at 5 Mt/yr
reserve, cap, p, g = 150.0, 5.0, 2.0, 0.20
tot = 0.0
for yr in range(1, 16):
    prod = min(p, cap)
    tot += prod
    print("year %2d: %.5f Mt (cum %.5f)" % (yr, prod, tot))
    p *= (1 + g)
print("remaining = %.5f Mt -> %.2f" % (reserve - tot, reserve - tot))
unc = 2 * ((1 + g)**15 - 1) / g
print("mistake (no cap): produced %.3f, remaining %.2f" % (unc, reserve - unc))
alt = sum(2 * 1.2**k for k in range(5)) + 10 * 5
print("mistake (cap from year 6): remaining %.2f" % (reserve - alt))
