# GATE 2014 GA Q5: population doubling at 20 % per year (compound growth)
import math
r = 0.20
n = math.log(2) / math.log(1 + r)
print("n = ln2/ln1.2 =", round(n, 4), "years")
for yr in range(0, 8):
    print(yr, "years: factor", round((1 + r) ** yr, 4), "-> population", round(5 * (1 + r) ** yr, 3), "million")
print("simple-interest mistake 1/0.2 =", 1 / r)
print("rule of 72:", 72 / 20)
