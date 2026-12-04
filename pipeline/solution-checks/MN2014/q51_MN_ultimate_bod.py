# GATE 2014 MN Q51 - ultimate BOD from BOD5
import math
B5, k, t = 80.0, 0.16, 5
f_e = 1 - math.exp(-k * t)
f_10 = 1 - 10**(-k * t)
print("1 - e^-kt =", round(f_e, 5), " L0 (base e) =", round(B5 / f_e, 3))
print("1 - 10^-kt =", round(f_10, 5), " L0 (base 10) =", round(B5 / f_10, 3))
for L0 in (85, 100, 120):
    k_impl = -math.log(1 - B5 / L0) / t
    print("L0 =", L0, "-> fraction exerted", round(B5 / L0, 4), " implied k (base e) =", round(k_impl, 4))
