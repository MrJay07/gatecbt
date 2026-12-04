# GATE 2023 MN Q27: properties of a negative definite matrix
import numpy as np

for A in [np.array([[-2.0, 1.0], [1.0, -3.0]]),             # 2x2 negative definite
          np.array([[-4.0, 1.0, 0.0], [1.0, -3.0, 1.0], [0.0, 1.0, -2.0]])]:  # 3x3
    ev = np.linalg.eigvalsh(A)
    print(f"n = {A.shape[0]}: eigenvalues = {np.round(ev, 4)}, det = {np.linalg.det(A):.4f}, trace = {np.trace(A):.1f}")
print("det = product of n negative eigenvalues = (-1)^n * positive, so det > 0 when n is even")
