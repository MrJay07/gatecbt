# GATE 2019 MN Q33: NPV at 10 % of projects A and B (Rs crore)
r = 0.10
A = [-200, 0, 200, 140, 0]
B = [-300, 0, 100, 150, 200]
def npv(cf):
    return sum(c / (1 + r)**t for t, c in enumerate(cf))
for name, cf in (("A", A), ("B", B)):
    terms = [c / (1 + r)**t for t, c in enumerate(cf)]
    print(name, ["%.3f" % x for x in terms], "NPV = %.3f" % npv(cf))
print("undiscounted sums: A =", sum(A), " B =", sum(B))
