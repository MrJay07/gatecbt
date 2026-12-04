# GATE 2014 MN Q25 - PERT: project variance = sum of activity variances on critical path
sd = [2, 2, 1]
print("variances =", [s**2 for s in sd], " project variance =", sum(s**2 for s in sd))
print("mistake, sum of SDs =", sum(sd), "; (sum of SDs)^2 =", sum(sd)**2)
