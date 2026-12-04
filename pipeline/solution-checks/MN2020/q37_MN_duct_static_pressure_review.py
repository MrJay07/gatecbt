# GATE 2020 MN Q37 (review): signed gauge pressures along a duct drawing air from still atmosphere
rho, A, Q, X, Rm, x = 1.2, 0.2, 2.0, 1.0, 1.0, 20.0
v = Q/A
pv = 0.5*rho*v**2
shock = X*pv
fric = Rm*x*Q**2
pt_in = 0 - shock                 # total pressure just inside the entry (gauge)
ps_in = pt_in - pv                # static pressure just inside the entry
pt = pt_in - fric                 # total pressure at 20 m
ps = pt - pv                      # static pressure at 20 m
print(f"v = {v} m/s, pv = {pv} Pa, shock = {shock} Pa, friction over {x} m = {fric} Pa")
print(f"just inside entry: pt = {pt_in} Pa, ps = {ps_in} Pa")
print(f"at 20 m: pt = {pt} Pa, ps = {ps} Pa -> {ps:.1f}  (closed form -( (1+X) pv + R L Q^2 ) = {-((1+X)*pv + Rm*x*Q**2):.1f})")
print("in key range -205 to -195:", -205 <= ps <= -195, "; magnitude +200 in range:", -205 <= 200 <= -195)
print(f"mistakes: total pressure {pt:.1f}; no shock {-(pv+fric):.1f}; friction only {-fric:.1f}")
