# GATE 2016 MN Q48 - enthalpy of air leaving a cooling coil
ma, h1, mw, cp, t1, t2 = 20.0, 100.0, 10.0, 4.18, 10.0, 20.0
Qw = mw * cp * (t2 - t1)
h2 = h1 - Qw / ma
print("heat picked up by water = %.2f kW; enthalpy drop = %.3f kJ/kgda; h2 = %.3f kJ/kgda" % (Qw, Qw / ma, h2))
print("mistakes: added %.2f; 20 C used as rise %.2f" % (h1 + Qw / ma, h1 - mw * cp * 20 / ma))
