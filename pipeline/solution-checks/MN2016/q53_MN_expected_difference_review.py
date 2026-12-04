# GATE 2016 MN Q53 (review) - expected difference of Al2O3 % between boreholes 200 m apart.
# Linear semivariogram: nugget 100 %^2, sill 300 %^2 at range 300 m.
import numpy as np
c0, sill, a_range, h = 100.0, 300.0, 300.0, 200.0
gam = c0 + (sill - c0) * h / a_range
print("gamma(200) = %.4f %%^2" % gam)
print("E[Z(x) - Z(x+h)] = m - m = 0 (stationary mean; a sill exists)")
print("Var[Z(x) - Z(x+h)] = 2 gamma = %.4f %%^2, sd = %.4f %%" % (2 * gam, np.sqrt(2 * gam)))
print("mistakes: sqrt(2 gamma) = %.2f, sqrt(gamma) = %.2f, gamma = %.2f" % (np.sqrt(2 * gam), np.sqrt(gam), gam))
# Monte Carlo check: pairs with variance = sill and covariance C(h) = sill - gamma(h)
rng = np.random.default_rng(2016)
m = 45.0                                    # any mean grade
C = np.array([[sill, sill - gam], [sill - gam, sill]])
Z = rng.multivariate_normal([m, m], C, size=400000)
dz = Z[:, 0] - Z[:, 1]
print("simulated: mean difference = %.3f %%, mean squared difference / 2 = %.2f %%^2" % (dz.mean(), (dz**2).mean() / 2))
