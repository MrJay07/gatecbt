# GATE 2025 MN Q52 - standard error of the mean of 5 Fe assays
import math, statistics
x = [62, 64, 63, 60, 61]
n = len(x)
m = statistics.mean(x)
ss = sum((xi - m)**2 for xi in x)
s = math.sqrt(ss / (n - 1))
print("mean =", m, " sum of squares =", ss)
print("sample s (n-1) =", round(s, 5), " SE = s/sqrt(n) =", round(s / math.sqrt(n), 5))
sp = math.sqrt(ss / n)
print("mistake population sigma (n):", round(sp, 5), " SE =", round(sp / math.sqrt(n), 5))
print("mistake reporting s itself:", round(s, 4), "; variance of mean:", round(s**2 / n, 4))
