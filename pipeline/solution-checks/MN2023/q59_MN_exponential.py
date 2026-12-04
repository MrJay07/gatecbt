# Q59: P(no accident in 10 days), exponential inter-arrival times
import math
d = [10, 15, 6, 18, 12, 14, 16, 9, 21, 15, 26, 18, 22, 25, 13]
mean = sum(d) / len(d)
p = math.exp(-10 / mean)
print("n =", len(d), " sum =", sum(d), " mean =", mean, " lambda =", 1 / mean)
print("P(T > 10) =", round(p, 5), "->", f"{p:.2f}")
print("complement (wrong):", round(1 - p, 4))
s = sorted(d); med = s[len(s) // 2]
print("median =", med, " exp(-10/median) =", round(math.exp(-10 / med), 4))
