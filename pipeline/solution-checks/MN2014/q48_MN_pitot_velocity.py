# GATE 2014 MN Q48 - velocity from pitot-static readings (alcohol manometer)
import math
sg, g, rho = 0.8, 9.81, 1.2
hv = (10.2 - 8.8) / 1000
pv = sg * 1000 * g * hv
print("velocity head (m alcohol) =", hv, " velocity pressure (Pa) =", round(pv, 4))
print("v (m/s) =", round(math.sqrt(2 * pv / rho), 4))
print("mistake, water gauge:", round(math.sqrt(2 * 1000 * g * hv / rho), 4))
print("mistake, total head 10.2 mm used:", round(math.sqrt(2 * sg * 1000 * g * 0.0102 / rho), 4))
