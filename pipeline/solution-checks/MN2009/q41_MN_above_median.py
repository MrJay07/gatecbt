# GATE 2009 MN Q41: mines above the 50th percentile (median)
import statistics
x = [10, 16, 14, 15, 14, 12, 17, 13, 15, 12]
s = sorted(x)
med = statistics.median(x)
print("sorted:", s)
print("median =", med)
print("mines above median:", [v for v in x if v > med], "count =", sum(v > med for v in x))
print("mines at or above median:", sum(v >= med for v in x))
