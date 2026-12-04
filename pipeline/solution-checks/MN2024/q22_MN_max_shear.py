# GATE 2024 MN Q22: sigma3 = -sigma1/2, tau_max = (sigma1 - sigma3)/2
from fractions import Fraction
s1 = Fraction(1)
s3 = -s1 / 2
print("tau_max/sigma1 =", (s1 - s3) / 2)
print("wrong (s1 + s3)/2 =", (s1 + s3) / 2)
