# GATE 2022 MN Q43 - Newton's law of heating: T = TR - (TR - T0) e^{-kt}
import math
TR, T0, T1, t1, T2 = 40.0, 2.0, 15.0, 2.0, 39.5
k = math.log((TR - T0) / (TR - T1)) / t1
t2 = math.log((TR - T0) / (TR - T2)) / k
print("k = %.6f /min" % k)
print("t = %.4f min -> %.2f" % (t2, t2))
print("linear-rate mistake: %.2f min" % ((T2 - T0) / ((T1 - T0) / t1)))
