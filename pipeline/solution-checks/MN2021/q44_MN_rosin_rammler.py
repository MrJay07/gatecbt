# GATE 2021 MN Q44 - Rosin-Rammler (Kuz-Ram form) passing fraction
from math import exp, log
xm, n, x = 60.0, 1.25, 100.0
r = (x / xm) ** n
P_0693 = 1 - exp(-0.693 * r)
P_ln2 = 1 - exp(-log(2) * r)
print("(x/xm)^n = %.5f" % r)
print("passing (0.693) = %.4f %%" % (100 * P_0693))
print("passing (ln 2 exact) = %.4f %%" % (100 * P_ln2))
xc = xm / 0.693 ** (1 / n)
print("characteristic size xc = %.3f cm" % xc)
print("mistake (60 cm taken as xc): %.2f %%" % (100 * (1 - exp(-r))))
print("mistake (retained instead of passing): %.2f %%" % (100 * exp(-0.693 * r)))
