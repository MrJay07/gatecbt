# GATE 2022 MN Q40 - normal and shear stress on a 60 deg failure plane in a UCS test
import math
P = 120e3; d = 0.050
A = math.pi * d**2 / 4
s1 = P / A / 1e6
plane = 60.0                      # plane makes 60 deg with horizontal -> its normal makes 60 deg with sigma1 (vertical)
th = math.radians(plane)
sn = s1 * math.cos(th)**2
tau = s1 * math.sin(th) * math.cos(th)
print("A = %.6e m2, sigma1 = %.4f MPa" % (A, s1))
print("sigma_n = %.4f MPa, tau = %.4f MPa -> %.2f and %.2f" % (sn, tau, sn, tau))
print("check via 2theta: sn = %.4f, tau = %.4f" % (s1 / 2 * (1 + math.cos(2 * th)), s1 / 2 * math.sin(2 * th)))
print("wrong angle (30 deg from sigma1): sn = %.2f" % (s1 * math.cos(math.radians(30))**2))
print("distractor C: s1/2 + tau = %.2f" % (s1 / 2 + tau))
