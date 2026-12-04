# GATE 2009 MN Q2: area of the normal curve within mean +/- 1 standard deviation
import math
def within(k):
    return math.erf(k / math.sqrt(2))
for k in (0.6745, 1, 1.5, 2):
    print(f"P(|Z| < {k}) = {within(k)*100:.2f} %")
