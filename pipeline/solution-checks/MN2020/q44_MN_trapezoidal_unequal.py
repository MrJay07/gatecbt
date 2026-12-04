# GATE 2020 MN Q44: trapezoidal rule with unequal intervals
x = [2, 4, 8, 9]; f = [8, 12, 9, 10]
parts = [(x[i+1]-x[i])*(f[i]+f[i+1])/2 for i in range(3)]
print("strips:", parts, "-> area =", sum(parts), f"-> {sum(parts):.1f}")
h = 7/3
print("mistake, equal h = 7/3:", round(h/2*(f[0] + 2*f[1] + 2*f[2] + f[3]), 2))
print("mistake, h = 1 with ordinates only:", 0.5*(f[0] + 2*f[1] + 2*f[2] + f[3]))
