# GATE 2025 MN Q64 - BOD5 at 25 C from ultimate BOD and k20
import math
L0, k20, theta = 300.0, 0.22, 1.05
kT = k20 * theta**(25 - 20)
BOD5 = L0 * (1 - math.exp(-kT * 5))
print("theta^5 =", round(theta**5, 6), " k25 =", round(kT, 6), "/day")
print("exp(-5k) =", round(math.exp(-5 * kT), 6))
print("BOD5 at 25 C (mg/L) =", round(BOD5, 4))
print("mistake: k at 20 C:", round(L0 * (1 - math.exp(-k20 * 5)), 4))
print("mistake: base-10 rate:", round(L0 * (1 - 10**(-kT * 5)), 4))
