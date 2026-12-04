# GATE 2008 MN Q37: torque from power and drum speed
P, v, r = 308.0, 7.0, 2.5   # kW, m/s, m
w = v / r
print("omega = %.3f rad/s" % w)
print("rope pull F = P/v = %.3f kN" % (P / v))
print("torque T = P/omega = %.3f kN m" % (P / w))
