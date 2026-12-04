# GATE 2012 MN Q35: Stokes settling velocity of a 1 micron water droplet in air
rho, d, mu, g = 1000.0, 1e-6, 1.85e-5, 9.81
v = rho * g * d ** 2 / (18 * mu)
print("v = rho g d^2 / (18 mu) =", v, "m/s =", round(v / 1e-5, 3), "x 1e-5 m/s")
print("mistake: radius instead of diameter (d=0.5 um):", round(rho*g*(0.5e-6)**2/(18*mu)/1e-5, 3), "x 1e-5")
print("mistake: 9 mu instead of 18 mu:", round(2 * v / 1e-5, 3), "x 1e-5")
