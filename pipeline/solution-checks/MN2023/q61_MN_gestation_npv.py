# Q61: gestation period giving NPV = 5.367 crore
import math
i = 0.10
net = 2000 - 500 - 1.5 * 500           # Rs per tonne of ore
cf = [p * 1e6 * net / 1e7 for p in (1.0, 2.0, 1.0)]   # crore per year
print("net margin =", net, "Rs/t; cash flows =", cf, "crore")
for g in range(0, 5):
    pv = sum(c / (1 + i) ** (g + k + 1) for k, c in enumerate(cf))
    print("gestation", g, "yr: PV =", round(pv, 4), " NPV =", round(pv - 200, 4))
pv0 = sum(c / (1 + i) ** (k + 1) for k, c in enumerate(cf))
g = math.log(pv0 / 205.367) / math.log(1 + i)
print("solved g =", round(g, 4))
# common errors
pv_nowaste = sum(c2 / (1 + i) ** (k + 1) for k, c2 in enumerate([p * 1e6 * 1500 / 1e7 for p in (1.0, 2.0, 1.0)]))
print("waste cost omitted: g =", round(math.log(pv_nowaste / 205.367) / math.log(1 + i), 3))
pv_early = sum(c2 / (1 + i) ** k for k, c2 in enumerate(cf))
print("first production year discounted at (1.1)^g: g =", round(math.log(pv_early / 205.367) / math.log(1 + i), 3))
