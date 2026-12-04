# GATE 2014 MN Q41 - minimum dragline bucket size
V, hrs, fill, cyc, swell = 300000.0, 450.0, 0.8, 65.0, 1.25
cycles = 3600 / cyc * hrs
print("cycles per month =", round(cycles, 3))
C = V * swell / (fill * cycles)
print("bucket (m3) = V*swell/(fill*cycles) =", round(C, 4))
print("ignoring fill and swell:", round(V / cycles, 4))
print("swell multiplied, fill ignored:", round(V / (swell * cycles), 4))
print("swell multiplied, fill on wrong side:", round(V * fill / (swell * cycles), 4))
