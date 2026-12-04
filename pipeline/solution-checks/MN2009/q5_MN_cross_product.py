# GATE 2009 MN Q5: k x j in a right-handed system
import numpy as np
i, j, k = np.eye(3)
print("k x j =", np.cross(k, j))
print("j x k =", np.cross(j, k))
