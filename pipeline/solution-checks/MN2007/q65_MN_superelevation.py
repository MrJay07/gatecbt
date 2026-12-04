# GATE 2007 MN Q65: super-elevation e = G v^2 / (g R)
G = 1.05      # m
V = 10.0      # km/h
R = 50.0      # m (from figure)
g = 9.81
v = V / 3.6
e = G * v**2 / (g * R)
print("v = %.4f m/s, v^2 = %.4f" % (v, v**2))
print("e = %.5f m = %.3f cm" % (e, e * 100))
print("practical formula G V^2/(127 R) = %.3f cm" % (G * V**2 / (127 * R) * 100))
for opt in (2.76, 5.54, 6.64):
    print("option %.2f cm would need R = %.1f m" % (opt, G * v**2 / (g * opt / 100)))
