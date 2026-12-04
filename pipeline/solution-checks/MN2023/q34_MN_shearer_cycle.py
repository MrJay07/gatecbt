# Q34: production per web (cycle) of a DERDS longwall face
h, web, L, rho = 3.0, 0.5, 150.0, 1.4
P = h * web * L * rho
print("volume per web =", h * web * L, "m^3")
print("production per cycle =", round(P, 1), "t")
print("if a cycle = two webs (there and back):", round(2 * P, 1), "t")
