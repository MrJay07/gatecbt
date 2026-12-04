# GATE 2020 MN Q28: belt speed for maximum power, Tc = T_max/3 = m v^2
import math
m, Tmax = 1.2, 2250.0
Tc = Tmax / 3
v = math.sqrt(Tc / m)
print("Tc =", Tc, "N; v =", round(v, 4), "m/s")
for k, vo in {"A": 46.48, "B": 38.73, "C": 25.00, "D": 35.36}.items():
    print(f"option {k}: v = {vo} -> m v^2 = {m*vo*vo:.1f} N ({m*vo*vo/Tmax:.3f} of T_max)")
print("mistake, Tc = T_max:", round(math.sqrt(Tmax/m), 2))
