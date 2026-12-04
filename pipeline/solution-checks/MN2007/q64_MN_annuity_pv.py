# GATE 2007 MN Q64: present value of a 3-year annuity at 10%
A, i, n = 10000, 0.10, 3
terms = [A / (1 + i) ** k for k in range(1, n + 1)]
for k, t in enumerate(terms, 1):
    print("year %d: %.2f" % (k, t))
pv = sum(terms)
print("PV factor = %.5f" % ((1 - (1 + i) ** -n) / i))
print("PV = %.2f" % pv)
print("one year only: %.2f; two years: %.2f; compound to FV/(1+i)^? FV = %.2f" % (terms[0], terms[0] + terms[1], A * ((1 + i) ** n - 1) / i))
# discount rate that would give option (D) 26,446
for r in (0.065, 0.066, 0.067):
    print("r = %.3f: PV = %.0f" % (r, sum(A / (1 + r) ** k for k in range(1, n + 1))))
