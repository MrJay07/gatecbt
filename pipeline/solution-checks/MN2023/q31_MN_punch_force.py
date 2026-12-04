# GATE 2023 MN Q31: punching force through a plate, P = tau * (pi d t)
import math

d, t = 10.0, 5.0        # mm
tau = 25.0              # MPa = N/mm^2 (given yield strength, resisting on the sheared surface)
A_shear = math.pi * d * t
P = tau * A_shear
print(f"sheared area pi*d*t = {A_shear:.4f} mm^2")
print(f"P = {P:.2f} N = {P / 1000:.4f} kN -> {P / 1000:.1f} kN")
A_face = math.pi * d * d / 4
print(f"wrong: punch face area pi d^2/4 = {A_face:.4f} mm^2 -> {tau * A_face / 1000:.2f} kN")
print(f"Tresca reading (tau = sigma_y/2): {tau / 2 * A_shear / 1000:.2f} kN; von Mises (tau = 0.577 sigma_y): {tau / math.sqrt(3) * A_shear / 1000:.2f} kN")
print(f"wrong: radius in place of diameter pi*5*5 -> {tau * math.pi * 5 * t / 1000:.2f} kN")
