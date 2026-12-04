# GATE 2009 MN Q55: motor input power for a pump
rho, g = 1000.0, 9.81
Q = 2100 / 1000 / 60
H, ep, em = 100.0, 0.70, 0.90
Pw = rho * g * Q * H / 1000
print("Q = %.4f m3/s" % Q)
print("water power = %.3f kW" % Pw)
print("pump shaft power = %.3f kW" % (Pw / ep))
print("motor input = %.3f kW" % (Pw / (ep * em)))
print("mistake: Pw*em/ep = %.2f kW" % (Pw * em / ep))
