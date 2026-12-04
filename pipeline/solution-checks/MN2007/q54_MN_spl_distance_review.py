# GATE 2007 MN Q54 (review): SPL at the adjacent corners of a 50 m square, source at one corner
import math
L_diag, a = 82.3, 50.0
ratio = math.sqrt(2)                       # 70.71 m / 50 m
d_point = 20 * math.log10(ratio)           # spherical spreading (point source)
d_line = 10 * math.log10(ratio)            # cylindrical spreading (line source)
d_slip = d_point / math.log(10)            # 20 log10(sqrt2) divided again by ln 10
print(f"point source: +{d_point:.3f} dB -> {L_diag + d_point:.2f} dB (option B 85.3)")
print(f"line source:  +{d_line:.3f} dB -> {L_diag + d_line:.2f} dB")
print(f"log-base slip: +{d_slip:.3f} dB -> {L_diag + d_slip:.2f} dB (option C 83.6, the key)")
