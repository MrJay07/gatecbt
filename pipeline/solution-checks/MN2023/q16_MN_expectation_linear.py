# GATE 2023 MN Q16: E(3X - 5Y) = 3E(X) - 5E(Y), checked on a small dependent joint distribution
import numpy as np

rng = np.random.default_rng(1)
X = rng.integers(0, 10, 200000).astype(float)
Y = 0.5 * X + rng.normal(2, 1, X.size)        # Y deliberately depends on X
lhs = np.mean(3 * X - 5 * Y)
rhs = 3 * X.mean() - 5 * Y.mean()
print(f"E(3X-5Y) = {lhs:.6f}")
print(f"3E(X)-5E(Y) = {rhs:.6f}")
print(f"option C value 3E(X)-5E(Y)-15E(XY) = {rhs - 15 * np.mean(X * Y):.4f}")
