# Q50: dynamic Poisson's ratio from P and S wave travel times
L = 0.100
tp, ts = 0.025e-3, 0.04e-3
Vp, Vs = L / tp, L / ts
r2 = (Vp / Vs) ** 2
nu = (r2 - 2) / (2 * (r2 - 1))
print("Vp =", Vp, "m/s; Vs =", Vs, "m/s; (Vp/Vs)^2 =", r2)
print("nu =", round(nu, 5), "->", f"{nu:.2f}")
print("using (Vs/Vp) by mistake:", round(((Vs / Vp) ** 2 - 2) / (2 * ((Vs / Vp) ** 2 - 1)), 4))
