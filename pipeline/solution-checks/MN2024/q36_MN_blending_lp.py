# GATE 2024 MN Q36: blending LP, maximise profit
price = 4500
c1, c2 = 1500, 1200
g1, g2 = 63, 58
def profit(x1, x2):
    return (price - c1) * x1 + (price - c2) * x2
def grade(x1, x2):
    return (g1 * x1 + g2 * x2) / (x1 + x2)
print("unit profits:", price - c1, price - c2)
# grade constraint: 63x1+58x2 >= 60(x1+x2) -> 3x1 >= 2x2
# vertices of feasible region with x1<=1600, x2<=2000, x1+x2<=2500
cands = {"A": (1000, 1500), "B": (1333.3, 1166.7), "C": (1600, 900), "D": (500, 2000)}
for k, (a, b) in cands.items():
    feas = (a <= 1600 and b <= 2000 and a + b <= 2500 + 1e-6 and 3 * a >= 2 * b - 1e-6)
    print(k, a, b, f"grade={grade(a,b):.3f}%", f"profit={profit(a,b):,.0f}", "feasible" if feas else "INFEASIBLE")
# brute-force check over a grid
best = max(((profit(a, b), a, b) for a in range(0, 1601, 10) for b in range(0, 2001, 10)
            if a + b <= 2500 and 3 * a >= 2 * b), key=lambda t: t[0])
print("grid optimum:", best)
