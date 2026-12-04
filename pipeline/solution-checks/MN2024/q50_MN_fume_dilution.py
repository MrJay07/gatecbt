# GATE 2024 MN Q50: air quantity to dilute blasting fumes
import math
A = 2.0 * 2.5
Vm = A * 10.0
V = A * 1000.0
q = 20 * 2200e-6       # m3
c = 5e-6
t = 5 * 60             # s
ratio = q / (Vm * c)
term = 2.303 * Vm * math.log10(ratio)
Q = (term + (V - Vm)) / t
print(f"A = {A} m2, Vm = {Vm} m3, V = {V} m3, q = {q} m3")
print(f"q/(Vm c) = {ratio:.4f}, log10 = {math.log10(ratio):.5f}")
print(f"2.303 Vm log(...) = {term:.4f} m3, V - Vm = {V-Vm} m3")
print(f"Q = {Q:.4f} m3/s -> {Q:.2f}")
print(f"mistake: dropping (V-Vm)/Q -> {term/t:.2f} m3/s")
print(f"mistake: V-Vm term with V only -> {(term+V)/t:.2f} m3/s")
