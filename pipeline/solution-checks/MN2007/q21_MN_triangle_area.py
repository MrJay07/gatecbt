# GATE 2007 MN Q21: area of triangle with sides a = i+j+k, b = -i-j+k
import numpy as np
a = np.array([1, 1, 1]); b = np.array([-1, -1, 1])
c = np.cross(a, b)
print("a x b =", c, " |a x b| =", np.linalg.norm(c))
print("area = |a x b|/2 =", np.linalg.norm(c) / 2, " sqrt(2) =", np.sqrt(2))
