# GATE 2010 MN Q22: exponential distribution, variance 1600 h^2
import math
var = 1600.0
mean = math.sqrt(var)
lam = 1 / mean
print(f"mean = sqrt(var) = {mean:.1f} h; lambda = {lam:.4f} per h; check 1/lambda^2 = {1/lam**2:.1f}")
print("half the variance =", var / 2, "; 2*sqrt(var) =", 2 * mean)
