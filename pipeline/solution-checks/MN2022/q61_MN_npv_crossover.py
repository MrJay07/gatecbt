# GATE 2022 MN Q61 - discount rate at which NPV_A = NPV_B (Fisher crossover)
import math
def npvA(i): return -0.01 * i**2 - 0.02 * i + 4.44
def npvB(i): return -0.03 * i**2 - 0.01 * i + 6.55
# NPV_A - NPV_B = 0.02 i^2 - 0.01 i - 2.11 = 0
a, b, c = 0.02, -0.01, -2.11
disc = b * b - 4 * a * c
roots = [(-b + s * math.sqrt(disc)) / (2 * a) for s in (1, -1)]
print("discriminant = %.6f, roots = %s" % (disc, ["%.4f" % r for r in roots]))
i = roots[0]
print("crossover i = %.4f -> %.2f ; NPV_A = %.4f, NPV_B = %.4f" % (i, i, npvA(i), npvB(i)))
iA = (-0.02 + math.sqrt(0.02**2 + 4 * 0.01 * 4.44)) / (2 * 0.01)
iB = (-0.01 + math.sqrt(0.01**2 + 4 * 0.03 * 6.55)) / (2 * 0.03)
print("IRR_A = %.2f, IRR_B = %.2f (NPV = 0 for each, different rates)" % (iA, iB))
