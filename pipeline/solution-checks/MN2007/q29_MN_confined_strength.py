# Q29: Mohr-Coulomb confined strength: sigma1 = sigma_c + k*sigma3, k = tan^2(45 + phi/2)
import math
sc, phi, s3 = 90.0, 30.0, 5.0
k = math.tan(math.radians(45 + phi/2))**2
s1 = sc + k*s3
print(f"k = {k:.4f}")
print(f"sigma1 = {sc} + {k:.4f}*{s3} = {s1:.2f} MPa")
# distractors
print(f"sc + s3 = {sc+s3:.2f}; sc + 4*s3 = {sc+4*s3:.2f}")
