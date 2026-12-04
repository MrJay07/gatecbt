# GATE 2018 MN Q21: T1/T2 = exp(mu*theta), T1 = 2 T2, mu = 0.21
import math
mu, ratio = 0.21, 2.0
theta = math.log(ratio) / mu
print(f"theta = ln2/0.21 = {theta:.5f} rad = {math.degrees(theta):.4f} deg")
print(f"wrong (log10): {math.degrees(math.log10(ratio) / mu):.4f} deg")
print(f"wrong (left in rad): {theta:.4f}")
