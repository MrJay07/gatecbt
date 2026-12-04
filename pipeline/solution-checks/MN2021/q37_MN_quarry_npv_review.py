# GATE 2021 MN Q37 - review check: NPV and the mistake values
waste = [5.0, 5.5, 5.0]                       # million m3, years 1..3
cf = [3.0 * 1500 - 3.0 * 500 - 500 * w for w in waste]   # Rs million
npv = -1000 + sum(c / 1.1**(k + 1) for k, c in enumerate(cf))
print("cash flows", cf, "NPV = %.4f" % npv)
print("undiscounted = %.2f" % (sum(cf) - 1000))
print("no capital = %.2f" % (npv + 1000))
print("discounted from year 0 = %.2f" % (-1000 + sum(c / 1.1**k for k, c in enumerate(cf))))
