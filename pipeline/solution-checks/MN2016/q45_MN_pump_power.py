# GATE 2016 MN Q45 - pump power
import math
L, ang, gpm, gal, fr, eta, rho, g = 250.0, 34.0, 500.0, 3.8, 0.10, 0.70, 1000.0, 9.81
h = L * math.sin(math.radians(ang))
H = h * (1 + fr)
Q = gpm * gal / 1000 / 60
P = rho * g * Q * H / eta / 1000
print("static lift = %.4f m, total head = %.4f m, Q = %.6f m3/s" % (h, H, Q))
print("water power = %.4f kW, electric power = %.4f kW" % (rho * g * Q * H / 1000, P))
print("mistakes: 250 m as head %.2f kW; no friction %.2f kW; no efficiency %.2f kW" % (
    rho * g * Q * L * 1.1 / eta / 1000, rho * g * Q * h / eta / 1000, rho * g * Q * H / 1000))
