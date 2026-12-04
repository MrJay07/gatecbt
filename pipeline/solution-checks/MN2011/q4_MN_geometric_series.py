# GATE 2011 MN Q4: 1 + 1/2 + 1/4 + 1/8 + ...
a, r = 1.0, 0.5
for n in (5, 10, 20, 40):
    print(f"S_{n} = {sum(a*r**k for k in range(n)):.10f}")
print("sum to infinity a/(1-r) =", a/(1-r))
