"""MN2009 Q31 review: readings of 'average annual value' (straight line, n = 5, S = 0)."""
P, S, n = 100.0, 0.0, 5
dep = (P - S) / n
print(f"annual straight-line charge (P-S)/n = {dep:.1f} % of P  -> option A (key)")
# zero-interest annual worth of the first cost: capital recovery factor at i = 0 is 1/n
print(f"annual worth at i = 0: (P-S)/n + S*0 = {(P - S) / n:.1f} %")
start = [P - dep * k for k in range(n)]
end = [P - dep * (k + 1) for k in range(n)]
print(f"start-of-year book values {start} -> mean {sum(start)/n:.1f} % (AAI, option D)")
print(f"AAI formula (P-S)(n+1)/(2n) + S = {(P - S) * (n + 1) / (2 * n) + S:.1f} %")
print(f"end-of-year book values {end} -> mean {sum(end)/n:.1f} % (option B)")
print(f"continuous mean (P+S)/2 = {(P + S) / 2:.1f} % (option C)")
