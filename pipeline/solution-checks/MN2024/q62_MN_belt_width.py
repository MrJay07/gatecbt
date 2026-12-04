# GATE 2024 MN Q62: flat belt width from allowable tension
import math
P = 35000.0; d = 0.6; N = 400; ratio = 2.5; allow = 8.0
v = math.pi * d * N / 60
dT = P / v
T2 = dT / (ratio - 1)
T1 = ratio * T2
b = T1 / allow
print(f"belt speed = {v:.5f} m/s")
print(f"T1 - T2 = {dT:.4f} N, T2 = {T2:.4f} N, T1 = {T1:.4f} N")
print(f"width = {b:.4f} mm -> {b:.2f}")
print(f"mistake (width from T1-T2) = {dT/allow:.2f} mm; (from T2) = {T2/allow:.2f} mm")
