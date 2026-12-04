# GATE 2021 MN Q25 - skidding vehicle, kinetic friction
v, s, g = 12.0, 15.0, 10.0
a = v**2 / (2 * s)
mu = a / g
print("deceleration a = v^2/(2s) = %.4f m/s2" % a)
print("mu_k = a/g = %.2f" % mu)
print("mistake (no factor 2): %.2f" % (v**2 / s / g))
