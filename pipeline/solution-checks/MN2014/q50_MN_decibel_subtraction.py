# GATE 2014 MN Q50 - subtracting a sound level
import math
L = 10 * math.log10(10**8.5 - 10**8.0)
print("L_A (dBA) =", round(L, 3))
print("mistake, arithmetic 85-80 =", 85 - 80)
for LA in (70, 75, 80):
    print("A =", LA, "with B = 80 -> combined", round(10 * math.log10(10**(LA/10) + 10**8), 3))
