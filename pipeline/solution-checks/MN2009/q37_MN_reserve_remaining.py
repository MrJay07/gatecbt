# GATE 2009 MN Q37: 320 Mt reserve, 4 Mt in year 1, +10 %/y, remaining after 21 years
R0, a, g, n = 320.0, 4.0, 1.10, 21
prod = [a * g**k for k in range(n)]
cum = sum(prod)
print("1.1^21 = %.5f" % g**n)
print("cumulative production after %d years = %.3f Mt (formula %.3f)" % (n, cum, a * (g**n - 1) / (g - 1)))
print("remaining = %.3f Mt = %.2f %%" % (R0 - cum, 100 * (R0 - cum) / R0))
c20 = sum(prod[:20])
print("after 20 years only: remaining %.2f %%" % (100 * (R0 - c20) / R0))
for pct in (50, 35, 25, 20):
    print("option %d %% remaining implies %.0f Mt mined" % (pct, R0 * (1 - pct / 100)))
lin = sum(a + 0.4 * k for k in range(n))
print("mistake: linear growth (+0.4 Mt/y) -> %.1f Mt mined, %.2f %% left" % (lin, 100 * (R0 - lin) / R0))
print("mistake: constant 4 Mt/y -> %.2f %% left" % (100 * (R0 - a * n) / R0))
