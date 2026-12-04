# GATE 2008 MN Q58: projectile fired at 45 deg; maximum range in terms of maximum height H
import math
u, g = 1.0, 9.81           # any launch speed works; the ratio is independent of u and g
th = math.radians(45)
H = (u * math.sin(th)) ** 2 / (2 * g)
R = u ** 2 * math.sin(2 * th) / g
print(f"H = u^2 sin^2(45)/(2g) = {H:.6f}")
print(f"R = u^2 sin(90)/g      = {R:.6f}")
print(f"R/H = {R / H:.4f}")
# common slip: H taken for a vertical shot (u^2/2g)
print(f"R / (u^2/2g) = {R / (u**2 / (2*g)):.4f}")
