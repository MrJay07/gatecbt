# Q54: point source, free field: SPL2 = SPL1 + 20 log10(r1/r2)
import math
L_diag, a = 82.3, 50.0
r1, r2 = a*math.sqrt(2), a
L = L_diag + 20*math.log10(r1/r2)
print(f"r1 = {r1:.3f} m, r2 = {r2} m, increase = {20*math.log10(r1/r2):.3f} dB, SPL = {L:.2f} dB")
print(f"using 10 log: {L_diag + 10*math.log10(r1/r2):.2f} dB")
for opt in (86.3, 83.6, 81.2):
    d = opt - L_diag
    print(f"option {opt}: change {d:+.1f} dB, implied distance ratio {10**(d/20):.3f}")
