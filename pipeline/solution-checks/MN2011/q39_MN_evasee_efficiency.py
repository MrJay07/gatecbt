# GATE 2011 MN Q39 - evasee efficiency
rho, A_out, ratio = 1.2, 18.0, 4
A_in = A_out / ratio
Q1, p1, Q0 = 150.0, 1000.0, 120.0
R = p1 / Q1**2
p0 = R * Q0**2
gain = p1 - p0
v_in, v_out = Q1 / A_in, Q1 / A_out
theo = 0.5 * rho * (v_in**2 - v_out**2)
print("A_in =", A_in, " v_in =", round(v_in, 4), " v_out =", round(v_out, 4))
print("R =", round(R, 6), " mine pressure at 120 m3/s =", round(p0, 3), " actual regain =", round(gain, 3), "Pa")
print("theoretical regain =", round(theo, 3), "Pa;  efficiency =", round(100 * gain / theo, 3), "%")
print("if outlet VP is ignored: theo =", round(0.5 * rho * v_in**2, 3), " eff =", round(100 * gain / (0.5 * rho * v_in**2), 3))
for e in (57.6, 43.2, 39.06, 37.7):
    print(f"option {e} % -> implied actual regain = {e/100*theo:.2f} Pa")
