# GATE 2008 MN Q50: 95% confidence interval of the mean daily production
import math
n, mu, s, z = 50, 1200.0, 100.0, 1.96
se = s / math.sqrt(n)
print("standard error = %.4f" % se)
print("half-width = z*se = %.3f tpd" % (z * se))
print("individual-day band z*s = %.1f tpd" % (z * s))
for opt, h in (("A", 120.5), ("B", 96.0), ("C", 39.6), ("D", 27.7)):
    print("option %s half-width %.1f = %.2f standard errors" % (opt, h, h / se))
