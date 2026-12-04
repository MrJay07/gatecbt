# GATE 2024 MN Q30: L_dumper = 10 log10(10^(95/10) - 10^(90/10))
import math
Lt, Ls = 95, 90
Ld = 10 * math.log10(10**(Lt/10) - 10**(Ls/10))
print(f"L_dumper = {Ld:.4f} dB(A) -> {Ld:.2f}")
print(f"arithmetic difference = {Lt - Ls}; check combine: {10*math.log10(10**(Ld/10) + 10**(Ls/10)):.4f}")
