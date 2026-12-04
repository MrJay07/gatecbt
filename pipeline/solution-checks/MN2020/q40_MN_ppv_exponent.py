# GATE 2020 MN Q40: site exponent B in PPV = k (D/sqrt(Q))^B
import math
v1, D1, Q1 = 5.5, 200.0, 100.0
v2, D2, Q2 = 3.4, 300.0, 100.0
SD1, SD2 = D1/math.sqrt(Q1), D2/math.sqrt(Q2)
B = math.log(v2/v1)/math.log(SD2/SD1)
k = v1/SD1**B
print("SD1 =", SD1, "SD2 =", SD2)
print("B =", round(B, 6), "->", f"{B:.3f}", "; k =", round(k, 3))
print("check v2 =", round(k*SD2**B, 4))
print("mistake, log10 of distances only with ratio inverted:", f"{math.log(v1/v2)/math.log(SD2/SD1):.3f}")
