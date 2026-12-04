# GATE 2021 MN Q22: centre frequency of a 1/1 octave band = geometric mean of band edges
import math
f1, f2 = 710.0, 1420.0
fc = math.sqrt(f1 * f2)
print(f"f2/f1 = {f2/f1} (one octave)")
print(f"fc = sqrt({f1}*{f2}) = {fc:.4f} -> {round(fc)} Hz")
print(f"check: f1*sqrt(2) = {f1*math.sqrt(2):.4f}, f2/sqrt(2) = {f2/math.sqrt(2):.4f}")
print(f"arithmetic mean (wrong) = {(f1+f2)/2}")
print(f"bandwidth (wrong) = {f2-f1}")
