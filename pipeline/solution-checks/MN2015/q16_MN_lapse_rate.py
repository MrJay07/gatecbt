# GATE 2015 MN Q16: 30.2 C at 20 m, 28.9 C at 120 m
T1, z1, T2, z2 = 30.2, 20.0, 28.9, 120.0
rate = (T1 - T2) / (z2 - z1) * 1000   # C per km
print("environmental lapse rate =", f"{rate:.2f}", "C/km")
print("dry adiabatic lapse rate = 9.76 C/km (g/cp = 9.81/1005)", f"{9.81/1005*1000:.2f}")
print("superadiabatic" if rate > 9.76 else "not superadiabatic")
