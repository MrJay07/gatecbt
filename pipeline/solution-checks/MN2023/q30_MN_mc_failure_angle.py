# GATE 2023 MN Q30: sigma1 = 30 + 3.5 sigma3 -> friction angle and failure-plane angle
import math

k = 3.5
theta = math.degrees(math.atan(math.sqrt(k)))     # k = tan^2(45 + phi/2)
phi = 2 * theta - 90
phi_check = math.degrees(math.asin((k - 1) / (k + 1)))
print(f"sqrt(k) = {math.sqrt(k):.6f}")
print(f"45 + phi/2 = atan(sqrt k) = {theta:.4f} deg")
print(f"phi = {phi:.4f} deg (check asin((k-1)/(k+1)) = {phi_check:.4f})")
print(f"C0 = 30 MPa -> cohesion c = C0/(2 sqrt k) = {30 / (2 * math.sqrt(k)):.4f} MPa")
print(f"failure plane to sigma3 direction = {theta:.1f} deg; to sigma1 direction = {90 - theta:.1f} deg")
print(f"wrong: atan(3.5) = {math.degrees(math.atan(k)):.1f} deg; phi itself = {phi:.1f} deg")
