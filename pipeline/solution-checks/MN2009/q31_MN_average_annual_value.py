# GATE 2009 MN Q31: straight-line depreciation, n = 5 y, S = 0; average annual value as % of P
P, S, n = 100.0, 0.0, 5
d = (P - S) / n
begin = [P - d * k for k in range(n)]          # book value at start of each year
end = [P - d * (k + 1) for k in range(n)]      # book value at end of each year
mid = [(b + e) / 2 for b, e in zip(begin, end)]
print("annual depreciation % =", d)
print("start-of-year values", begin, "average =", sum(begin) / n)
print("AAI formula (P-S)(n+1)/(2n)+S =", (P - S) * (n + 1) / (2 * n) + S)
print("end-of-year values", end, "average =", sum(end) / n)
print("mid-year / (P+S)/2 average =", sum(mid) / n, (P + S) / 2)
