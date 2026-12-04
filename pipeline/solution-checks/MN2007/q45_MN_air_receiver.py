# Q45: free air drawn from a receiver, reduced to 101.3 kPa and 0 C
V = 0.2
P1, T1 = 1800.0, 300.0
P2, T2 = 1200.0, 290.0
P0, T0 = 101.3, 273.0
V0 = (T0/P0)*V*(P1/T1 - P2/T2)
print(f"P1/T1 = {P1/T1:.5f}, P2/T2 = {P2/T2:.5f}")
print(f"V0 = {V0:.4f} m3")
V0b = (273.15/P0)*V*(P1/300.15 - P2/290.15)
print(f"with 273.15 K: V0 = {V0b:.4f} m3")
print(f"ignoring temperatures: {V*(P1-P2)/P0:.4f} m3")
print(f"option ratios to computed: {[round(x/V0,3) for x in (0.693,0.895,1.002,1.251)]}")
