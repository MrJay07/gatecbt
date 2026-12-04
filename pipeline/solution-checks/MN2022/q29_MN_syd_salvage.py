# GATE 2022 MN Q29: sum-of-years-digits; cost 21,00,000; life 15 y; depreciation in year 4 = 2,00,000
from fractions import Fraction
C, n, D4 = 2100000, 15, 200000
SYD = n * (n + 1) // 2
f4 = Fraction(n - 4 + 1, SYD)
S = C - D4 / f4
print("SYD =", SYD, " year-4 fraction =", f4, "=", float(f4))
print("Reading 1 (charge for year 4): C - S =", float(D4 / f4), " salvage =", float(S))
for t in range(1, 5):
    print(f"  year {t}: depreciation = {float(Fraction(n - t + 1, SYD) * (C - S)):.1f}")
cum4 = Fraction(sum(n - t + 1 for t in range(1, 5)), SYD)
S_alt = C - D4 / cum4
print("Reading 2 (accumulated over 4 years): fraction =", cum4, " salvage =", round(float(S_alt), 1))
# common mistakes
print("Using year-4 fraction 11/120 (n - t): salvage =", round(float(C - D4 / Fraction(n - 4, SYD)), 1))
print("Straight line (C-S)/15 = 2,00,000: salvage =", C - D4 * n)
