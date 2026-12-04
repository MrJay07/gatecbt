# Q42: t-tests on regression coefficients, n = 50
n = 50
df = n - 2
t_int = 29.6 / 13.45
t_slope = 2.5 / 1.32
# two-tailed 0.05 -> one-tail 0.025 column; interpolate DF 30 and 60 on 1/DF
t30, t60 = 2.042, 2.000
tcrit = t60 + (t30 - t60) * (1 / df - 1 / 60) / (1 / 30 - 1 / 60)
print("df =", df)
print("t(intercept) =", round(t_int, 4), " t(slope) =", round(t_slope, 4))
print("two-tailed critical t (interp.) =", round(tcrit, 4))
print("one-tailed 0.05 critical t ~", 1.671, "to", 1.697)
