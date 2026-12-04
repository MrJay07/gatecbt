# GATE 2019 MN Q41: level of C from combined 77.5 dB, A = 68 dB, B = 70 dB
import math
Lt, LA, LB = 77.5, 68.0, 70.0
sum_rel = 10**(Lt/10) - 10**(LA/10) - 10**(LB/10)
LC = 10*math.log10(sum_rel)
print(f"10^(7.75) = {10**(Lt/10):.1f}; 10^6.8 = {10**(LA/10):.1f}; 10^7.0 = {10**(LB/10):.1f}")
print(f"remaining = {sum_rel:.1f} ; L_C = {LC:.4f} dB -> {LC:.1f}")
print(f"check: combined = {10*math.log10(10**(LA/10)+10**(LB/10)+10**(LC/10)):.4f} dB")
print(f"mistake: arithmetic subtraction 77.5-68-70 = {77.5-68-70}")
print(f"mistake: 20 log instead of 10 log: {20*math.log10(10**(Lt/20)-10**(LA/20)-10**(LB/20)):.3f}")
print(f"mistake: subtract only B: {10*math.log10(10**(Lt/10)-10**(LB/10)):.3f}")
