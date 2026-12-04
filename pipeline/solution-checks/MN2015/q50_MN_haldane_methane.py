# GATE 2015 MN Q50: Haldane analysis - CH4, CO, H2 from contraction, CO2 and O2 used
import numpy as np
# per unit volume of gas burnt: [contraction, CO2 formed, O2 used]
# CH4 + 2O2 -> CO2 + 2H2O(l): contraction 2, CO2 1, O2 2
# CO + 0.5O2 -> CO2         : contraction 0.5, CO2 1, O2 0.5
# H2 + 0.5O2 -> H2O(l)      : contraction 1.5, CO2 0, O2 0.5
M = np.array([[2, 0.5, 1.5], [1, 1, 0], [2, 0.5, 0.5]])
b = np.array([10.0, 6.0, 9.5])
m, c, h = np.linalg.solve(M, b)
print("CH4 % =", round(m, 4), " CO % =", round(c, 4), " H2 % =", round(h, 4))
print("check:", M @ np.array([m, c, h]))
print("mistake - CH4 = CO2 formed:", 6.0, " CH4 = contraction/2:", 5.0, " CH4 = O2/2:", 4.75)
