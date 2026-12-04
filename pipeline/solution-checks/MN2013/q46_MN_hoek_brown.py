# GATE 2013 MN Q46: Hoek-Brown failure criterion (intact rock)
sc, s3, m, s, a = 80.0, 20.0, 7.88, 1.0, 0.5
term = m * s3 / sc + s
s1 = s3 + sc * term ** a
print(f"m*s3/sc + s = {term:.4f}")
print(f"(..)^a = {term**a:.6f}")
print(f"sigma1 = {s3} + {sc}*{term**a:.6f} = {s1:.4f} MPa -> {s1:.1f}")
print(f"mistake (omit sigma3): {s1 - s3:.1f}")
