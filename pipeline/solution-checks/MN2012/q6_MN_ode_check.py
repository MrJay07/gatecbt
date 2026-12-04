# GATE 2012 MN Q6: y = A/x + B satisfies y'' + (2/x) y' = 0 (numerical check)
A, B = 3.7, -1.2
y = lambda x: A / x + B
h = 1e-4
for x in (0.5, 1.0, 2.5):
    d1 = (y(x + h) - y(x - h)) / (2 * h)
    d2 = (y(x + h) - 2 * y(x) + y(x - h)) / h**2
    print(f"x={x}: y'={d1:.5f} (exact {-A/x**2:.5f}), y''={d2:.4f} (exact {2*A/x**3:.4f}), "
          f"y''+2y'/x = {d2 + 2*d1/x:.2e},  (y'')^2+2y'/x = {d2**2 + 2*d1/x:.3f}")
