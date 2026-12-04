# GATE 2010 MN Q7: combined SPL of 85, 88 and 85 dB(A)
import math
L = [85, 88, 85]
terms = [10 ** (l / 10) for l in L]
for l, t in zip(L, terms):
    print(f"10^({l}/10) = {t:.4e}")
s = sum(terms)
print(f"sum = {s:.4e}")
Ltot = 10 * math.log10(s)
print(f"combined SPL = {Ltot:.3f} dB(A)")
print("arithmetic mean =", sum(L) / 3, "; max + 3 =", max(L) + 3)
