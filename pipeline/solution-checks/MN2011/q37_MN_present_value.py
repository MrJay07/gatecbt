# GATE 2011 MN Q37 - present value, 10 % p.a. compounded quarterly, 5 years
import math
F = 120000
f_q = (1 + 0.10 / 4) ** 20
print("(1.025)^20 =", round(f_q, 6), " PV =", round(F / f_q, 2))
print("annual compounding: 1.1^5 =", round(1.1**5, 6), " PV =", round(F / 1.1**5, 2))
print("effective annual rate =", round((1.025)**4 - 1, 6))
print("continuous: PV =", round(F * math.exp(-0.5), 2))
print("quarterly rate for only 5 periods: PV =", round(F / 1.025**5, 2))
print("option A 72,233 differs from quarterly PV by", round(F / f_q - 72233, 2))
