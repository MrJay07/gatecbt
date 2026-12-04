# GATE 2024 MN Q54: shear stress on the failure plane in a triaxial test
import math
c, mu, s3 = 7.5, 0.84, 5.0
phi = math.atan(mu)
k = math.tan(math.pi/4 + phi/2)
s1 = s3 * k**2 + 2 * c * k
cen = (s1 + s3) / 2; rad = (s1 - s3) / 2
sn = cen - rad * math.sin(phi)
tau = rad * math.cos(phi)
print(f"phi = {math.degrees(phi):.4f} deg, tan(45+phi/2) = {k:.5f}, Kp = {k*k:.5f}")
print(f"sigma1 at failure = {s1:.4f} MPa")
print(f"centre = {cen:.4f}, radius = {rad:.4f}")
print(f"sigma_n on failure plane = {sn:.4f} MPa")
print(f"tau on failure plane = {tau:.4f} MPa -> {tau:.2f}")
print(f"check envelope: c + mu*sn = {c + mu*sn:.4f}")
print(f"mistake: tau at sigma_n = 5 -> {c + mu*s3:.2f}; max shear (s1-s3)/2 -> {rad:.2f}")
print(f"sigma3*Kp = {s3*k*k:.4f}, 2c*k = {2*c*k:.4f}, radius*sin(phi) = {rad*math.sin(phi):.4f}, sin = {math.sin(phi):.5f}, cos = {math.cos(phi):.5f}")
