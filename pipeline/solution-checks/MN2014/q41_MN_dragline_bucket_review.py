# GATE 2014 MN Q41 (review): dragline bucket size; checks what each wrong option does.
V, hours, cycle, fill, swell = 300_000.0, 450.0, 65.0, 0.8, 1.25
cycles = hours * 3600 / cycle
base = V / cycles  # bank m3 per cycle with no factors
C = V * swell / (fill * cycles)
print(f"cycles per month = {cycles:.3f}; V/cycles = {base:.4f} m3")
print(f"correct bucket = V*swell/(fill*cycles) = {C:.4f} m3  -> (D) 18.80")
print(f"(A) both factors inverted, base*fill/swell = {base*fill/swell:.4f}")
print(f"(B) base/swell (fill ignored) = {base/swell:.4f}; base*fill (swell ignored) = {base*fill:.4f}")
print(f"(C) no factors = {base:.4f}")
print(f"for reference, base*swell = {base*swell:.4f}; base*swell*fill = {base*swell*fill:.4f}")
