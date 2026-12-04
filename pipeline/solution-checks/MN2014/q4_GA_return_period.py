# GATE 2014 GA Q4: annual probability 0.04 -> mean recurrence interval
p = 0.04
print("return period 1/p =", 1 / p, "years")
# check: mean of geometric distribution (trials until first success) by series
mean = sum(n * p * (1 - p) ** (n - 1) for n in range(1, 20000))
print("geometric mean (series) =", round(mean, 6))
print("mistake 100*p =", 100 * p)
