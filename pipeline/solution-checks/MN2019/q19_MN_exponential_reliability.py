# GATE 2019 MN Q19: exponential life, reliability at t = MTTF = 1/lambda
import math
R = math.exp(-1)
print(f"R(MTTF) = e^-1 = {R:.6f} -> {R:.3f}")
print(f"unreliability F = 1 - e^-1 = {1-R:.6f} -> {1-R:.3f}")
print(f"median life fraction: R = 0.5 at t = ln2 * MTTF = {math.log(2):.4f} MTTF")
