# GATE 2021 MN Q8: |(a+b) x (a-b)| = 2 |a x b|
import numpy as np
a = np.array([1.3, 1.1, 0.0])   # any two vectors in a plane
b = np.array([2.0, 0.0, 0.0])
c = np.cross(a + b, a - b)
axb = np.cross(a, b)
print(f"(a+b)x(a-b) = {c}, a x b = {axb}")
print(f"|c| = {np.linalg.norm(c):.4f}, parallelogram area |a x b| = {np.linalg.norm(axb):.4f}, ratio = {np.linalg.norm(c)/np.linalg.norm(axb):.4f}")
print(f"triangle area = {np.linalg.norm(axb)/2:.4f}, ratio to triangle = {np.linalg.norm(c)/(np.linalg.norm(axb)/2):.4f}")
