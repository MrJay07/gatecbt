# GATE 2008 MN Q49: maximum charge per delay from a PPV predictor
import math
K, b, V, R = 120.0, 1.0, 25.0, 100.0
SD = (K / V) ** (1 / b)          # V = K * SD^-b, SD = R/sqrt(Q)
Q = (R / SD) ** 2
print("SD = %.4f m/kg^0.5" % SD)
print("sqrt(Q) = %.4f, Q = %.2f kg" % (R / SD, Q))
# mistake: taking sqrt of SD literally, V = 120*(SD)^-0.5
SD2 = (K / V) ** 2
print("if V=120*SD^-0.5: SD = %.2f, Q = %.2f kg" % (SD2, (R / SD2) ** 2))
for opt, q in (("A", 404), ("B", 414), ("C", 434), ("D", 464)):
    print("option %s Q = %d kg -> V = %.2f mm/s" % (opt, q, K * math.sqrt(q) / R))
