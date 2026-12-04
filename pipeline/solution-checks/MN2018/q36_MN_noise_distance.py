# GATE 2018 MN Q36: point source, inverse-square: L2 = L1 - 20 log10(r2/r1)
import math
L1, r1, r2 = 90.0, 50.0, 70.0
dL = 20*math.log10(r2/r1)
print("attenuation =", round(dL, 4), "dB ; L2 =", round(L1 - dL, 4), "dB")
print("mistake line source 10log:", round(L1 - 10*math.log10(r2/r1), 4))
print("mistake linear 90*50/70:", round(L1*r1/r2, 4))
