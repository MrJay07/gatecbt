# GATE 2007 MN Q78: power of a horizontal chain conveyor
g = 9.81
wc = 40.0        # kg per m of conveyor, chain + flights
mu_c, mu_m = 0.33, 0.5
eta = 0.80
Q = 120.0        # t/h
L = 120.0        # m
v = 0.9          # m/s
wm = Q * 1000 / 3600 / v       # kg of coal per m of conveyor
print("coal load wm = %.4f kg/m" % wm)
Fc = wc * L * mu_c * g
Fm = wm * L * mu_m * g
F = Fc + Fm
print("chain friction = %.1f N (%.1f kgf)" % (Fc, Fc / g))
print("coal friction  = %.1f N (%.1f kgf)" % (Fm, Fm / g))
print("total pull     = %.1f N" % F)
P_shaft = F * v / 1000
print("shaft power = %.3f kW" % P_shaft)
print("motor power = %.3f kW" % (P_shaft / eta))
# alternative: chain mass counted on both strands (40 kg/m per strand)
F2 = 2 * Fc + Fm
print("ALT both strands: pull %.1f N, motor power %.3f kW" % (F2, F2 * v / 1000 / eta))
print("cross-section of coal = %.4f m2 (bulk density 900)" % (wm / 900))
