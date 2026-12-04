# GATE 2011 MN Q6: power transmitted by a shaft, P = 2 pi N T / 60
from math import pi
T, N = 500.0, 50.0
omega = 2*pi*N/60
P = T*omega
print(f"omega = {omega:.4f} rad/s, P = {P:.1f} W = {P/1000:.2f} kW")
print(f"mistake: T*N/60 = {T*N/60/1000:.3f} kW ; 2*pi*N*T/1000 (no /60) = {2*pi*N*T/1000:.1f} kW")
