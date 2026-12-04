# GATE 2009 MN Q34: Mohr circle points for planes H and V (tension +, clockwise shear +)
import math
sig_H, sig_V = -8.0, -4.0   # MPa, compressive => negative with tension-positive axis
tau_H, tau_V = +2.0, -2.0   # shear on H rotates element clockwise (+), on V anticlockwise (-)
c = (sig_H + sig_V) / 2
r = math.hypot((sig_H - sig_V) / 2, tau_H)
print("H point (sigma, tau) =", (sig_H, tau_H))
print("V point (sigma, tau) =", (sig_V, tau_V))
print("centre = %.2f MPa, radius = %.4f MPa" % (c, r))
print("sigma range: %.4f to %.4f MPa (all compressive, left of tau axis)" % (c - r, c + r))
