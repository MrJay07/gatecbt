# GATE 2007 MN Q74: relationship between alumina and silica
import numpy as np
al = np.array([46, 42, 45, 43, 44], float)
si = np.array([1, 5, 2, 4, 3], float)
print("alumina + silica =", (al + si).tolist())
r = np.corrcoef(al, si)[0, 1]
b, a = np.polyfit(al, si, 1)
print("Pearson r = %.4f" % r)
print("fit: silica = %.3f + %.3f * alumina" % (a, b))
