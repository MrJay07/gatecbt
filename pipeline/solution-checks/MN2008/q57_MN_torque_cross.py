# GATE 2008 MN Q57: torque r x F
import numpy as np
r = np.array([1, -1, 6.0]); F = np.array([2, 3, -1.0])
T = np.cross(r, F)
print("r x F =", T, " |T| = %.4f N m" % np.linalg.norm(T))
print("|(-17,11,5)| = %.4f (j-term slip)" % np.linalg.norm([-17, 11, 5]))
print("|(-17,13,1)| = %.4f (k-term slip)" % np.linalg.norm([-17, 13, 1]))
print("|r||F| = %.4f (no sine)" % (np.linalg.norm(r) * np.linalg.norm(F)))
