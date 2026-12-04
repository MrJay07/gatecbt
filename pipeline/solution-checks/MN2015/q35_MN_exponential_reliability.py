# GATE 2015 MN Q35: reliability with exponential failures
import math
mtbf, t = 3000.0, 750.0
lam = 1 / mtbf
R = math.exp(-lam * t)
print("lambda per h =", lam)
print("R(750) = exp(-0.25) =", round(R, 6))
print("mistake 1 - t/MTBF =", round(1 - t / mtbf, 4), "(linear approximation)")
print("mistake 2 - unreliability =", round(1 - R, 4))
