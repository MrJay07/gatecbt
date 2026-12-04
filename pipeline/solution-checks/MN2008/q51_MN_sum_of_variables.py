# GATE 2008 MN Q51: mean and sd of the sum of two independent variables
import math
m1, s1, m2, s2 = 3.0, 0.5, 2.5, 0.8
print("mean = %.2f" % (m1 + m2))
print("sd   = %.4f" % math.sqrt(s1**2 + s2**2))
print("adding sds = %.2f; sqrt(s2^2 - s1^2) = %.4f" % (s1 + s2, math.sqrt(s2**2 - s1**2)))
