# GATE 2011 MN Q2: what the dot and cross products look like for orthonormal and for parallel unit vectors
import numpy as np
i, j = np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
a = np.array([1.0, 2.0, 2.0]) / 3.0          # a unit vector
b = np.array([2.0, 1.0, -2.0]) / 3.0         # unit, orthogonal to a
for name, (u, v) in {"i, j": (i, j), "a, b": (a, b), "a, a (parallel)": (a, a)}.items():
    print(f"{name}: |u|={np.linalg.norm(u):.3f}, |v|={np.linalg.norm(v):.3f}, u.v={u@v:.3f}, |u x v|={np.linalg.norm(np.cross(u, v)):.3f}")
