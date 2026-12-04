# GATE 2009 MN Q28: Mohr-Coulomb, sigma_c/sigma_t = (1+sin phi)/(1-sin phi) = 8
import math
r = 8.0
s = (r - 1) / (r + 1)
phi = math.degrees(math.asin(s))
print(f"sin phi = {s:.4f}, phi = {phi:.2f} deg")
print(f"check: (1+sin)/(1-sin) = {(1+s)/(1-s):.3f}, tan^2(45+phi/2) = {math.tan(math.radians(45+phi/2))**2:.3f}")
print(f"mistake: tan phi = 1/8 -> phi = {math.degrees(math.atan(1/8)):.2f} deg")
for p in (41, 32, 7):
    sp = math.sin(math.radians(p))
    print(f"phi = {p} deg gives sigma_c/sigma_t = {(1+sp)/(1-sp):.2f}")
