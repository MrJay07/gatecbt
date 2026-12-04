# GATE 2022 MN Q57 - inert gas to bring point A out of the Coward explosive triangle
V = 10000.0
A = (7.0, 17.0)            # CH4 %, O2 %
P1, P2 = (5.0, 20.0), (6.0, 12.0)   # lower-limit line: LEL point -> nose (read from the dashed lines)
# dilution with pure inert gas: (x, y) = f*(7, 17), f = V/(V+Vi)
# lower-limit line: x = 5 + (20 - y)/8
slope = (P2[0] - P1[0]) / (P1[1] - P2[1])     # dx per unit drop in O2
f = (P1[0] + slope * P1[1]) / (A[0] + slope * A[1])
Vi = V * (1 / f - 1)
print("dilution factor f = %.6f, mixture at boundary = (%.4f %% CH4, %.4f %% O2)" % (f, A[0] * f, A[1] * f))
print("inert gas = %.4f m3 -> %.1f" % (Vi, Vi))
print("mistake CH4 to 5%%: %.1f m3" % (V * (A[0] / 5 - 1)))
import math
print("continuous purge (displacement) reading: %.1f m3" % (V * math.log(1 / f)))
