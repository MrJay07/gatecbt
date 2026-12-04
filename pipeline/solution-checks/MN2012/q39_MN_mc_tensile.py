# GATE 2012 MN Q39: Mohr-Coulomb tensile strength from c = 21.65 MPa, phi = 30 deg
import math
c, phi = 21.65, math.radians(30)
C0 = 2 * c * math.cos(phi) / (1 - math.sin(phi))
T0 = 2 * c * math.cos(phi) / (1 + math.sin(phi))
print("UCS C0 =", round(C0, 3), "MPa; tan^2(45+phi/2) =", round(math.tan(math.pi/4+phi/2)**2, 4))
print("T0 = 2c cos(phi)/(1+sin(phi)) =", round(T0, 3), "MPa; check C0/tan^2 =", round(C0 / math.tan(math.pi/4+phi/2)**2, 3))
print("c cos(phi) =", round(c * math.cos(phi), 3), "; c cos(phi)/(1+sin(phi)) =", round(c*math.cos(phi)/(1+math.sin(phi)), 3))
print("envelope intercept c/tan(phi) =", round(c / math.tan(phi), 3))
