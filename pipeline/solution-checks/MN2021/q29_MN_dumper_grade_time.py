# GATE 2021 MN Q29 - dump truck accelerating up a 5 deg grade
from math import sin, radians
F, RR = 800e3, 545e3      # N
m, g, th = 250e3, 10.0, 5.0
grade = m * g * sin(radians(th))
net = F - RR - grade
a = net / m
t = (3.3 - 1.0) / a
print("grade resistance = %.3f kN" % (grade / 1e3))
print("net force = %.3f kN" % (net / 1e3))
print("a = %.5f m/s2" % a)
print("t = %.2f s" % t)
print("mistake (no grade): t = %.2f s" % ((3.3 - 1.0) / ((F - RR) / m)))
