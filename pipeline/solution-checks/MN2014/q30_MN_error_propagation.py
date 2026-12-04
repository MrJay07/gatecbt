# GATE 2014 MN Q30 - standard error of a sum of independent lengths
import math
e = [0.021, 0.029, 0.025]
print("sum of squares =", sum(x * x for x in e))
print("standard error of AD (m) =", round(math.sqrt(sum(x * x for x in e)), 5))
print("mistake, simple sum =", sum(e), "; mean =", round(sum(e) / 3, 5), "; sum of squares =", round(sum(x*x for x in e), 5))
print("total length AD =", round(125.85 + 205.72 + 246.21, 2))
