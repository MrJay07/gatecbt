# GATE 2022 MN Q60 - barometric pressure at shaft bottom in an intake (downcast) shaft
R, Q, rho, g, h, p_top = 0.05, 100.0, 1.2, 9.81, 400.0, 99.375e3
p_fric = R * Q**2
p_static = rho * g * h
p_bot = p_top + p_static - p_fric
print("friction loss = %.1f Pa, air column = %.1f Pa" % (p_fric, p_static))
print("bottom pressure = %.1f Pa = %.4f kPa -> %.2f" % (p_bot, p_bot / 1e3, p_bot / 1e3))
print("mistakes: friction added -> %.2f; friction ignored -> %.2f" % ((p_top + p_static + p_fric) / 1e3, (p_top + p_static) / 1e3))
