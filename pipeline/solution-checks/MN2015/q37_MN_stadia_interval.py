# GATE 2015 MN Q37: stadia hair interval from a known distance
f, d = 0.25, 0.15          # m
D = 50.0                   # m
s = 1.780 - 1.285          # staff intercept, m
C = f + d                  # additive constant
k = (D - C) / s            # multiplying constant f/i
i = f / k
print("staff intercept s, m =", round(s, 4))
print("additive constant f+d, m =", C)
print("multiplying constant f/i =", round(k, 5))
print("stadia interval i, mm =", round(i * 1000, 5))
print("mistake - ignoring additive constant: i, mm =", round(f / (D / s) * 1000, 5))
print("mistake - using f only (no d): i, mm =", round(f / ((D - f) / s) * 1000, 5))
