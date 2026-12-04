# GATE 2011 MN Q13: fan law Q proportional to N
Q1, N1, N2 = 70.0, 500.0, 200.0
print(f"Q2 = {Q1} x {N2}/{N1} = {Q1*N2/N1:.2f} m3/s")
print(f"mistake: Q ~ N^2 -> {Q1*(N2/N1)**2:.2f} ; inverse ratio -> {Q1*N1/N2:.1f}")
