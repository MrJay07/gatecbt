# GATE 2007 MN Q79: same conveyor working uphill at 1 in 10 (linked to Q78)
import math
g = 9.81
wc, mu_c, mu_m, eta = 40.0, 0.33, 0.5, 0.80
Q, L, v = 120.0, 120.0, 0.9
wm = Q * 1000 / 3600 / v
Ffric = (wc * mu_c + wm * mu_m) * L * g      # Q78 pull
lift = wm * L * g * (1 / 10)                 # raise coal through L/10
F = Ffric + lift
print("Q78 pull = %.1f N; motor power = %.3f kW" % (Ffric, Ffric * v / 1000 / eta))
print("lift of coal = %.1f N (height %.1f m)" % (lift, L / 10))
print("uphill pull = %.1f N" % F)
print("shaft power = %.3f kW; motor power = %.3f kW" % (F * v / 1000, F * v / 1000 / eta))
# check of lifting power directly: m_dot g h
mdot = Q * 1000 / 3600
print("lift power directly = %.3f kW (shaft), %.3f kW (motor)" % (mdot * g * 12 / 1000, mdot * g * 12 / 1000 / eta))
# exact angle treatment
th = math.atan(0.1)
Fx = (wc * mu_c + wm * mu_m) * L * g * math.cos(th) + wm * L * g * math.sin(th)
print("with cos/sin (tan = 0.1): motor power = %.3f kW" % (Fx * v / 1000 / eta))
Fd = Ffric - lift
print("downhill (wrong direction): motor power = %.3f kW" % (Fd * v / 1000 / eta))
# alternative: 40 kg/m per strand, return-strand friction added (chain weight still cancels)
F2 = (2 * wc * mu_c + wm * mu_m) * L * g + lift
print("ALT both strands uphill: motor power = %.3f kW" % (F2 * v / 1000 / eta))
