# GATE 2016 MN Q53 - expected (rms) difference from semivariogram
import math
c0, sill, a, h = 100.0, 300.0, 300.0, 200.0
g = c0 + (sill - c0) * h / a if h < a else sill
print("gamma(200) = %.4f %%^2" % g)
print("mean squared difference 2*gamma = %.4f %%^2" % (2 * g))
print("rms difference sqrt(2 gamma) = %.4f %%" % math.sqrt(2 * g))
print("mistakes: sqrt(gamma) = %.4f; gamma itself = %.4f; sqrt(2*sill) = %.4f" % (math.sqrt(g), g, math.sqrt(2 * sill)))
