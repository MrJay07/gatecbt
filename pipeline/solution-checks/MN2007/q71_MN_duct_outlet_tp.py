# GATE 2007 MN Q71: total pressure at duct outlet (gauge)
rho, v = 1.1, 8.0
pv = 0.5 * rho * v**2
ps_out = 0.0                     # air discharges to atmosphere: static gauge = 0
pt_out = ps_out + pv
print("velocity pressure = %.2f Pa" % pv)
print("total pressure at outlet = %.2f Pa" % pt_out)
