# GATE 2009 MN Q32: forcing duct, fan total pressure = R Q^2 + exit velocity pressure
Q, A, R, rho = 2.0, 0.3, 40.0, 1.2
pf = R * Q**2
v = Q / A
pv = 0.5 * rho * v**2
print("frictional loss R Q^2 = %.2f Pa" % pf)
print("duct velocity = %.4f m/s, velocity pressure = %.2f Pa" % (v, pv))
print("fan total pressure = %.2f Pa" % (pf + pv))
print("friction minus velocity pressure = %.2f Pa" % (pf - pv))
