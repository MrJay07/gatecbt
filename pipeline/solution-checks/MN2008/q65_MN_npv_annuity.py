# GATE 2008 MN Q65: minimum annuity x for NPV >= 0 (200 at t=0, x at end of years 1-4, i = 10%)
i, n, P = 0.10, 4, 200.0
pa = (1 - (1 + i) ** -n) / i
print(f"(P/A, 10%, 4) = {pa:.5f}")
print(f"x = 200 / {pa:.5f} = {P / pa:.3f}")
print(f"NPV check at x = {P/pa:.3f}: {-P + (P/pa) * pa:.6f}")
print(f"(no discounting: 200/4 = {P/n:.1f})")
print(f"(compounding 200 forward and dividing by 4: {P*(1+i)**n/n:.2f})")
for opt, x in (("B", 54), ("C", 42), ("D", 35), ("A", 63)):
    print(f"option {opt}: x = {x} -> NPV = {-P + x*pa:.2f}")
