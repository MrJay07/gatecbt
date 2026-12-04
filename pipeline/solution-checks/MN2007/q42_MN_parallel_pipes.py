# Q42: parallel pipes, same head loss: h ~ f L Q^2 / d^5 -> Q ~ d^2.5
Q1 = 0.04
Q2 = Q1*2**2.5
print(f"2^2.5 = {2**2.5:.4f}, Q2 = {Q2:.4f} m3/s")
print(f"if Q~d^2: {Q1*4:.3f}; if Q~d^3: {Q1*8:.3f}; if Q~d^5: {Q1*32:.3f}")
import math
for opt in (0.426, 1.130):
    print(f"option {opt}: implied exponent n in Q~d^n = {math.log2(opt/Q1):.2f}")
