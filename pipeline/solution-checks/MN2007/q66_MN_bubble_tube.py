# GATE 2007 MN Q66: sensitivity and radius of a level tube
l = 5.0          # mm bubble movement
alpha_s = 40.0   # seconds of arc
rad = alpha_s / 206265
R_mm = l / rad
print("sensitivity = %.4f mm per second of arc" % (l / alpha_s))
print("alpha = %.4e rad" % rad)
print("R = %.1f mm = %.2f m" % (R_mm, R_mm / 1000))
print("half of R = %.2f m" % (R_mm / 2000))
