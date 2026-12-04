# GATE 2021 MN Q37 - NPV of a 3-year quarry (Rs million)
price, ore_cost, waste_cost = 1500, 500, 500     # Rs/t, Rs/t, Rs/m3
ore = [3.0, 3.0, 3.0]                            # Mt per year
waste = [5.0, 5.5, 5.0]                          # Mm3 per year (year 1, 2, 3)
capital, r = 1000.0, 0.10
npv = -capital
for k, (o, w) in enumerate(zip(ore, waste), start=1):
    cf = o * price - o * ore_cost - w * waste_cost   # Rs million
    pv = cf / (1 + r) ** k
    npv += pv
    print("year %d: revenue %.1f, ore cost %.1f, waste cost %.1f, CF %.1f, PV %.4f" % (k, o * price, o * ore_cost, w * waste_cost, cf, pv))
print("NPV = %.2f Rs million" % npv)
print("mistake (undiscounted): %.2f" % (-capital + sum(o * price - o * ore_cost - w * waste_cost for o, w in zip(ore, waste))))
