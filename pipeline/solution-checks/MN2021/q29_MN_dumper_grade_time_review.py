# GATE 2021 MN Q29 - review check: time to accelerate up the grade, and option back-checks
from math import sin, radians
m, g = 250e3, 10.0
F = 800e3 - 545e3 - m * g * sin(radians(5))
a = F / m
print("net force = %.3f kN, a = %.5f m/s2, t = %.3f s" % (F / 1e3, a, (3.3 - 1.0) / a))
for t in (22.0, 3.3, 0.2):
    a_t = 2.3 / t
    print("option t = %.1f s needs a = %.4f m/s2, net force = %.2f kN" % (t, a_t, a_t * m / 1e3))
