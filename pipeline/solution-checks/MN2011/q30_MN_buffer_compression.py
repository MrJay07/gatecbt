# GATE 2011 MN Q30: 1 t car at 10 km/h stopped by a spring buffer, k = 200 kN/m
from math import sqrt
m, v, k = 1000.0, 10/3.6, 200e3
KE = 0.5*m*v**2
x = sqrt(2*KE/k)
print(f"v = {v:.4f} m/s, KE = {KE:.1f} J, x = sqrt(2 KE/k) = {x*1000:.1f} mm")
print(f"mistake: spring energy taken as k x^2 (1/2 dropped) -> {sqrt(KE/k)*1000:.1f} mm")
print(f"mistake: speed left in km/h-based m/s error, v = 10 m/s -> {sqrt(m*10**2/k)*1000:.0f} mm")
print(f"option values: half = {x*1000/2:.1f} mm, quarter = {x*1000/4:.1f} mm")
