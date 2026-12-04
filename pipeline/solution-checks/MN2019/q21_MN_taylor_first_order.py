# GATE 2019 MN Q21: f(1) = 5, f'(1) = -5, first-order Taylor estimate at x = 1.01
f1, df1, h = 5.0, -5.0, 0.01
est = f1 + df1 * h
print(f"f(1.01) ~ {f1} + ({df1})({h}) = {est:.4f} -> {est:.2f}")
print(f"sign slip: {f1 - df1*h:.2f}; using h = 1.01: {f1 + df1*1.01:.2f}")
