# GATE 2021 MN Q12: positive definite matrix -> all eigenvalues > 0, det > 0 (non-singular)
import numpy as np
A = np.array([[2.0, 1.0], [1.0, 2.0]])
w, V = np.linalg.eigh(A)
print(f"eigenvalues = {w}, det = {np.linalg.det(A):.4f} (= product {np.prod(w):.4f})")
rng = np.random.default_rng(0)
xs = rng.normal(size=(5, 2))
print("x^T A x for random nonzero x:", [round(float(x @ A @ x), 4) for x in xs])
B = np.array([[1.0, 2.0], [2.0, 1.0]])   # has a negative eigenvalue
wb, Vb = np.linalg.eigh(B)
x = Vb[:, 0]
print(f"indefinite example eigenvalues = {wb}, x^T B x for its eigenvector = {float(x @ B @ x):.4f}")
