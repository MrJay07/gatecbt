# GATE 2019 MN Q52: power of an ANFO column = energy released / detonation time of the column
import math
d, Lc, rho = 0.200, 8.0, 800.0      # m, m, kg/m^3
Qe = 912.0 * 4.2                    # kJ/kg  (912 kcal/kg x 4.2 kJ/kcal)
VOD = 4500.0                        # m/s
m = math.pi * d**2 / 4 * Lc * rho
E = m * Qe * 1e3                    # J
t = Lc / VOD                        # s (bottom initiation: wave runs full column length)
P = E / t
print(f"charge mass = {m:.4f} kg ; heat = {Qe:.1f} kJ/kg")
print(f"energy = {E/1e6:.4f} MJ ; time = {t*1e3:.5f} ms")
print(f"power = {P:.4e} W = {P/1e9:.4f} GW -> {P/1e9:.1f}")
print(f"same via rate form rho*A*VOD*Q = {rho*math.pi*d**2/4*VOD*Qe*1e3/1e9:.4f} GW")
print(f"mistake: using 4.186 kJ/kcal: {E/4.2*4.186/t/1e9:.4f} GW")
print(f"mistake: energy left in kcal (no x4.2): {P/4.2/1e9:.4f}")
print(f"mistake: 200 mm taken as radius: {P*4/1e9:.4f} GW")
