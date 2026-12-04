# GATE 2021 MN Q36 - one-sample t statistic
from statistics import mean, stdev, pstdev
from math import sqrt
x = [58, 56, 60, 64, 62]
mu0 = 62
xb, s = mean(x), stdev(x)
t = (xb - mu0) / (s / sqrt(len(x)))
print("mean = %.3f, s (n-1) = %.4f, s/sqrt(n) = %.4f" % (xb, s, s / sqrt(len(x))))
print("t = %.3f" % t)
print("mistake with population sd: t = %.3f" % ((xb - mu0) / (pstdev(x) / sqrt(len(x)))))
