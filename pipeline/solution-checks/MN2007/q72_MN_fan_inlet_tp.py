# GATE 2007 MN Q72: total pressure at the fan inlet (gauge)
rho, v = 1.1, 8.0
pv = 0.5 * rho * v**2
X = 1.2
shock = X * pv
fric_in = 3.0 * 50
pt_in = 0.0 - shock - fric_in
print("VP = %.2f Pa, entry shock loss = %.2f Pa, friction (50 m) = %.1f Pa" % (pv, shock, fric_in))
print("total pressure at fan inlet = %.2f Pa" % pt_in)
print("static pressure at fan inlet = %.2f Pa" % (pt_in - pv))
print("ignoring shock: %.1f Pa" % (-fric_in))
