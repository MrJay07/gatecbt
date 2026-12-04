# GATE 2018 MN Q28: sigma1 - 6 sigma3 = 30
k, C0 = 6.0, 30.0
ucs = C0 + k*0          # sigma3 = 0
s3_at_s1_zero = -C0 / k # sigma1 = 0
print("UCS =", ucs, "MPa ; sigma3 at sigma1=0 =", s3_at_s1_zero, "-> tensile strength =", -s3_at_s1_zero, "MPa")
