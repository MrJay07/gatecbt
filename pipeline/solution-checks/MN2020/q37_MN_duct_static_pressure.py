# GATE 2020 MN Q37: static pressure 20 m inside a duct drawing air from the atmosphere
Q, A, rho, X, Rm, L = 2.0, 0.2, 1.2, 1.0, 1.0, 20.0
v = Q/A
VP = 0.5*rho*v*v
shock = X*VP
fric = Rm*L*Q*Q
pt = 0 - shock - fric
ps = pt - VP
print("v =", v, "m/s; VP =", VP, "Pa; shock =", shock, "Pa; friction =", fric, "Pa")
print("total pressure =", pt, "Pa; static pressure =", ps, "Pa ->", f"{ps:.1f}")
print("mistake, no VP:", pt, "; no shock:", -fric - VP, "; friction only:", -fric)
