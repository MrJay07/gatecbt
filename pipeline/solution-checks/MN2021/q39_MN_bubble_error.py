# GATE 2021 MN Q39 - staff reading error from bubble out of centre
from math import pi, tan
n, alpha_sec, D = 2, 40.0, 60.0
ang = n * alpha_sec * pi / (180 * 3600)
e = D * tan(ang)
print("angle = %.6e rad" % ang)
print("error = %.1f mm" % (e * 1000))
print("mistake (1 division) = %.1f mm" % (D * alpha_sec * pi / 648000 * 1000))
